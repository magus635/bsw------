"""EB plugin.xml inference as module package."""

from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple
from lxml import etree

from .errors import PackageError
from .types import ModuleManifest, PackageFile


def infer_from_plugin_xml(plugin_dir: Path) -> ModuleManifest:
    """Infer ModuleManifest from EB plugin.xml.

    Inference rules:
    - schema <resource type="xdm"> (and preconfig resources) → files
    - <preconfig path="ASPath:X"> → pre (X is AR path)
    - <data><schemaNode path> → definition
    - autosar/*.arxml → exchange_copies when xdm exists; otherwise definition files
      with chip conditions inferred from ``<Module>_<Chip>.arxml``
    - generate_PB/ exists → templates="generate_PB"
    - resource/ exists → resources="resource"
    - module = last segment of definition
    - inferred = True

    Args:
        plugin_dir: EB plugin directory path

    Returns:
        ModuleManifest instance

    Raises:
        PackageError: If plugin.xml missing or malformed
    """
    plugin_xml = plugin_dir / "plugin.xml"
    if not plugin_xml.exists():
        raise PackageError(f"No plugin.xml in {plugin_dir}")

    parser = etree.XMLParser(resolve_entities=False, no_network=True)
    try:
        tree = etree.parse(str(plugin_xml), parser)
    except Exception as e:
        raise PackageError(f"Failed to parse {plugin_xml}: {e}")

    root = tree.getroot()

    schema_resources: List[Tuple[str, str]] = []  # (res_id, value)
    resource_by_id: Dict[str, str] = {}
    preconfig_resource_ids: List[str] = []
    recconfig_resource_ids: List[str] = []
    pre_paths: List[str] = []
    rec_paths: List[str] = []
    definition_path: str = ""

    for ext in root.findall(".//extension[@point='dreisoft.tresos.launcher2.plugin.configuration']"):
        config = ext.find("configuration")
        if config is None:
            continue

        schema = config.find("schema")
        if schema is not None:
            for res in schema.findall("resource"):
                value = res.get("value")
                res_id = res.get("id") or ""
                res_type = (res.get("type") or "").lower()
                if value and res_id:
                    resource_by_id[res_id] = value
                if value and res_type == "xdm":
                    schema_resources.append((res_id, value))

            for tag_name, res_id_list, path_list in (
                ("preconfig", preconfig_resource_ids, pre_paths),
                ("recconfig", recconfig_resource_ids, rec_paths),
            ):
                for conf in schema.findall(tag_name):
                    res_id = conf.get("resourceId")
                    if res_id:
                        res_id_list.append(res_id)

                    path = conf.get("path")
                    if path and path.startswith("ASPath:"):
                        path_list.append(path[7:])

        data_elem = config.find("data")
        if data_elem is not None:
            schema_node = data_elem.find("schemaNode")
            if schema_node is not None:
                path = schema_node.get("path")
                if path and path.startswith("ASPath:"):
                    definition_path = path[7:]

    all_config_resource_ids = preconfig_resource_ids + recconfig_resource_ids

    # Also resolve any preconfig/recconfig resourceId declared outside <schema>
    if not all(rid in resource_by_id for rid in all_config_resource_ids):
        for res in root.findall(".//resource"):
            res_id = res.get("id")
            value = res.get("value")
            if res_id and value and res_id not in resource_by_id:
                resource_by_id[res_id] = value

    if not definition_path:
        raise PackageError(f"No definition path found in {plugin_xml}")

    module = definition_path.rstrip("/").split("/")[-1]

    config_id_set: Set[str] = set(all_config_resource_ids)
    files: List[PackageFile] = []
    seen_paths: Set[str] = set()

    def add_file(path: str, chips: Optional[List[str]] = None) -> None:
        norm = path.replace("\\", "/")
        if norm not in seen_paths:
            seen_paths.add(norm)
            files.append(PackageFile(path=norm, chips=chips or []))

    # Non-pre/rec schema xdm resources first, then preconfig/recconfig resources
    for res_id, res_path in schema_resources:
        if not (res_id and res_id in config_id_set):
            add_file(res_path)
    for res_id, res_path in schema_resources:
        if res_id and res_id in config_id_set:
            add_file(res_path)
    for res_id in all_config_resource_ids:
        res_path = resource_by_id.get(res_id)
        if res_path:
            add_file(res_path)

    # A schema-declared definition is authoritative regardless of its extension.
    # Only plugins without such a source infer chip-conditional autosar definitions.
    exchange_copies: List[str] = []
    autosar_dir = plugin_dir / "autosar"
    autosar_arxmls = (
        sorted(autosar_dir.glob("*.arxml"), key=lambda p: p.name)
        if autosar_dir.is_dir()
        else []
    )
    has_declared_definition = any(
        not (res_id and res_id in config_id_set)
        for res_id, _res_path in schema_resources
    )
    has_xdm_resource = any(pf.path.lower().endswith(".xdm") for pf in files)
    if autosar_arxmls:
        if has_declared_definition or has_xdm_resource:
            for arxml_file in autosar_arxmls:
                rel_path = f"autosar/{arxml_file.name}"
                if rel_path not in seen_paths:
                    exchange_copies.append(rel_path)
        else:
            prefix = f"{module}_"
            for arxml_file in autosar_arxmls:
                stem = arxml_file.stem
                chips = [stem[len(prefix):]] if stem.startswith(prefix) and len(stem) > len(prefix) else []
                add_file(f"autosar/{arxml_file.name}", chips=chips)

    template_roots = [name for name in ('generate_PB', 'generate', 'generate_PC', 'generate_LT')
                      if (plugin_dir / name).is_dir()]
    templates = template_roots[0] if len(template_roots) == 1 else None
    if len(template_roots) > 1:
        import logging
        logging.getLogger(__name__).warning('Ambiguous template roots in %s: %s; explicit selection required',
                                            plugin_dir, ', '.join(template_roots))
    resources = "resource" if (plugin_dir / "resource").exists() else None

    return ModuleManifest(
        module=module,
        definition=definition_path,
        files=files,
        pre=pre_paths,
        rec=rec_paths,
        templates=templates,
        resources=resources,
        exchange_copies=sorted(exchange_copies),
        inferred=True,
    )
