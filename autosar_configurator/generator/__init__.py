"""
Code Generator Package
"""
from .template_engine import TemplateEngine, TemplateLoader
from .generator import CodeGenerator
from .ecum_callouts import (
    EcuMCalloutDriftReport,
    EcuMCalloutSyncResult,
    check_ecum_callout_drift,
    default_ecum_callout_stubs_path,
    parse_userblocks,
    render_ecum_callout_stubs_c,
    sync_ecum_callout_stubs,
)
from .platform_gen import (
    PlatformGenReport,
    generate_platform_artifacts,
    render_comstack_cfg_h,
    render_module_memmap_h,
    render_vbrs_files,
)
from .template_audit import (
    FileParityDetail,
    ModuleAuditResult,
    TemplateAuditReport,
    audit_project_templates,
)

__all__ = [
    'TemplateEngine',
    'TemplateLoader',
    'CodeGenerator',
    'EcuMCalloutDriftReport',
    'EcuMCalloutSyncResult',
    'check_ecum_callout_drift',
    'default_ecum_callout_stubs_path',
    'parse_userblocks',
    'render_ecum_callout_stubs_c',
    'sync_ecum_callout_stubs',
    'PlatformGenReport',
    'FileParityDetail',
    'ModuleAuditResult',
    'TemplateAuditReport',
    'audit_project_templates',
    'generate_platform_artifacts',
    'render_comstack_cfg_h',
    'render_module_memmap_h',
    'render_vbrs_files',
]
