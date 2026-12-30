"""Code-generation controller — extracted from DaVinciMainWindow (P2-6, phase 6).

Owns single-module and project (incremental, parallel) code generation, the
progress/stats bookkeeping, and the collection of cross-module configurations.
Holds a back-reference to the main window (``self.win``) for shared state
(current_project, config_manager, module_def, current_project_file,
thread_pool, statusbar) and Qt parenting.
"""
import logging
import time
from pathlib import Path
from typing import Any, Dict, Optional

from PySide6.QtWidgets import QFileDialog, QMessageBox

from ...core import project_paths
from ...core.model.configuration_model import override_layer

logger = logging.getLogger(__name__)


def _template_sources(win, module_name: str):
    """``(overlay root, package template dir, project root)`` for ``module_name``.

    The overlay root only counts when the directory exists (the generator then
    searches ``<overlay>/<Module>/``).  An EB-style project whose ``path`` is the
    project directory itself has no ``.dpa``; the overlay is still derived from
    ``current_project_file`` as before, and the project root from the same place
    so the generator never has to guess it.
    """
    project = win.current_project
    if project is None or not (getattr(project, "path", None)
                               or getattr(win, "current_project_file", None)):
        return None, None, None
    if not getattr(project, "path", None):
        project_file = Path(win.current_project_file)
        project_root = project_file if project_file.is_dir() else project_file.parent
        overlay_root = project_root / project_paths.dirs(project).templates
        package_dir = project_paths.package_template_dir(project, module_name)
    else:
        overlay_root, package_dir = project_paths.template_sources(project, module_name)
        project_root = project_paths.project_root(project)

    if not overlay_root.exists():
        logger.info(f"Project template directory not found at: {overlay_root}")
        overlay_root = None
    else:
        logger.info(f"Using project template directory: {overlay_root}")
    return overlay_root, package_dir, project_root


def _has_project_overlay_templates(
    overlay_root: Optional[Path],
    module_name: str,
    package_dir_name: Optional[str] = None,
) -> bool:
    """Return True when ``overlay_root`` contains a non-empty module/variant overlay dir."""
    from ...generator.rte import has_project_overlay_templates

    return has_project_overlay_templates(overlay_root, module_name, package_dir_name)


def _supplement_memmap_headers(project: Any, output_dir: Path, *, flat: bool = False, compiler: Optional[str] = None):
    """Synthesize ``Rte_MemMap.h`` and batch ``<Mod>_MemMap.h`` alongside MemMap templates."""
    from ...generator.platform_gen import generate_platform_artifacts

    return generate_platform_artifacts(
        project,
        Path(output_dir),
        flat=flat,
        include_memmap=True,
        include_comstack=False,
        include_vbrs=False,
        force=False,
        compiler=compiler,
    )


def _run_rte_schm_generation(
    project: Any,
    output_dir: Path,
    *,
    flat: bool,
    overlay_root: Optional[Path],
    variant_name: Optional[str],
    variant_overrides: Optional[Dict[str, Any]],
    project_variants: Optional[Any],
    all_configs: Dict[str, Any],
    selected_chip: Optional[str],
    ecu_resources: Optional[Dict[str, Any]],
    project_root: Optional[Path],
    package_dir_name: Optional[str],
    module_def: Any,
    configuration: Any,
    generate_type_stub: bool = True,
    force: bool = False,
    apply_overlay: bool = True,
):
    """Run Phase 1 model-driven RTE/SchM generation and apply ``templates/Rte/`` overlays."""
    from ...generator.rte import run_rte_schm_pipeline

    ok, _report, detail = run_rte_schm_pipeline(
        project,
        output_dir,
        flat=flat,
        generate_type_stub=generate_type_stub,
        force=force,
        apply_overlay=apply_overlay,
        overlay_root=overlay_root,
        variant_name=variant_name,
        variant_overrides=variant_overrides,
        project_variants=project_variants,
        all_configs=all_configs,
        selected_chip=selected_chip,
        ecu_resources=ecu_resources,
        project_root=project_root,
        package_dir_name=package_dir_name,
        module_def=module_def,
        configuration=configuration,
    )
    if not ok:
        return False, "failed", detail
    return True, "generated", detail


class GenerationController:
    """C/C++ code generation for a single module or an entire project."""

    def __init__(self, win):
        self.win = win
        self._gen_progress = None
        self._gen_stats = None
        self._gen_processed = 0
        self._gen_total = 0
        self._gen_workers = None

    def _get_all_project_configurations(self) -> Dict[str, Any]:
        """Collect all module configurations in the current project for cross-module access."""
        all_configs = {}
        if self.win.current_project:
            for name, manager in self.win.current_project.module_managers.items():
                if manager.module_def and manager.configuration:
                    all_configs[name] = (manager.module_def, manager.configuration)
        return all_configs

    def _project_ecu_resources(self) -> Optional[Dict[str, Any]]:
        """Fresh ecu:get()/ecu:list() data of the current project for the generators.

        Recomputed here so edits to chip YAML or .properties files since the
        project was opened are picked up.  None (no project, or nothing found)
        lets the generator fall back to scanning for .properties itself.
        """
        project = self.win.current_project
        if not project:
            return None
        try:
            resources = project.load_ecu_resources()
        except Exception:  # noqa: BLE001 - generation falls back to its own scan
            logger.exception("Could not resolve ECU resources; generator will scan itself")
            return None
        return dict(resources) if resources else None

    def generate_code(self):
        """Generate C/C++ code for current module or entire project."""
        win = self.win
        # Check if in Project mode
        if win.current_project:
            self._generate_project_code()
        elif win.config_manager:
            self._generate_single_module_code()
        else:
            QMessageBox.warning(win, "No Configuration", "Please load a configuration first.")

    def _generate_single_module_code(self):
        """Generate code for single module."""
        win = self.win
        if not win.config_manager:
            return

        # Select output directory
        output_dir = QFileDialog.getExistingDirectory(
            win,
            "Select Output Directory",
            str(Path.home())
        )

        if not output_dir:
            return

        try:
            start_ts = time.perf_counter()
            from ...generator.generator import CodeGenerator

            win.statusbar.showMessage("Generating code...")

            # Get variant overrides if in project mode with active variant
            variant_overrides = {}
            variant_name = None
            project_variants = None
            project_template_dir = None
            package_template_dir = None
            project_dir = None
            package_dir_name = None

            if win.current_project:
                variant_name = win.current_project.active_variant
                project_variants = list(getattr(win.current_project, "variants", None) or []) or None
                layer = override_layer(variant_name)
                if layer and win.config_manager.configuration:
                    variant_overrides = win.config_manager.configuration.variant_overrides.get(layer, {})

                # Overlay root: templates/<pkg_dir_name>/ -> templates/<Module>/ (highest priority);
                # the module package's template dir is the fallback (design §6.6).
                module_name = win.config_manager.configuration.short_name
                project_template_dir, package_template_dir, project_dir = _template_sources(
                    win, module_name)
                package_dir_name = project_paths.package_dir_name(win.current_project, module_name)
                if package_template_dir:
                    logger.info(f"Using package template directory: {package_template_dir}")

            all_configs = self._get_all_project_configurations()
            ecu_resources = self._project_ecu_resources()
            selected_chip = win.current_project.selected_chip if win.current_project else None
            mod_name = (
                win.config_manager.configuration.short_name
                if getattr(win.config_manager, "configuration", None) is not None
                else (win.module_def.short_name if getattr(win, "module_def", None) is not None else "")
            )

            if win.current_project and mod_name == "Rte":
                ok, gen_status, detail = _run_rte_schm_generation(
                    win.current_project,
                    Path(output_dir),
                    flat=False,
                    overlay_root=project_template_dir,
                    variant_name=variant_name,
                    variant_overrides=variant_overrides,
                    project_variants=project_variants,
                    all_configs=all_configs,
                    selected_chip=selected_chip,
                    ecu_resources=ecu_resources,
                    project_root=project_dir,
                    package_dir_name=package_dir_name,
                    module_def=win.module_def,
                    configuration=win.config_manager.configuration,
                )
                if not ok:
                    QMessageBox.critical(
                        win,
                        "Code Generation Error",
                        f"Failed to generate code:\n{detail}",
                    )
                    win.statusbar.showMessage("Code generation failed", 3000)
                    return
                QMessageBox.information(
                    win,
                    "Code Generated",
                    f"Code generated successfully in:\n{output_dir}"
                    + (f"\n\nNote: {detail}" if detail else ""),
                )
                win.statusbar.showMessage("Code generation completed", 3000)
                upd_fn = getattr(win, "update_generation_result", None)
                if callable(upd_fn):
                    upd_fn(Path(output_dir), generated=[mod_name], skipped=[], failed=[], duration_s=time.perf_counter() - start_ts)
                return

            appl_source_dir = None
            if win.current_project and getattr(win.current_project, "path", None):
                appl_source_dir = project_paths.appl_source_dir(win.current_project)

            generator = CodeGenerator(
                win.module_def,
                win.config_manager.configuration,
                project_template_dir=project_template_dir,
                package_template_dir=package_template_dir,
                variant_overrides=variant_overrides,
                variant_name=variant_name,
                project_variants=project_variants,
                all_configurations=all_configs,
                selected_chip=selected_chip,
                ecu_resources=ecu_resources,
                project_root=project_dir,
                package_dir_name=package_dir_name,
                appl_source_dir=appl_source_dir,
            )

            # Pass parent output directory; generator.generate_all() handles the ModuleName/ subdir
            variant_to_use = variant_name if variant_name else "Default"
            ok = generator.generate_all(Path(output_dir), variant=variant_to_use)

            if not ok and generator.last_status != 'skipped':
                raise ValueError(generator.last_error or f"{mod_name} generation failed")

            if (ok and win.current_project is not None and mod_name == "MemMap"
                    and not getattr(generator, "memmap_batch_generated", False)):
                _supplement_memmap_headers(win.current_project, Path(output_dir), flat=False)

            if not ok and generator.last_status == 'skipped':
                if win.current_project is not None and mod_name in ("EcuC", "vBRS", "MemMap"):
                    from ...generator.platform_gen import generate_platform_artifacts

                    plat_rep = generate_platform_artifacts(
                        win.current_project,
                        Path(output_dir),
                        flat=False,
                        include_memmap=(mod_name == "MemMap"),
                        include_comstack=(mod_name == "EcuC"),
                        include_vbrs=(mod_name == "vBRS"),
                        force=False,
                    )
                    if plat_rep.generated_files or plat_rep.unchanged_files:
                        QMessageBox.information(
                            win,
                            "Code Generated",
                            f"Code generated successfully in:\n{output_dir}",
                        )
                        win.statusbar.showMessage("Code generation completed", 3000)
                        upd_fn = getattr(win, "update_generation_result", None)
                        if callable(upd_fn):
                            upd_fn(Path(output_dir), generated=[mod_name], skipped=[], failed=[], duration_s=time.perf_counter() - start_ts)
                        return
                searched = [str(d) for d in (generator.project_template_dir,
                                             generator.package_template_dir,
                                             generator.user_template_dir) if d]
                QMessageBox.warning(
                    win,
                    "Code Generation Skipped",
                    "No templates found for this module — nothing was generated.\n\n"
                    "Searched template directories:\n"
                    + ("\n".join(searched) if searched else "(none configured)")
                )
                win.statusbar.showMessage("Code generation skipped (no templates)", 3000)
                upd_fn = getattr(win, "update_generation_result", None)
                if callable(upd_fn):
                    upd_fn(Path(output_dir), generated=[], skipped=[mod_name], failed=[], duration_s=time.perf_counter() - start_ts)
                return

            QMessageBox.information(
                win,
                "Code Generated",
                f"Code generated successfully in:\n{output_dir}"
            )
            win.statusbar.showMessage("Code generation completed", 3000)
            upd_fn = getattr(win, "update_generation_result", None)
            if callable(upd_fn):
                upd_fn(Path(output_dir), generated=[mod_name], skipped=[], failed=[], duration_s=time.perf_counter() - start_ts)
            log_fn = getattr(win, "log_workflow", None)
            if callable(log_fn):
                log_fn("CodeGen", f"Generated module '{mod_name}' to {output_dir}", level="SUCCESS")

        except Exception as e:
            QMessageBox.critical(
                win,
                "Code Generation Error",
                f"Failed to generate code:\n{str(e)}"
            )
            win.statusbar.showMessage("Code generation failed", 3000)
            log_fn = getattr(win, "log_workflow", None)
            if callable(log_fn):
                log_fn("CodeGen", f"Single-module generation failed: {e}", level="ERROR")

    def _generate_project_code(self):
        """Generate code for all modules in project (incremental & parallel)."""
        win = self.win
        if not win.current_project:
            return

        # Default output directory is project_path/generateCode (no dialog needed)
        project_dir = win.current_project.path.parent if win.current_project.path else Path.home()
        output_dir = str(project_dir / project_paths.dirs(win.current_project).gen)

        from ...generator.generator import CodeGenerator
        from PySide6.QtWidgets import QProgressDialog
        from PySide6.QtCore import Qt as QtCore_Qt, QObject, Signal, QRunnable, Slot

        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        modules = list(win.current_project.module_managers.items())

        # Debug: Log all modules in project
        logger.info(f"[CodeGen] Project has {len(modules)} module(s): {[m[0] for m in modules]}")
        for name, mgr in modules:
            has_config = mgr.configuration is not None
            logger.info(f"[CodeGen]   - {name}: has_config={has_config}")

        if not modules:
            QMessageBox.information(win, "No Modules", "Project has no modules to generate.")
            return

        # --- Worker Classes ---
        class GenSignals(QObject):
            finished = Signal(str, str, str)  # module_name, status (GEN/SKIP/FAIL), message

        class GenWorker(QRunnable):
            def __init__(self, name, manager, out_path, variant_name=None, variant_overrides=None, project_variants=None, project_template_dir=None, package_template_dir=None, all_configs=None, selected_chip=None, ecu_resources=None, project_root=None, flat=False, package_dir_name=None, project=None, appl_source_dir=None):
                super().__init__()
                self.name = name
                self.manager = manager
                self.out_path = out_path
                self.variant_name = variant_name
                self.variant_overrides = variant_overrides or {}
                self.project_variants = project_variants
                self.project_template_dir = project_template_dir
                self.package_template_dir = package_template_dir
                self.all_configs = all_configs
                self.selected_chip = selected_chip
                self.ecu_resources = ecu_resources
                self.project_root = project_root
                self.flat = flat
                self.package_dir_name = package_dir_name
                self.project = project
                self.appl_source_dir = appl_source_dir
                self.signals = GenSignals()

            @Slot()
            def run(self):
                try:
                    import logging
                    _log = logging.getLogger(__name__)
                    _log.debug(f"Starting generation for: {self.name}")

                    # Warn early about missing Can polling-period refs before the
                    # template [!ERROR!] surfaces the cryptic EB error. Read-only
                    # diagnostic; never mutates the project and never blocks generation.
                    if self.project is not None and self.name == "Can":
                        self._warn_missing_can_polling_periods()

                    if self.project is not None and self.name == "Rte":
                        ok, _st, detail = _run_rte_schm_generation(
                            self.project,
                            self.out_path,
                            flat=self.flat,
                            overlay_root=self.project_template_dir,
                            variant_name=self.variant_name,
                            variant_overrides=self.variant_overrides,
                            project_variants=self.project_variants,
                            all_configs=self.all_configs,
                            selected_chip=self.selected_chip,
                            ecu_resources=self.ecu_resources,
                            project_root=self.project_root,
                            package_dir_name=self.package_dir_name,
                            module_def=self.manager.module_def,
                            configuration=self.manager.configuration,
                        )
                        if ok:
                            self.signals.finished.emit(self.name, "GEN", detail)
                        else:
                            self.signals.finished.emit(self.name, "FAIL", detail or "generation failed (see log)")
                        return

                    # Generate with variant overrides, project templates, and directory structure
                    generator = CodeGenerator(
                        self.manager.module_def,
                        self.manager.configuration,
                        project_template_dir=self.project_template_dir,
                        package_template_dir=self.package_template_dir,
                        variant_overrides=self.variant_overrides,
                        variant_name=self.variant_name,
                        project_variants=self.project_variants,
                        all_configurations=self.all_configs,
                        selected_chip=self.selected_chip,
                        ecu_resources=self.ecu_resources,
                        project_root=self.project_root,
                        package_dir_name=self.package_dir_name,
                        appl_source_dir=self.appl_source_dir,
                    )
                    variant_to_use = self.variant_name if self.variant_name else "Default"
                    generated = generator.generate_all(
                        self.out_path, force=False, variant=variant_to_use, flat=self.flat)

                    if generated:
                        if (self.project is not None and self.name == "MemMap"
                                and not getattr(generator, "memmap_batch_generated", False)):
                            _supplement_memmap_headers(self.project, self.out_path, flat=self.flat)
                        status, detail = "GEN", ""
                    elif generator.last_status == 'skipped':
                        # Fall back to model-driven platform generators only when no EB templates exist.
                        if self.project is not None and self.name in ("EcuC", "vBRS", "MemMap"):
                            from ...generator.platform_gen import generate_platform_artifacts

                            plat_rep = generate_platform_artifacts(
                                self.project,
                                self.out_path,
                                flat=self.flat,
                                include_memmap=(self.name == "MemMap"),
                                include_comstack=(self.name == "EcuC"),
                                include_vbrs=(self.name == "vBRS"),
                                force=False,
                            )
                            if plat_rep.generated_files or plat_rep.unchanged_files:
                                status, detail = "GEN", ""
                            else:
                                status, detail = "SKIP", "; ".join(plat_rep.skipped) or "no templates found"
                        else:
                            status, detail = "SKIP", "no templates found"
                    else:
                        status, detail = "FAIL", generator.last_error or "generation failed (see log)"
                    self.signals.finished.emit(self.name, status, detail)
                except Exception as e:
                    import traceback
                    traceback.print_exc()
                    self.signals.finished.emit(self.name, "FAIL", str(e))

            def _warn_missing_can_polling_periods(self) -> None:
                """Read-only diagnostic: flag Can hardware objects that run in POLLING
                mode but lack a ``CanMainFunctionRWPeriodRef``.

                The EB Can_Cfg_Common.m template hard-fails on that condition
                (080-00-04-ERROR) without pointing to the fix. This surfaces the
                actionable workbench path *before* templates render. The mailbox
                sync plan is documented read-only ("Never mutates the project");
                a failure here must never block generation.
                """
                if self.project is None or self.name != "Can":
                    return
                log = logging.getLogger(__name__)
                try:
                    from ...core.communication.can_mailbox import plan_can_mailbox_sync

                    plan = plan_can_mailbox_sync(self.project)
                    missing = [
                        it for it in plan.items
                        if it.action == "create" and it.kind == "CAN_MAINFUNCTION_PERIOD_REF"
                    ]
                    if missing:
                        names = ", ".join(it.hoh_name for it in missing[:8])
                        log.warning(
                            "Can 轮询模式硬件对象缺少 CanMainFunctionRWPeriodRef: %s。\n"
                            "请打开「通信工作台 → 页签7 Can 邮箱与滤波器」并点击「生成缺失配置」，"
                            "自动创建 CanMainFunctionRWPeriods 并挂载引用后重新生成。",
                            names,
                        )
                except Exception:  # noqa: BLE001 - diagnostic must never break generation
                    log.exception(
                        "Can polling-period diagnostic failed (generation continues)")

        # --- Setup Progress ---
        self._gen_progress = QProgressDialog(
            "Initializing code generation...",
            "Cancel",
            0,
            len(modules),
            win
        )
        self._gen_progress.setWindowModality(QtCore_Qt.WindowModal)
        self._gen_progress.setMinimumDuration(0)
        self._gen_progress.setValue(0)

        # Stats tracking
        start_ts = time.perf_counter()
        self._gen_stats = {
            'generated': [],
            'skipped': [],
            'failed': []
        }
        self._gen_processed = 0
        self._gen_total = len(modules)

        # --- Completion Handler ---
        def on_module_done(name, status, msg):
            # Capture reference at start to avoid race condition
            progress = self._gen_progress
            stats = self._gen_stats

            # Check if already cleaned up (race condition with multiple signals)
            if progress is None or stats is None:
                logger.warning(f"[CodeGen] Signal for {name} arrived after cleanup, ignored")
                return
            if progress.wasCanceled():
                return

            # Add to stats BEFORE incrementing counter
            if status == "GEN":
                stats['generated'].append(name)
            elif status == "SKIP":
                stats['skipped'].append(f"{name} ({msg})" if msg else name)
            else:
                stats['failed'].append((name, msg))

            logger.info(f"[CodeGen] Module {name} done: status={status}, processed={self._gen_processed+1}/{self._gen_total}")

            self._gen_processed += 1

            # Update progress UI safely
            try:
                progress.setValue(self._gen_processed)
                progress.setLabelText(f"Processed {name} ({status})...")
            except RuntimeError:
                # Widget may have been deleted
                pass

            # Check if all done - only finalize when ALL modules are processed
            if self._gen_processed >= self._gen_total:
                # Use QTimer to defer finalization, allowing any pending signals to arrive
                from PySide6.QtCore import QTimer
                QTimer.singleShot(100, finalize_generation)

        def finalize_generation():
            # Guard against multiple calls
            if self._gen_stats is None:
                return

            # Capture stats before cleanup
            stats = dict(self._gen_stats)  # Make a copy

            # Cleanup
            self._gen_progress = None
            self._gen_stats = None
            self._gen_workers = None

            summary = "Code generation completed!\n\n"

            if stats['generated']:
                summary += f"✅ Generated: {len(stats['generated'])} module(s)\n"
            if stats['skipped']:
                summary += f"⏩ Skipped (No Templates): {len(stats['skipped'])} module(s)\n"
                for m in stats['skipped']:
                    summary += f"  - {m}\n"
            if stats['failed']:
                summary += f"❌ Failed: {len(stats['failed'])} module(s)\n"
                for m, err in stats['failed']:
                    summary += f"  - {m}: {err}\n"

            summary += f"\nOutput: {output_dir}"

            if stats['failed']:
                QMessageBox.warning(win, "Generation Completed with Errors", summary)
            else:
                QMessageBox.information(win, "Generation Successful", summary)

            win.statusbar.showMessage(
                f"Generated: {len(stats['generated'])}, Skipped: {len(stats['skipped'])}, Failed: {len(stats['failed'])}",
                5000
            )
            upd_fn = getattr(win, "update_generation_result", None)
            if callable(upd_fn):
                upd_fn(
                    output_path,
                    generated=list(stats["generated"]),
                    skipped=list(stats["skipped"]),
                    failed=list(stats["failed"]),
                    duration_s=time.perf_counter() - start_ts,
                )
            log_fn = getattr(win, "log_workflow", None)
            if callable(log_fn):
                level = "ERROR" if stats["failed"] else "SUCCESS"
                log_fn(
                    "CodeGen",
                    f"Project codegen finished — generated: {len(stats['generated'])}, "
                    f"skipped: {len(stats['skipped'])}, failed: {len(stats['failed'])} ({output_dir})",
                    level=level,
                )

        # --- Start Workers ---
        # Get current variant info
        variant_name = win.current_project.active_variant if win.current_project else None
        project_variants = (
            list(getattr(win.current_project, "variants", None) or []) or None
        ) if win.current_project else None

        # Template sources are per module: overlay root templates/<Module>/ (the
        # user's, highest priority) plus the module package's template dir — same
        # adapter as the single-module path, so an EB directory project (no .dpa)
        # passes its overlay through and a project without any path stays safe.

        # Keep references to prevent garbage collection
        self._gen_workers = []
        all_configs = self._get_all_project_configurations()
        ecu_resources = self._project_ecu_resources()
        is_flat = project_paths.dirs(win.current_project).gen_layout == project_paths.GEN_LAYOUT_FLAT

        # Emit batch <Mod>_MemMap.h once when MemMap is not already handled by a dedicated worker.
        if win.current_project is not None and "MemMap" not in win.current_project.module_managers:
            try:
                from ...generator.platform_gen import generate_platform_artifacts

                generate_platform_artifacts(
                    win.current_project,
                    output_path,
                    flat=is_flat,
                    include_memmap=True,
                    include_comstack=False,
                    include_vbrs=False,
                    force=False,
                )
            except Exception as exc:
                logger.exception("Platform MemMap generation failed")
                self._gen_stats["failed"].append(("MemMap", str(exc)))

        for name, manager in modules:
            if not manager.configuration:
                # Should not happen if strictly managed, but handle safe
                self._gen_stats['skipped'].append(name + " (No Config)")
                self._gen_processed += 1
                continue

            # Get variant overrides for this module
            mod_variant_overrides = {}
            layer = override_layer(variant_name)
            if layer and manager.configuration:
                mod_variant_overrides = manager.configuration.variant_overrides.get(layer, {})

            overlay_root, package_dir, project_root = _template_sources(win, name)
            pkg_dir_name = project_paths.package_dir_name(win.current_project, name)
            mod_out_path = project_paths.gen_dir(win.current_project, name) if is_flat else output_path
            appl_source_dir = (
                project_paths.appl_source_dir(win.current_project)
                if getattr(win.current_project, "path", None)
                else None
            )

            worker = GenWorker(
                name, manager, mod_out_path,
                variant_name=variant_name,
                variant_overrides=mod_variant_overrides,
                project_variants=project_variants,
                project_template_dir=overlay_root,
                package_template_dir=package_dir,
                all_configs=all_configs,
                selected_chip=win.current_project.selected_chip if win.current_project else None,
                ecu_resources=ecu_resources,
                project_root=project_root,
                flat=is_flat,
                package_dir_name=pkg_dir_name,
                project=win.current_project,
                appl_source_dir=appl_source_dir,
            )
            worker.setAutoDelete(False)  # Prevent automatic deletion
            # Use QueuedConnection for cross-thread signal delivery
            worker.signals.finished.connect(on_module_done, QtCore_Qt.QueuedConnection)
            self._gen_workers.append(worker)  # Keep reference
            win.thread_pool.start(worker)
