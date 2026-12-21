"""Evidence-based EB commits and definition-level SIP filtering for DPA import."""
from dataclasses import dataclass
from pathlib import Path
import shutil
import tempfile
from typing import Dict, Optional, Set

from lxml import etree

from . import eb_import, project_paths
from .config_manager import EpcFileScanner


class SipPackageChanges:
    """Keep the on-disk definitions of existing modules until replacement succeeds.

    Ingestion can rewrite a directory, prune a stale one, or introduce several
    variant directories for the same module. Track all three as one change.
    """

    def __init__(self, project):
        self.existing = set(project.module_entries) | set(project.module_managers)
        self.owners = {pkg.root.resolve(): name for name, pkg in project.packages.items()}
        self.pending = {}
        self.committed = set()

    def protect(self, directory: Path, module: str):
        owner = self.owners.get(directory.resolve(), module)
        if owner not in self.existing or directory in self.pending:
            return
        # Same filesystem for restoration by rename. Keep backups outside
        # the library scan and never edit the original files in the backup.
        backup = Path(tempfile.mkdtemp(prefix=".sip-backup-", dir=directory.parent.parent))
        try:
            if directory.exists():
                shutil.copytree(directory, backup / "original", symlinks=True)
        except BaseException:
            shutil.rmtree(backup)
            raise
        self.pending[directory] = (owner, backup)

    def finish(self):
        for directory in list(self.pending):
            owner, backup = self.pending.pop(directory)
            if owner not in self.committed:
                if directory.exists():
                    directory.rename(backup / "incoming")
                if (backup / "original").exists():
                    (backup / "original").rename(directory)
            shutil.rmtree(backup)


@dataclass(frozen=True)
class SourceDecision:
    status: str
    definition: str = ''
    reason: str = ''


def generated_package_removable(root):
    """Never prune unknown/manual packages or packages with custom templates."""
    import json

    try:
        data = json.loads((Path(root) / 'module.json').read_text(encoding='utf-8'))
        origin = data.get('origin') or {}
        if origin.get('source') != 'davinci' or data.get('templates') or (Path(root) / 'templates').exists():
            return False
        managed = {'module.json', 'sources.json'}
        for entry in data.get('files', []):
            path = entry if isinstance(entry, str) else entry.get('path')
            if not path:
                return False
            managed.add(path.replace('\\', '/'))
        module = data.get('module', '')
        managed.update(f'config/{module}_{role}.arxml' for role in ('Pre', 'Rec'))
        return all(path.relative_to(root).as_posix() in managed
                   for path in Path(root).rglob('*') if path.is_file())
    except (OSError, ValueError, AttributeError, TypeError):
        return False


def filter_sip_definitions(files, suppressed):
    """Filter in memory, preserving mixed files and unrelated package elements."""
    from .davinci_importer import SipFile, SipScanner, SipMerger

    result = []
    for source in files:
        if not source.content or not suppressed:
            result.append(source)
            continue
        parser = etree.XMLParser(resolve_entities=False, no_network=True)
        root = etree.fromstring(source.content, parser)
        changed = False
        for elem in list(root.iter()):
            tag = SipMerger._local(elem.tag)
            remove = tag == 'ECUC-MODULE-DEF' and SipScanner._element_ar_path(elem) in suppressed
            if tag == 'ECUC-MODULE-CONFIGURATION-VALUES':
                remove = (SipMerger._child_text(elem, 'DEFINITION-REF') or '').rstrip('/') in suppressed
            elif tag == 'BSW-IMPLEMENTATION':
                refs = SipMerger._impl_vsmd_refs(elem)
                remove = bool(refs) and all(ref.rstrip('/') in suppressed for ref in refs)
            if remove and elem.getparent() is not None:
                elem.getparent().remove(elem)
                changed = True
        content = etree.tostring(root, encoding='utf-8', xml_declaration=True) if changed else source.content
        candidate = SipFile(source.path, source.module, content, source.role)
        meta = SipScanner._extract_file_partition_meta(candidate, module_name=source.module)
        if meta['def_paths'] or meta['impl_ar_paths'] or meta['cfg_def_refs']:
            result.append(candidate)
    return result


def retained_eb_sources(project, policy, merging):
    """Only actual existing EB ownership can justify retaining a definition."""
    decisions = {}
    if not merging or policy == 'replace':
        return decisions
    for name, entry in sorted(project.module_entries.items()):
        if not (0 <= entry.library < len(project.module_libraries)):
            continue
        if project.module_libraries[entry.library].kind != 'eb-plugins':
            continue
        manager = project.module_managers.get(name)
        configured = manager is None or bool(manager.configuration.containers or manager.configuration.parameter_values)
        if policy == 'keep' or configured:
            decisions[name] = SourceDecision('retained', entry.definition, 'kept-existing EB source')
    return decisions


def choose_eb_provider(name, providers, value, variant_hint: Optional[str] = None):
    choices = providers
    norm_hint = (variant_hint or '').rstrip('/')
    if value is not None:
        exact = [p for p in providers if value.definition_ref and p.manifest.definition.rstrip('/') == value.definition_ref.rstrip('/')]
        choices = exact or [p for p in providers if eb_import.epc_names_definition(value.definition_ref, p.manifest.definition)]
    if len(choices) > 1 and norm_hint:
        hinted = [p for p in choices if p.manifest.definition.rstrip('/') == norm_hint]
        if len(hinted) == 1:
            choices = hinted
    if len(choices) != 1:
        definitions = ', '.join(f'{p.manifest.definition} ({p.root.name})' for p in providers)
        raise ValueError(f'Ambiguous EB MCAL variant or EPC definition mismatch for {name}: EPC={value.definition_ref if value else None}; {definitions}')
    return choices[0]


def preflight_eb_sources(project, report, survey, source_dir,
                         selected_eb_modules: Optional[Set[str]] = None,
                         variant_hints: Optional[Dict[str, str]] = None):
    """Select and validate source definitions read-only, before copying providers."""
    candidates = EpcFileScanner.discover_value_candidates(source_dir, project.selected_chip, report.warnings) if source_dir is not None else []
    values, errors = eb_import.resolve_value_candidates(candidates)
    groups = {}
    selected = []
    for pkg in survey.packages:
        if pkg.root.name not in survey.exclude:
            if selected_eb_modules is not None and pkg.manifest.module not in selected_eb_modules:
                continue
            groups.setdefault(pkg.manifest.module, []).append(pkg)
    for name, providers in sorted(groups.items()):
        if name in errors:
            continue
        try:
            hint = (variant_hints or {}).get(name)
            pkg = choose_eb_provider(name, providers, values.get(name), variant_hint=hint)
            pkg.definition_file(project.selected_chip)
            selected.append(pkg)
        except Exception as exc:
            errors[name] = f'EB source preflight failed for {name}: {exc}'
    return selected, errors


def incoming_eb_directory(project, survey, merging, source_root=None):
    """Do not overwrite an active package before replacement can succeed."""
    import hashlib

    root = project_paths.module_source_dir(project, project_paths.MODULE_SOURCE_EB)
    if not merging or not root.exists():
        return root
    digest = hashlib.sha256()
    roots = [Path(source_root)] if source_root is not None else [p.root for p in survey.packages]
    for source in sorted(roots, key=lambda p: p.as_posix()):
        for path in sorted(source.rglob('*'), key=lambda p: p.as_posix()):
            if path.is_file():
                relative = path.relative_to(source).as_posix().encode('utf-8')
                digest.update(len(relative).to_bytes(8, 'big'))
                digest.update(relative)
                digest.update(hashlib.sha256(path.read_bytes()).digest())
    # A sibling also keeps a project-local EB library read-only when it is
    # explicitly selected as the source; staged output cannot enter its digest.
    return root.parent / (root.name + '_incoming_' + digest.hexdigest())


def collect_davinci_configured_definitions(dv) -> Dict[str, Set[str]]:
    """Return {module_name: {definition_ref, ...}} for modules with actual DaVinci ECUC values."""
    configured: Dict[str, Set[str]] = {}
    for mod_name in sorted(dv.active_modules):
        ecuc_file = dv.resolve_ecuc_file(mod_name)
        if ecuc_file is None:
            continue
        try:
            configs = dv.read_configurations(ecuc_file, mod_name)
        except (OSError, ValueError, etree.XMLSyntaxError):
            continue
        mapped_def = (dv.module_definitions.get(mod_name) or '').rstrip('/')
        for cfg in configs:
            has_values = bool(
                getattr(cfg, 'containers', None)
                or getattr(cfg, 'parameter_values', None)
            )
            if not has_values:
                continue
            def_ref = (getattr(cfg, 'definition_ref', None) or '').rstrip('/')
            leaf = def_ref.rsplit('/', 1)[-1] if def_ref else getattr(cfg, 'short_name', '')
            if getattr(cfg, 'short_name', '') != mod_name and leaf != mod_name:
                continue
            for key in {k for k in (mod_name, leaf) if k}:
                bucket = configured.setdefault(key, set())
                if def_ref:
                    bucket.add(def_ref)
                if mapped_def:
                    bucket.add(mapped_def)
    return configured


def _find_matching_davinci_module(dv, pkg_def: str, canonical_module: str) -> Optional[str]:
    """Find the active DaVinci module key whose definition matches pkg_def."""
    if dv is None:
        return None
    norm_pkg_def = (pkg_def or '').rstrip('/')
    std_ref = f'/AUTOSAR/EcucDefs/{canonical_module}'
    matches = []
    for mod_name in sorted(dv.active_modules):
        mapped = (dv.module_definitions.get(mod_name) or '').rstrip('/')
        mapped_leaf = mapped.rsplit('/', 1)[-1] if mapped else mod_name
        if mod_name == canonical_module or mapped_leaf == canonical_module:
            if mapped == norm_pkg_def or (not mapped and mod_name == canonical_module) or mapped == std_ref:
                matches.append((0 if mod_name == canonical_module else 1, mod_name))
    if not matches:
        return None
    matches.sort()
    return matches[0][1]


def _extract_davinci_values_for_eb(dv, mod_name: str, pkg_def: str):
    """Extract DaVinci ECUC configuration values for a matching EB package definition."""
    from .davinci_importer import DaVinciProjectImporter

    if dv is None or not mod_name:
        return None, None
    ecuc_file = dv.resolve_ecuc_file(mod_name)
    if ecuc_file is None:
        return None, None
    extracted = DaVinciProjectImporter._extract_module_config(
        ecuc_file,
        mod_name,
        pkg_def,
        dv.active_config_paths.get(mod_name),
    )
    if extracted is None:
        return None, None
    has_values = bool(getattr(extracted, 'containers', None) or getattr(extracted, 'parameter_values', None))
    if not has_values:
        return None, None
    return extracted, ecuc_file


def commit_eb_sources(project, report, survey, library_index, source_dir, *, policy, merging, confirm,
                      davinci_configured_defs: Optional[Dict[str, Set[str]]] = None,
                      selected_eb_modules: Optional[Set[str]] = None,
                      variant_hints: Optional[Dict[str, str]] = None,
                      dv=None):
    """Commit before suppression; failures/rejections never become winning owners."""
    from .davinci_importer import DaVinciProjectImporter, compare_module_values
    from .baseline.merge import MergeKind
    from .serializer.ecuc_serializer import EcucValueSerializer

    decisions: Dict[str, SourceDecision] = retained_eb_sources(project, policy, merging)
    candidates = EpcFileScanner.discover_value_candidates(source_dir, project.selected_chip, report.warnings) if source_dir is not None else []
    values, errors = eb_import.resolve_value_candidates(candidates)
    packages = {}
    excluded = set(survey.exclude)
    for pkg in survey.packages:
        if pkg.root.name not in excluded:
            if selected_eb_modules is not None and pkg.manifest.module not in selected_eb_modules:
                continue
            packages.setdefault(pkg.manifest.module, []).append(pkg)
    for skipped in survey.skipped:
        report.warnings.append(f'EB plugin skipped: {skipped.name} ({skipped.reason})')
    for name, providers in sorted(packages.items()):
        name_existing = name in project.module_managers or name in project.module_entries
        if name in decisions or (
            merging and policy == 'keep' and name_existing and (dv is None or selected_eb_modules is not None)
        ):
            continue
        value = values.get(name)
        reason = errors.get(name)
        pkg = None
        if reason is None:
            try:
                hint = (variant_hints or {}).get(name)
                pkg = choose_eb_provider(name, providers, value, variant_hint=hint)
            except ValueError as exc:
                reason = str(exc)
        if reason:
            report.failed_modules.append((name, reason))
            decisions[name] = SourceDecision('failed', reason=reason)
            continue
        pkg_def = pkg.manifest.definition.rstrip('/')
        std_ref = f'/AUTOSAR/EcucDefs/{name}'
        dv_defs = davinci_configured_defs.get(name) if davinci_configured_defs else None
        # Protect DaVinci-configured modules from being silently taken over by a
        # different vendor's EB package (e.g. /MICROSAR/Fee_30_FlexNor/Fee vs /THA6_AS440_FuSa/Fee).
        dv_has_vendor_mismatch = bool(
            dv_defs
            and pkg_def not in dv_defs
            and not any(d == std_ref for d in dv_defs)
        )
        if dv_has_vendor_mismatch and selected_eb_modules is None:
            report.warnings.append(
                f'跳过 EB 插件 {name}（{pkg_def}），保留厂商不同的 DaVinci 配置（{", ".join(sorted(dv_defs))}）'
            )
            continue

        dv_mod_name = None
        if selected_eb_modules is None and dv is not None and dv_defs and pkg_def in dv_defs:
            dv_mod_name = _find_matching_davinci_module(dv, pkg_def, name)
        target_name = dv_mod_name or name
        existing = target_name in project.module_managers or target_name in project.module_entries
        if target_name in decisions or (merging and policy == 'keep' and existing):
            continue

        is_empty_eb_stub = value is None and not pkg.manifest.pre and not pkg.manifest.rec
        if existing and is_empty_eb_stub:
            existing_mgr = project.module_managers.get(target_name)
            existing_has_config = (
                existing_mgr is None
                or bool(
                    getattr(existing_mgr.configuration, 'containers', None)
                    or getattr(existing_mgr.configuration, 'parameter_values', None)
                )
            )
            if existing_has_config:
                report.warnings.append(f'跳过空 EB 插件 {target_name}（无 EPC 且无 Pre/Rec），保留已有配置')
                continue
        elif is_empty_eb_stub and dv_defs and pkg_def not in dv_defs:
            report.warnings.append(
                f'跳过空 EB 插件 {name}（{pkg_def}，无 EPC 且无 Pre/Rec），保留 DaVinci 配置'
            )
            continue
        try:
            # A manifest and a chip condition are not proof of a loadable definition.
            pkg.definition_file(project.selected_chip)
        except Exception as exc:
            reason = f'EB definition preflight failed for {target_name}: {exc}'
            report.failed_modules.append((target_name, reason))
            decisions[target_name] = SourceDecision('failed', reason=reason)
            continue

        # Prefer DaVinci ECUC values over EB .xdm values when importing a .dpa project
        # whose active module uses the same definition (keeping the EB plugin for defs/templates).
        dv_extracted_cfg = None
        dv_ecuc_file = None
        if dv_mod_name is not None:
            try:
                dv_extracted_cfg, dv_ecuc_file = _extract_davinci_values_for_eb(dv, dv_mod_name, pkg_def)
            except (OSError, ValueError, etree.XMLSyntaxError) as exc:
                report.warnings.append(f'{dv_mod_name}: 无法读取 DaVinci ECUC ({exc})，回退使用 EB 值')
                dv_extracted_cfg = None
                dv_ecuc_file = None

        backup = project._capture_module_replace_backup(target_name)
        path = project_paths.config_file(project, target_name)
        previous = path.read_bytes() if path.is_file() else None
        rejected = [False]
        def tracked(preview, result):
            accepted = bool(confirm(preview, result))
            rejected[0] = not accepted
            return accepted
        try:
            if existing:
                project._purge_module_for_replace(target_name)
            use_davinci_values = dv_extracted_cfg is not None
            if use_davinci_values:
                path.parent.mkdir(parents=True, exist_ok=True)
                EcucValueSerializer().serialize_to_file(dv_extracted_cfg, path)
                if value is not None:
                    report.warnings.append(
                        f'{target_name}: 定义/模板采用 EB 插件（{pkg_def}），配置值优先采用 DaVinci ECUC（{dv_ecuc_file.name}）'
                    )
            elif value is not None:
                eb_import.write_epc_values(value, path)
            manager = project.add_module_from_package(pkg=pkg, lib_index=library_index,
                persist=True, confirm=tracked if confirm is not None else None, reconcile=True,
                instance_name=target_name if target_name != name else None)
            if rejected[0]:
                raise ValueError('EB baseline confirmation rejected')
            actual = target_name if target_name != name else manager.module_def.short_name
            from datetime import datetime
            source_epc = None
            if not use_davinci_values and value is not None:
                try:
                    source_epc = value.file.relative_to(Path(source_dir)).as_posix()
                except ValueError:
                    source_epc = value.file.name
            if use_davinci_values:
                project.module_provenance[actual] = dict(
                    origin='davinci-import',
                    source_ecuc=dv_ecuc_file.name if dv_ecuc_file else None,
                    provider='eb-plugins',
                    imported_at=datetime.now().isoformat(),
                )
            else:
                project.module_provenance[actual] = dict(origin='eb-import',
                    source_epc=source_epc, imported_at=datetime.now().isoformat())
            stats = DaVinciProjectImporter._count_module_items(manager.configuration)
            stats.update(
                config_source='davinci_ecuc' if use_davinci_values else 'eb_mcal',
                definition=pkg.manifest.definition,
            )
            report.module_stats[actual] = stats
            forced = set()
            merged = project.last_merge_results.get(actual)
            if merged is not None:
                for item in merged.items:
                    if item.kind == MergeKind.PRE_FORCED:
                        forced.add(item.key)
                        report.pre_inconsistencies.append(dict(module=actual, kind=item.kind.value,
                            key=item.key, active=item.active_value, pre=item.new_value))
            if use_davinci_values:
                for diff in compare_module_values(dv_extracted_cfg, manager.configuration, actual, forced):
                    report.value_diffs.append(dict(module=actual, source='davinci_ecuc', source_value=diff['source'], **diff))
            elif value is not None:
                for diff in compare_module_values(value.configuration, manager.configuration, actual, forced):
                    report.value_diffs.append(dict(module=actual, source='eb_mcal', source_value=diff['source'], **diff))
                if len(value.files) > 1:
                    report.warnings.append(f'Merged value sources for {name}: ' + ', '.join(p.as_posix() for p in value.files))
            reason = 'source-takeover EB committed (DaVinci values)' if use_davinci_values else 'source-takeover EB committed'
            decisions[actual] = SourceDecision('committed', pkg.manifest.definition, reason)
        except Exception as exc:
            if target_name in project.module_managers or target_name in project.module_entries:
                project.remove_module(target_name, archive=False)
            if previous is not None:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(previous)
            else:
                path.unlink(missing_ok=True)
            project._restore_module_replace_backup(backup)
            status = 'rejected' if rejected[0] else 'failed'
            if rejected[0]:
                report.rejected_modules.append(target_name)
            else:
                report.failed_modules.append((target_name, str(exc)))
            decisions[target_name] = SourceDecision(status, reason=str(exc))
    for name, reason in sorted(errors.items()):
        if selected_eb_modules is not None and name not in selected_eb_modules:
            continue
        if name not in decisions:
            report.failed_modules.append((name, reason))
            decisions[name] = SourceDecision('failed', reason=reason)
    return decisions
