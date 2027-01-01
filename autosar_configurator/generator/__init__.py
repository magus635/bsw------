"""
Code Generator Package
"""
from .template_engine import TemplateEngine, TemplateLoader
from .generator import CodeGenerator
from .userblock_merge import (
    UNRECOGNIZED_USERBLOCKS_PLACEHOLDER,
    UserBlockMergeError,
    UserBlockMergeResult,
    merge_userblocks,
    parse_userblock_spans,
    parse_userblocks,
    write_merged_userblock_file,
)
from .ecum_callouts import (
    EcuMCalloutDriftReport,
    EcuMCalloutSyncResult,
    check_ecum_callout_drift,
    default_ecum_callout_stubs_path,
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
    'UNRECOGNIZED_USERBLOCKS_PLACEHOLDER',
    'UserBlockMergeError',
    'UserBlockMergeResult',
    'merge_userblocks',
    'parse_userblock_spans',
    'write_merged_userblock_file',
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
