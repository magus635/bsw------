"""
Definition Model - ECUC Definition (DEF) layer
Represents the "blueprint" or "template" from ECUC-DEF ARXML files
"""
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
from enum import Enum


class EcucParameterType(Enum):
    """ECUC parameter types"""
    ENUMERATION = "ECUC-ENUMERATION-PARAM-DEF"
    INTEGER = "ECUC-INTEGER-PARAM-DEF"
    FLOAT = "ECUC-FLOAT-PARAM-DEF"
    BOOLEAN = "ECUC-BOOLEAN-PARAM-DEF"
    STRING = "ECUC-STRING-PARAM-DEF"
    MULTILINE_STRING = "ECUC-MULTILINE-STRING-PARAM-DEF"
    FUNCTION = "ECUC-FUNCTION-NAME-DEF"
    LINKER_SYMBOL = "ECUC-LINKER-SYMBOL-DEF"
    ADD_INFO = "ECUC-ADD-INFO-PARAM-DEF"


class ConfigClass:
    """Constants for config class types"""
    PRE_COMPILE = "PRE-COMPILE"
    LINK_TIME = "LINK-TIME"
    POST_BUILD = "POST-BUILD"


@dataclass
class EcucParameterDef:
    """ECUC Parameter Definition (ECUC-*-PARAM-DEF)
    
    Defines what a parameter CAN be configured to (constraints, type, range)
    """
    short_name: str
    param_type: EcucParameterType
    description: str = ""
    
    # Multiplicity constraints
    lower_multiplicity: int = 0
    upper_multiplicity: int = 1
    
    # Default value
    default_value: Any = None
    
    # Type-specific constraints
    # For ENUMERATION
    literals: Optional[List[str]] = None  # e.g., ["SARADC0", "SARADC1", ...]
    
    # For INTEGER/FLOAT
    min_value: Optional[float] = None  # e.g., 2
    max_value: Optional[float] = None  # e.g., 320
    
    # Metadata
    symbolic_name_value: bool = False
    with_auto: bool = False
    scope: str = "LOCAL"
    origin: str = "AUTOSAR_ECUC"

    # Display metadata (ARXML ADMIN-DATA / SDG GID="DV:Display"): the format the
    # original tool shows a value in ("HEX"), and the unit a frequency or period
    # is written in (BaseUnit "HZ" shown as Unit "MHZ")
    display_format: Optional[str] = None
    display_unit: Optional[str] = None
    display_base_unit: Optional[str] = None
    
    # Full path for reference
    definition_ref: str = ""  # Will be set during parsing

    # Logic Loop attributes (Pre-compile/Link-time/Post-build)
    config_class: Optional[str] = None  # e.g., "PRE-COMPILE"
    config_variant: Optional[str] = None # e.g., "VARIANT-PRE-COMPILE"

    # XDM dynamic expressions (stored for UI tooltip/debug, resolved via .properties)
    default_expr: Optional[str] = None   # e.g., "ecu:list('Adc.RequestSrcPrio')[1]"
    range_expr: Optional[str] = None     # e.g., "ecu:list('Adc.HwUnitId')"
    # What applies when those expressions cannot be evaluated for the project's chip
    static_default: Any = None
    static_literals: Optional[List[str]] = None
    # True once a chip expression has been evaluated into default_value
    # (xdm_expression_resolver.apply_chip_expressions, ecuc_def_parser with constraints).
    # Such a default depends on the selected chip, so it is not part of the baseline
    # (design §6.5: the DEFAULT layer takes static default_value only).
    # Serialization ignores this field.
    default_is_computed: bool = False
    # The default_value before the first chip expression replaced it (None when the
    # definition never had a static default). Kept for debugging and regeneration;
    # static_default holds the fallback of default_expr, which is the same value.
    static_default_value: Any = field(default=None, repr=False)

    def set_computed_default(self, value: Any) -> None:
        """Record the value a chip expression produced, keeping the static default.

        The first call keeps the current ``default_value`` as ``static_default_value``;
        later calls only replace the computed value.
        """
        if not self.default_is_computed:
            self.static_default_value = self.default_value
            self.default_is_computed = True
        self.default_value = value

    # XDM ENABLE condition (XPath, context: this parameter); false -> not part of the
    # configuration. For a v:lst of values it is the list's condition.
    enable_expr: Optional[str] = None
    # Line of that condition in the definition file (None when unknown)
    enable_line: Optional[int] = None

    @property
    def is_required(self) -> bool:
        """Check if this parameter is mandatory"""
        return self.lower_multiplicity >= 1

    @property
    def has_enable_or_default(self) -> bool:
        """True when the definition marks the parameter conditionally part of the
        configuration (XDM ENABLE), or gives it a default.

        EB may leave such parameters out of the configuration (enabled only under
        their condition; the tool applies their default). Callers that report a
        missing parameter can use this to say the miss may be definitional rather
        than an oversight.
        """
        return bool(self.enable_expr) or self.default_expr is not None or self.default_value is not None

    @property
    def path(self) -> str:
        """Compatibility property for definition_ref"""
        return self.definition_ref


@dataclass
class EcucReferenceDef:
    """ECUC Reference Definition (container, choice, symbolic, foreign, or instance)

    Defines a reference to another container or an external/system non-ECUC element.
    For choice references, multiple destination types are allowed.
    """
    short_name: str
    description: str = ""

    # Target specification
    destination_ref: str = ""  # e.g., "/AUTOSAR/EcucDefs/Mcu/McuModuleConfiguration/..."
    destination_type: str = "ECUC-PARAM-CONF-CONTAINER-DEF"

    # Reference kind: "CONTAINER" | "FOREIGN" | "INSTANCE"
    reference_kind: str = "CONTAINER"
    destination_meta_class: str = ""
    destination_context: List[str] = field(default_factory=list)

    # Choice reference: multiple allowed destination paths
    choice_destination_refs: list = None  # e.g., ["/AUTOSAR/.../AdcHwUnit", "/AUTOSAR/.../CanController", ...]

    # Multiplicity
    lower_multiplicity: int = 0
    upper_multiplicity: int = 1

    # Metadata
    scope: str = "LOCAL"
    origin: str = "AUTOSAR_ECUC"

    # Full path
    definition_ref: str = ""

    # XDM ENABLE condition (see EcucParameterDef.enable_expr)
    enable_expr: Optional[str] = None
    enable_line: Optional[int] = None

    def __post_init__(self):
        if self.choice_destination_refs is None:
            self.choice_destination_refs = []

    @property
    def targets_container(self) -> bool:
        """True when this reference targets an ECUC container rather than a foreign/instance element."""
        return self.reference_kind == "CONTAINER"

    @property
    def is_foreign_reference(self) -> bool:
        """True for ECUC-FOREIGN-REFERENCE-DEF definitions."""
        return self.reference_kind == "FOREIGN"

    @property
    def is_instance_reference(self) -> bool:
        """True for ECUC-INSTANCE-REFERENCE-DEF definitions."""
        return self.reference_kind == "INSTANCE"

    @property
    def is_choice_reference(self) -> bool:
        """Check if this is a choice reference (multiple destination types)"""
        return len(self.choice_destination_refs) > 1

    @property
    def is_required(self) -> bool:
        """Check if this reference is mandatory"""
        return self.lower_multiplicity >= 1

    @property
    def path(self) -> str:
        """Compatibility property for definition_ref"""
        return self.definition_ref


@dataclass
class EcucContainerDef:
    """ECUC Container Definition (ECUC-PARAM-CONF-CONTAINER-DEF)
    
    Defines what a container CAN contain (parameters, sub-containers, references)
    """
    short_name: str
    description: str = ""
    
    # Multiplicity constraints (how many instances can be created)
    lower_multiplicity: int = 0
    upper_multiplicity: int = 1  # -1 for unlimited (*)
    
    # Parameters that can be configured
    parameters: Dict[str, EcucParameterDef] = field(default_factory=dict)
    
    # References to other containers
    references: Dict[str, EcucReferenceDef] = field(default_factory=dict)
    
    # Sub-container definitions (nested containers)
    sub_containers: Dict[str, 'EcucContainerDef'] = field(default_factory=dict)
    
    # Metadata
    scope: str = "LOCAL"
    origin: str = "AUTOSAR_ECUC"
    post_build_variant_multiplicity: bool = False
    multiple_configuration_container: bool = False
    is_choice: bool = False

    # Full path for reference
    definition_ref: str = ""

    # XDM dynamic expression for upper multiplicity
    upper_multiplicity_expr: Optional[str] = None  # e.g., "num:i(count(ecu:list('Adc.HwUnitId')))"

    # XDM ENABLE conditions (XPath); false -> not part of the configuration.
    # enable_expr: on the v:ctr / v:chc itself (context: the instance);
    # list_enable_expr: on the enclosing v:lst (context: the list, i.e. all instances)
    enable_expr: Optional[str] = None
    list_enable_expr: Optional[str] = None
    # Lines of those conditions in the definition file (None when unknown)
    enable_line: Optional[int] = None
    list_enable_line: Optional[int] = None
    # Defined inside an XDM v:lst (instances live in a list node); False for a single
    # v:ctr / v:chc, whose instance sits directly in its parent container
    in_list: bool = False
    # True when XDM declares static <a:da name="ENABLE" value="false"/> on this container or
    # its enclosing v:lst (disabled by default / optional unless explicitly enabled).
    default_disabled: bool = False

    @property
    def is_required(self) -> bool:
        """Check if at least one instance is required"""
        return self.lower_multiplicity >= 1
    
    @property
    def is_multiple(self) -> bool:
        """Check if multiple instances are allowed"""
        return self.upper_multiplicity == -1 or self.upper_multiplicity > 1
    
    @property
    def multiplicity_str(self) -> str:
        """Get multiplicity as string (e.g., '1..6', '0..*')"""
        upper = "*" if self.upper_multiplicity == -1 else str(self.upper_multiplicity)
        return f"{self.lower_multiplicity}..{upper}"

    @property
    def path(self) -> str:
        """Compatibility property for definition_ref"""
        return self.definition_ref
    
    def add_parameter(self, param_def: EcucParameterDef):
        """Add a parameter definition"""
        self.parameters[param_def.short_name] = param_def
    
    def add_reference(self, ref_def: EcucReferenceDef):
        """Add a reference definition"""
        self.references[ref_def.short_name] = ref_def
    
    def add_sub_container(self, container_def: 'EcucContainerDef'):
        """Add a sub-container definition"""
        self.sub_containers[container_def.short_name] = container_def

    def vendor_reference(self, param_name: str) -> Optional[str]:
        """Reference a vendor value file stores as a textual parameter (RegionSelect
        holding the target of MemoryBlockRef): the reference of that name, or the only
        reference of a container the parameter is named after. None otherwise."""
        if param_name in self.parameters:
            return None
        if param_name in self.references:
            return param_name
        container_refs = [k for k, r in self.references.items() if getattr(r, "targets_container", True)]
        if param_name == self.short_name and len(container_refs) == 1:
            return container_refs[0]
        return None


@dataclass
class EcucModuleDef:
    """ECUC Module Definition (ECUC-MODULE-DEF)
    
    Top-level definition of a BSW module (e.g., Adc, Mcu, Port)
    """
    short_name: str  # e.g., "Adc"
    description: str = ""
    
    # Top-level containers
    containers: Dict[str, EcucContainerDef] = field(default_factory=dict)

    # Module-level parameters (v:var directly on the module, not inside containers)
    # e.g., OsResourceSubderivative in Os.xdm
    parameters: Dict[str, 'EcucParameterDef'] = field(default_factory=dict)
    
    # Metadata
    admin_data: Dict[str, str] = field(default_factory=dict)
    category: str = ""
    
    # API version info (optional)
    api_service_prefix: str = ""
    
    # Full path
    definition_ref: str = ""

    # Actual path of the module in its definition file (/<AR-PACKAGE>/<Module>, e.g.
    # /THA6_ASR21/Os for an EB XDM). Configuration files must use it as DEFINITION-REF
    # prefix; definition_ref above keeps the /AUTOSAR/EcucDefs form used internally.
    ar_path: str = ""

    # Supported ECUC IMPLEMENTATION-CONFIG-VARIANT values declared by the module definition
    supported_config_variants: List[str] = field(default_factory=list)

    def default_config_variant(self) -> str:
        """Derive the initial IMPLEMENTATION-CONFIG-VARIANT for a new configuration."""
        from .configuration_model import DEFAULT_CONFIG_VARIANT, normalize_config_variant

        supported = [
            normalize_config_variant(v)
            for v in (self.supported_config_variants or [])
            if v
        ]
        icv_param = self.parameters.get("IMPLEMENTATION_CONFIG_VARIANT")
        if icv_param is not None and icv_param.default_value not in (None, ""):
            cand = normalize_config_variant(icv_param.default_value)
            if not supported or cand in supported:
                return cand
        if supported:
            if DEFAULT_CONFIG_VARIANT in supported:
                return DEFAULT_CONFIG_VARIANT
            return supported[0]
        return DEFAULT_CONFIG_VARIANT

    @property
    def path(self) -> str:
        """Compatibility property for definition_ref"""
        return self.definition_ref
    
    def add_container(self, container_def: EcucContainerDef):
        """Add a top-level container definition"""
        self.containers[container_def.short_name] = container_def
    
    def get_container_def(self, path: str) -> Optional[EcucContainerDef]:
        """Get container definition by path
        
        Args:
            path: e.g., "AdcConfigSet" or "AdcConfigSet/AdcHwUnit"
                  Also handles EB Tresos instance-indexed paths like
                  "OsCoreIdMappingConfig_0/OsCoreMemoryProtection_1"
        """
        import re
        parts = path.split('/')
        current = self.containers.get(parts[0])

        # EB Tresos fallback: strip trailing instance-index suffix.  EB names the
        # instances _N (pure digits) or _U<N> / _<letter>N (e.g. CanTrcvChannel_U12).
        if current is None:
            stripped = re.sub(r'_\w*\d+$', '', parts[0])
            if stripped != parts[0]:
                current = self.containers.get(stripped)

        for part in parts[1:]:
            if current is None:
                return None
            sub = current.sub_containers.get(part)
            if sub is None:
                # EB Tresos fallback: strip trailing instance-index suffix
                stripped = re.sub(r'_\w*\d+$', '', part)
                if stripped != part:
                    sub = current.sub_containers.get(stripped)
            current = sub

        return current

