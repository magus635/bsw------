"""
Chip Database
Manages chip definitions and provides chip information for hardware mapping
"""
import logging
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

import yaml

from ..project_paths import legacy_plugins_dir
from .ecu_resource_data import (
    EcuResources,
    flatten_ecu_resources,
    nest_flat_resources,
    normalize_value,
    parse_ecu_resources,
    parse_selectors,
)
from .generic_resource import GenericResourceDef
from .memory_regions import MemoryRegionDef, parse_memory_regions

# Peripheral instances: {resource type: [GenericResourceDef, ...]}
PeripheralResources = Dict[str, List[GenericResourceDef]]

# Legacy chip YAML sections and the resource type each one becomes
LEGACY_SECTIONS = {
    'can_resources': 'can_controller',
    'adc_resources': 'adc_unit',
    'spi_resources': 'spi_unit',
    'intc_sources': 'intc_source',
}

logger = logging.getLogger(__name__)
# Avoid repeating identical checksum mismatch warnings on every reload of the same file.
_warned_checksum_mismatches: Dict[Path, tuple[str, str]] = {}


@dataclass
class PortPinDef:
    """Port pin definition"""
    name: str
    port: str
    pin: int
    alternate_functions: List[str] = field(default_factory=list)
    default_direction: str = "INPUT"  # INPUT, OUTPUT, INOUT
    # Hardware mode number -> function name (e.g. {0: "GPIO", 2: "CAN0_TX"}).
    # Optional; when present it is authoritative for mode numbering, while
    # alternate_functions stays a flat list for existing consumers.
    alt_modes: Dict[int, str] = field(default_factory=dict)


@dataclass
class IntcSourceDef:
    """Interrupt controller source definition"""
    name: str
    vector_number: int
    priority_bits: int = 4
    is_configurable: bool = True


@dataclass
class CanResourceDef:
    """CAN controller resource definition"""
    name: str
    controller_id: int
    max_baudrate: int = 1000000
    supports_fd: bool = False
    mailbox_count: int = 32


@dataclass
class AdcResourceDef:
    """ADC resource definition"""
    name: str
    unit_id: int
    channel_count: int
    resolution_bits: int = 12
    channels: List[int] = field(default_factory=list)


@dataclass
class SpiResourceDef:
    """SPI resource definition"""
    name: str
    unit_id: int
    max_baudrate: int = 10000000
    supports_dma: bool = True


@dataclass
class ChipDefinition:
    """Complete chip definition"""
    name: str
    family: str = ""
    package: str = ""
    description: str = ""

    # Port resources
    ports: Dict[str, List[PortPinDef]] = field(default_factory=dict)

    # Peripheral instances of any type (YAML section "resources").  The typed
    # lists below are the legacy form: still accepted when a chip is built in
    # code, converted into resources when read through effective_resources().
    resources: PeripheralResources = field(default_factory=dict)

    # Legacy peripheral resources
    intc_sources: List[IntcSourceDef] = field(default_factory=list)
    can_resources: List[CanResourceDef] = field(default_factory=list)
    adc_resources: List[AdcResourceDef] = field(default_factory=list)
    spi_resources: List[SpiResourceDef] = field(default_factory=list)

    # Additional metadata
    metadata: Dict[str, Any] = field(default_factory=dict)

    # ECU resources for ecu:get()/ecu:list(): {module: {name: value}}.  The flat
    # key "<module>.<name>" equals the key of the matching .properties entry.
    ecu_resources: EcuResources = field(default_factory=dict)
    resource_version: str = ""
    derivative_uuid: str = ""

    # Value of each selector parameter of a module definition for this chip,
    # keyed "<Module>.<parameter>" (e.g. "Os.OsResourceSubderivative": "Os_THA6412")
    selectors: Dict[str, str] = field(default_factory=dict)

    # Address map (optional YAML section "memory_regions"), see memory_regions.py
    memory_regions: List[MemoryRegionDef] = field(default_factory=list)

    # Checksum stored in the YAML and whether the content no longer matches it
    # (set when loading; content_modified is not written back)
    checksum: str = field(default="", compare=False)
    content_modified: bool = field(default=False, compare=False)

    # Optional explicit identity evidence; legacy metadata remains untouched.
    vector_derivative_id: str = ""
    aliases: List[str] = field(default_factory=list)

    def get_port_pins(self, port_name: str) -> List[PortPinDef]:
        """Get pins for a specific port"""
        return self.ports.get(port_name, [])

    def get_all_pins(self) -> List[PortPinDef]:
        """Get all pins across all ports"""
        pins = []
        for port_pins in self.ports.values():
            pins.extend(port_pins)
        return pins

    def effective_resources(self) -> PeripheralResources:
        """All peripheral instances: ``resources`` plus the legacy typed lists
        converted, where ``resources`` wins for a type it already has."""
        result: PeripheralResources = {t: list(lst) for t, lst in self.resources.items()}
        for res_type, instances in legacy_resources(self).items():
            if res_type not in result and instances:
                result[res_type] = instances
        return result

    def peripheral_counts(self) -> Dict[str, int]:
        """Number of instances per peripheral type."""
        return {t: len(lst) for t, lst in self.effective_resources().items() if lst}


def legacy_resources(chip: 'ChipDefinition') -> PeripheralResources:
    """The legacy typed lists of a chip as generic peripheral instances."""
    result: PeripheralResources = {}
    if chip.can_resources:
        result['can_controller'] = [GenericResourceDef(
            resource_type='can_controller', resource_id=c.name,
            display_name=f"CAN Controller {c.controller_id}",
            properties={'controller_id': c.controller_id, 'max_baudrate': c.max_baudrate,
                        'supports_fd': c.supports_fd, 'mailbox_count': c.mailbox_count})
            for c in chip.can_resources]
    if chip.adc_resources:
        result['adc_unit'] = [GenericResourceDef(
            resource_type='adc_unit', resource_id=a.name,
            display_name=f"ADC Unit {a.unit_id}",
            properties={'unit_id': a.unit_id, 'channel_count': a.channel_count,
                        'resolution_bits': a.resolution_bits, 'channels': list(a.channels)})
            for a in chip.adc_resources]
    if chip.spi_resources:
        result['spi_unit'] = [GenericResourceDef(
            resource_type='spi_unit', resource_id=s.name,
            display_name=f"SPI Unit {s.unit_id}",
            properties={'unit_id': s.unit_id, 'max_baudrate': s.max_baudrate,
                        'supports_dma': s.supports_dma})
            for s in chip.spi_resources]
    if chip.intc_sources:
        result['intc_source'] = [GenericResourceDef(
            resource_type='intc_source', resource_id=i.name, display_name=i.name,
            properties={'vector_number': i.vector_number, 'priority_bits': i.priority_bits,
                        'is_configurable': i.is_configurable})
            for i in chip.intc_sources]
    return result


def parse_peripheral_resources(data: Any) -> PeripheralResources:
    """Validate the ``resources`` section of a chip YAML.

    Raises:
        ValueError: naming the resource type and instance at fault
    """
    if data is None:
        return {}
    if not isinstance(data, dict):
        raise ValueError("resources must be a mapping of resource type -> list of instances")
    result: PeripheralResources = {}
    for res_type, instances in data.items():
        res_type = str(res_type).strip()
        if not res_type:
            raise ValueError("resources: a resource type must not be empty")
        if not isinstance(instances, list):
            raise ValueError(f"resources.{res_type} must be a list of instances")
        seen = set()
        parsed = []
        for index, item in enumerate(instances):
            if not isinstance(item, dict):
                raise ValueError(f"resources.{res_type}[{index}] must be a mapping")
            rid = str(item.get('resource_id', '') or '').strip()
            if not rid:
                raise ValueError(f"resources.{res_type}[{index}]: resource_id must not be empty")
            if rid in seen:
                raise ValueError(f"resources.{res_type}: resource_id '{rid}' appears twice")
            seen.add(rid)
            props = item.get('properties') or {}
            if not isinstance(props, dict):
                raise ValueError(f"resources.{res_type}.{rid}: properties must be a mapping")
            parsed.append(GenericResourceDef(
                resource_type=res_type, resource_id=rid,
                display_name=str(item.get('display_name') or rid),
                properties={str(k): normalize_value(f"resources.{res_type}.{rid}.{k}", v)
                            for k, v in props.items()},
            ))
        result[res_type] = parsed
    return result


def read_properties_flat(path: Path) -> Dict[str, Any]:
    """Flat ``{"module.name": value}`` of one .properties file.

    Keys without a module prefix cannot be represented and are skipped with a warning.
    """
    from .tresos_properties_parser import TresosPropertiesParser

    props = TresosPropertiesParser().parse_file(Path(path)).properties
    nested, skipped = nest_flat_resources(props)
    for key in skipped:
        logger.warning("%s: key '%s' has no module prefix and was skipped", path, key)
    return flatten_ecu_resources(nested)


def ecu_resources_from_properties(properties_paths: List[Path]) -> EcuResources:
    """ECU resources of one or more .properties files, without touching any chip.

    Later files replace earlier values of the same key.
    """
    flat: Dict[str, Any] = {}
    for path in properties_paths:
        flat.update(read_properties_flat(Path(path)))
    return nest_flat_resources(flat)[0]


class ChipDatabase:
    """Database of chip definitions"""

    def __init__(self, data_dir: Optional[Path] = None):
        """Initialize chip database

        Args:
            data_dir: Directory containing chip YAML files
        """
        self._chips: Dict[str, ChipDefinition] = {}
        self._data_dir = data_dir

        if data_dir:
            self._load_chips_from_directory(data_dir)

    @property
    def data_dir(self) -> Optional[Path]:
        """Directory the chip YAML files were loaded from (None for in-memory DBs)"""
        return self._data_dir

    def _load_chips_from_directory(self, data_dir: Path):
        """Load chip definitions from YAML files"""
        if not data_dir.exists():
            return

        for yaml_file in data_dir.glob("*.yaml"):
            try:
                chip = self._load_chip_from_yaml(yaml_file)
                if chip:
                    self._chips[chip.name] = chip
            except Exception as e:
                print(f"Warning: Failed to load chip from {yaml_file}: {e}")

    def _load_chip_from_yaml(self, yaml_path: Path) -> Optional[ChipDefinition]:
        """Load a chip definition from YAML file"""
        with open(yaml_path, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)

        if not data or 'name' not in data:
            return None

        chip = ChipDefinition(
            name=data['name'],
            family=data.get('family', ''),
            package=data.get('package', ''),
            description=data.get('description', ''),
        )

        # Load ports
        if 'ports' in data:
            for port_name, pins_data in data['ports'].items():
                chip.ports[port_name] = [
                    PortPinDef(
                        name=p.get('name', f"{port_name}_{p.get('pin', 0)}"),
                        port=port_name,
                        pin=p.get('pin', 0),
                        alternate_functions=p.get('alternate_functions', []),
                        default_direction=p.get('default_direction', 'INPUT'),
                        alt_modes={int(k): str(v) for k, v in (p.get('modes') or {}).items()}
                    )
                    for p in pins_data
                ]

        # Load INTC sources
        if 'intc_sources' in data:
            chip.intc_sources = [
                IntcSourceDef(
                    name=i['name'],
                    vector_number=i['vector_number'],
                    priority_bits=i.get('priority_bits', 4),
                    is_configurable=i.get('is_configurable', True)
                )
                for i in data['intc_sources']
            ]

        # Load CAN resources
        if 'can_resources' in data:
            chip.can_resources = [
                CanResourceDef(
                    name=c['name'],
                    controller_id=c['controller_id'],
                    max_baudrate=c.get('max_baudrate', 1000000),
                    supports_fd=c.get('supports_fd', False),
                    mailbox_count=c.get('mailbox_count', 32)
                )
                for c in data['can_resources']
            ]

        # Load ADC resources
        if 'adc_resources' in data:
            chip.adc_resources = [
                AdcResourceDef(
                    name=a['name'],
                    unit_id=a['unit_id'],
                    channel_count=a.get('channel_count', 16),
                    resolution_bits=a.get('resolution_bits', 12),
                    channels=a.get('channels', [])
                )
                for a in data['adc_resources']
            ]

        # Load SPI resources
        if 'spi_resources' in data:
            chip.spi_resources = [
                SpiResourceDef(
                    name=s['name'],
                    unit_id=s['unit_id'],
                    max_baudrate=s.get('max_baudrate', 10000000),
                    supports_dma=s.get('supports_dma', True)
                )
                for s in data['spi_resources']
            ]

        chip.metadata = data.get('metadata', {})

        try:
            chip.resources = parse_peripheral_resources(data.get('resources'))
        except ValueError as e:
            raise ValueError(f"{yaml_path}: {e}") from e
        # Legacy sections become resources; the typed lists are not kept, so a
        # loaded chip has one form only and saving writes "resources"
        for section, res_type in LEGACY_SECTIONS.items():
            if section not in data:
                continue
            if res_type in chip.resources:
                logger.warning("%s: '%s' is ignored because resources.%s is present",
                               yaml_path, section, res_type)
                continue
            converted = legacy_resources(chip).get(res_type)
            if converted:
                chip.resources[res_type] = converted
        chip.can_resources, chip.adc_resources = [], []
        chip.spi_resources, chip.intc_sources = [], []

        try:
            chip.ecu_resources = parse_ecu_resources(data.get('ecu_resources'))
        except ValueError as e:
            raise ValueError(f"{yaml_path}: {e}") from e
        chip.resource_version = str(data.get('resource_version', '') or '')
        chip.derivative_uuid = str(data.get('derivative_uuid', '') or '').strip()
        chip.vector_derivative_id = str(data.get('vector_derivative_id', '') or '').strip()
        aliases = data.get('aliases') or []
        if not isinstance(aliases, list) or any(not isinstance(a, str) for a in aliases):
            raise ValueError(f"{yaml_path}: aliases must be a list of strings")
        chip.aliases = [a.strip() for a in aliases if a.strip()]
        try:
            chip.selectors = parse_selectors(data.get('selectors'))
        except ValueError as e:
            raise ValueError(f"{yaml_path}: {e}") from e
        try:
            chip.memory_regions = parse_memory_regions(data.get('memory_regions'))
        except ValueError as e:
            raise ValueError(f"{yaml_path}: {e}") from e

        chip.checksum = str(data.get('checksum', '') or '')
        if chip.checksum:
            from .chip_exporter import chip_checksum
            resolved_path = yaml_path.resolve()
            actual_checksum = chip_checksum(chip)
            if actual_checksum != chip.checksum:
                chip.content_modified = True
                sig = (chip.checksum, actual_checksum)
                if _warned_checksum_mismatches.get(resolved_path) != sig:
                    _warned_checksum_mismatches[resolved_path] = sig
                    logger.warning("%s: content does not match its checksum; the chip data was "
                                   "changed outside the chip designer", yaml_path)
            else:
                _warned_checksum_mismatches.pop(resolved_path, None)

        return chip

    def import_ecu_resources_from_properties(self, chip: ChipDefinition,
                                             properties_paths: List[Path]) -> int:
        """Merge the keys of one or more .properties files into chip.ecu_resources.

        Every key is kept (grouped by the text before its first dot); no
        peripheral modelling is involved.  Later files replace earlier values
        of the same key and the change is logged.

        Returns:
            Number of keys read from the files (keys without a module prefix
            cannot be represented and are skipped with a warning)
        """
        existing = flatten_ecu_resources(chip.ecu_resources)
        total = 0
        for path in properties_paths:
            for key, value in read_properties_flat(Path(path)).items():
                if key in existing and existing[key] != value:
                    logger.info("ECU resource %s replaced: %r -> %r (from %s)",
                                key, existing[key], value, Path(path).name)
                existing[key] = value
                total += 1
        merged, _ = nest_flat_resources(existing)
        chip.ecu_resources = merged
        return total

    def register_chip(self, chip: ChipDefinition):
        """Register a chip definition"""
        self._chips[chip.name] = chip

    def unregister_chip(self, name: str) -> bool:
        """Remove a chip definition from the in-memory database; returns True if removed."""
        return self._chips.pop(name, None) is not None

    def get_chip(self, name: str) -> Optional[ChipDefinition]:
        """Get chip definition by name"""
        return self._chips.get(name)

    def find_chip_by_derivative_uuid(self, derivative_uuid: Optional[str]) -> Optional[ChipDefinition]:
        """Find a chip definition whose ``derivative_uuid`` matches (case-insensitive)."""
        from .chip_identity import ChipCandidate, resolve_chip_identity

        result = resolve_chip_identity(
            [ChipCandidate(chip, source="library") for chip in self._chips.values()],
            derivative_uuid=derivative_uuid,
        )
        return result.chip

    def list_chips(self) -> List[str]:
        """List all available chip names"""
        return sorted(self._chips.keys())

    def list_chips_by_family(self, family: str) -> List[str]:
        """List chips belonging to a specific family"""
        return sorted([
            name for name, chip in self._chips.items()
            if chip.family == family
        ])

    def detect_chip_from_project(self, project_path: Path) -> Optional[str]:
        """Attempt to detect chip from project files

        Looks for .dpa file or other configuration files that specify the chip.
        """
        # Try to find .dpa file
        dpa_files = list(project_path.glob("*.dpa"))
        if dpa_files:
            # Parse .dpa file to extract chip info
            try:
                with open(dpa_files[0], 'r', encoding='utf-8') as f:
                    content = f.read()
                    # Look for derivative or chip name patterns
                    # This is a simplified detection - real implementation
                    # would parse the XML structure
                    for chip_name in self._chips.keys():
                        if chip_name in content:
                            return chip_name
            except Exception:
                pass

        # Try to find in Mcu configuration
        mcu_configs = list(project_path.rglob("*Mcu*.arxml"))
        for mcu_config in mcu_configs:
            try:
                with open(mcu_config, 'r', encoding='utf-8') as f:
                    content = f.read()
                    for chip_name in self._chips.keys():
                        if chip_name in content:
                            return chip_name
            except Exception:
                pass

        return None

    @staticmethod
    def create_default_database() -> 'ChipDatabase':
        """Create a database with built-in chip definitions"""
        db = ChipDatabase()

        # THA6206 - Medium package
        tha6206 = ChipDefinition(
            name="THA6206_LFBGA292",
            family="THA6",
            package="LFBGA292",
            description="Automotive MCU with CAN/LIN/SPI",
        )

        # Add port definitions
        for port_letter in ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']:
            tha6206.ports[f"PORT_{port_letter}"] = [
                PortPinDef(
                    name=f"P{port_letter}{i}",
                    port=f"PORT_{port_letter}",
                    pin=i,
                    alternate_functions=[f"GPIO", f"ALT1", f"ALT2"]
                )
                for i in range(16)
            ]

        # Add CAN controllers
        tha6206.can_resources = [
            CanResourceDef(name="CAN0", controller_id=0, max_baudrate=1000000, supports_fd=True, mailbox_count=64),
            CanResourceDef(name="CAN1", controller_id=1, max_baudrate=1000000, supports_fd=True, mailbox_count=64),
            CanResourceDef(name="CAN2", controller_id=2, max_baudrate=1000000, supports_fd=False, mailbox_count=32),
        ]

        # Add ADC
        tha6206.adc_resources = [
            AdcResourceDef(name="ADC0", unit_id=0, channel_count=16, resolution_bits=12,
                          channels=list(range(16))),
            AdcResourceDef(name="ADC1", unit_id=1, channel_count=16, resolution_bits=12,
                          channels=list(range(16))),
        ]

        # Add SPI
        tha6206.spi_resources = [
            SpiResourceDef(name="SPI0", unit_id=0, max_baudrate=20000000, supports_dma=True),
            SpiResourceDef(name="SPI1", unit_id=1, max_baudrate=20000000, supports_dma=True),
            SpiResourceDef(name="SPI2", unit_id=2, max_baudrate=10000000, supports_dma=True),
        ]

        db.register_chip(tha6206)

        # THA610X - Small package
        tha610x = ChipDefinition(
            name="THA610X_LFBGA180",
            family="THA6",
            package="LFBGA180",
            description="Automotive MCU - Entry level",
        )

        for port_letter in ['A', 'B', 'C', 'D']:
            tha610x.ports[f"PORT_{port_letter}"] = [
                PortPinDef(
                    name=f"P{port_letter}{i}",
                    port=f"PORT_{port_letter}",
                    pin=i,
                    alternate_functions=[f"GPIO", f"ALT1"]
                )
                for i in range(16)
            ]

        tha610x.can_resources = [
            CanResourceDef(name="CAN0", controller_id=0, max_baudrate=1000000, supports_fd=False, mailbox_count=32),
            CanResourceDef(name="CAN1", controller_id=1, max_baudrate=500000, supports_fd=False, mailbox_count=16),
        ]

        tha610x.adc_resources = [
            AdcResourceDef(name="ADC0", unit_id=0, channel_count=8, resolution_bits=12,
                          channels=list(range(8))),
        ]

        tha610x.spi_resources = [
            SpiResourceDef(name="SPI0", unit_id=0, max_baudrate=10000000, supports_dma=True),
        ]

        db.register_chip(tha610x)

        # THA6412 - Large package
        tha6412 = ChipDefinition(
            name="THA6412_BGA516",
            family="THA6",
            package="BGA516",
            description="Automotive MCU - High Performance",
        )

        for port_letter in ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L']:
            tha6412.ports[f"PORT_{port_letter}"] = [
                PortPinDef(
                    name=f"P{port_letter}{i}",
                    port=f"PORT_{port_letter}",
                    pin=i,
                    alternate_functions=[f"GPIO", f"ALT1", f"ALT2", f"ALT3"]
                )
                for i in range(16)
            ]

        tha6412.can_resources = [
            CanResourceDef(name=f"CAN{i}", controller_id=i, max_baudrate=1000000, supports_fd=True, mailbox_count=64)
            for i in range(6)
        ]

        tha6412.adc_resources = [
            AdcResourceDef(name=f"ADC{i}", unit_id=i, channel_count=24, resolution_bits=12,
                          channels=list(range(24)))
            for i in range(3)
        ]

        tha6412.spi_resources = [
            SpiResourceDef(name=f"SPI{i}", unit_id=i, max_baudrate=25000000, supports_dma=True)
            for i in range(4)
        ]

        db.register_chip(tha6412)

        return db

    def load_from_properties_file(self, properties_path: Path) -> Optional[ChipDefinition]:
        """Load a chip definition from an EB Tresos properties file.

        Args:
            properties_path: Path to the .properties file

        Returns:
            ChipDefinition if successful, None otherwise
        """
        from .tresos_properties_parser import build_chip_from_properties

        try:
            chip = build_chip_from_properties(properties_path)
            self.register_chip(chip)
            return chip
        except Exception as e:
            print(f"Warning: Failed to load chip from properties {properties_path}: {e}")
            return None

    def scan_for_properties_files(self, search_path: Path) -> List[str]:
        """Scan a directory for properties files and load chip definitions.

        Args:
            search_path: Directory to scan (e.g., EB Tresos plugins path)

        Returns:
            List of chip names that were loaded
        """
        from .tresos_properties_parser import find_properties_files

        loaded = []
        for props_file in find_properties_files(search_path):
            chip = self.load_from_properties_file(props_file)
            if chip:
                loaded.append(chip.name)

        return loaded

    def detect_and_load_from_project(self, project_path: Path) -> Optional[ChipDefinition]:
        """Detect chip from project and load from properties if available.

        Searches for properties files in the project's Def/plugins directory
        and loads the chip definition.

        Args:
            project_path: Path to the EB Tresos project

        Returns:
            ChipDefinition if found, None otherwise
        """
        # Common locations for properties files in EB Tresos projects
        search_paths = [
            legacy_plugins_dir(project_path),
            project_path / "plugins",
            legacy_plugins_dir(project_path.parent),
        ]

        # Also check TRESOS_PLUGINS_PATH environment variable
        import os
        tresos_plugins = os.environ.get('TRESOS_PLUGINS_PATH')
        if tresos_plugins:
            search_paths.append(Path(tresos_plugins))

        for search_path in search_paths:
            if search_path.exists():
                # Look for Resource plugin directories
                for resource_dir in search_path.glob("Resource_*"):
                    if resource_dir.is_dir():
                        props_files = list(resource_dir.glob("resource/*.properties"))
                        if props_files:
                            # Load the first matching properties file
                            chip = self.load_from_properties_file(props_files[0])
                            if chip:
                                return chip

        return None


_default_db_cache: Dict[str, Any] = {"signature": None, "db": None}


def default_chips_dir() -> Path:
    """The chip YAML directory shipped with the package (autosar_configurator/data/chips)"""
    return Path(__file__).resolve().parent.parent.parent / "data" / "chips"


def get_default_chip_database() -> ChipDatabase:
    """Shared database over the packaged chip directory.

    Reloaded automatically when a YAML file in the directory is added, removed
    or modified, so chips saved by the designer are picked up.
    """
    data_dir = default_chips_dir()
    try:
        signature = tuple(sorted(
            (f.name, f.stat().st_mtime_ns) for f in data_dir.glob("*.yaml")
        ))
    except OSError:
        signature = ()
    if _default_db_cache["db"] is None or _default_db_cache["signature"] != signature:
        _default_db_cache["db"] = ChipDatabase(data_dir)
        _default_db_cache["signature"] = signature
    return _default_db_cache["db"]
