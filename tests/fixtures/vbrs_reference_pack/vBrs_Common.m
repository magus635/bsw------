[!NOCODE!][!//
[!/* Shared vBRS validation and input extraction macros (no code emitted). */!][!//
[!IF "not(node:exists(as:modconf('vBRS')))"!][!//
[!ERROR "Missing required module configuration: vBRS"!][!//
[!ENDIF!][!//
[!IF "not(chip:has('vector_derivative_id'))"!][!//
[!ERROR "Missing required chip metadata: vector_derivative_id"!][!//
[!ENDIF!][!//
[!IF "not(chip:has('core_type'))"!][!//
[!ERROR "Missing required chip metadata: core_type"!][!//
[!ENDIF!][!//
[!IF "not(chip:has('cpu_frequency'))"!][!//
[!ERROR "Missing required chip metadata: cpu_frequency"!][!//
[!ENDIF!][!//
[!IF "not(chip:has('core_count'))"!][!//
[!ERROR "Missing required chip metadata: core_count"!][!//
[!ENDIF!][!//
[!VAR "vBrsDerivId" = "chip:get('vector_derivative_id')"!][!//
[!IF "chip:has('vector_derivative_description')"!][!//
[!VAR "vBrsDerivDesc" = "chip:get('vector_derivative_description')"!][!//
[!ELSE!][!//
[!VAR "vBrsDerivDesc" = "translate($vBrsDerivId, '_', ' ')"!][!//
[!ENDIF!][!//
[!VAR "vBrsCpuCore" = "chip:get('core_type')"!][!//
[!VAR "vBrsCpuMaxFreqHz" = "num:i(chip:get('cpu_frequency'))"!][!//
[!VAR "vBrsCpuCoreAmount" = "num:i(chip:get('core_count'))"!][!//
[!//
[!VAR "vBrsHasOs" = "node:exists(as:modconf('Os'))"!][!//
[!VAR "vBrsCoreCount" = "$StartupOsCoreCount"!][!//
[!VAR "vBrsMultiCore" = "node:exists(as:modconf('vBRS')/vBRSGeneral/vBRSEnableMultiCoreSupport) and node:value(as:modconf('vBRS')/vBRSGeneral/vBRSEnableMultiCoreSupport) = 'true'"!][!//
[!/* Extract vBRS ExecutionInstance and common flags. */!][!//
[!VAR "vBrsExecInst" = "'Application'"!][!//
[!IF "node:exists(as:modconf('vBRS')/vBRSGeneral/vBRSExecutionInstance)"!][!//
[!VAR "vBrsExecInst" = "node:value(as:modconf('vBRS')/vBRSGeneral/vBRSExecutionInstance)"!][!//
[!ENDIF!][!//
[!VAR "vBrsOsInterruptOnly" = "$vBrsHasOs and node:exists(as:modconf('Os')/OsOS/OsUseCase) and node:value(as:modconf('Os')/OsOS/OsUseCase) = 'INTERRUPT_ONLY'"!][!//
[!ENDNOCODE!][!//
