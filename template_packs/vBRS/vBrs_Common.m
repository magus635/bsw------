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
[!/* Resolve OS core mapping (supports user OsCoreIdMappingConfig and MICROSAR OsCore). */!][!//
[!VAR "vBrsHasOs" = "node:exists(as:modconf('Os'))"!][!//
[!VAR "vBrsHasUserOsMap" = "false()"!][!//
[!VAR "vBrsHasMsrOsCore" = "false()"!][!//
[!VAR "vBrsCoreCount" = "num:i(0)"!][!//
[!VAR "vBrsUsedPhysCores" = "','"!]
[!IF "$vBrsHasOs"!][!//
[!IF "node:exists(as:modconf('Os')/OsCoreIdMappingConfig) and count(as:modconf('Os')/OsCoreIdMappingConfig/*) > 0"!][!//
[!VAR "vBrsHasUserOsMap" = "true()"!][!//
[!VAR "vBrsCoreCount" = "num:i(count(as:modconf('Os')/OsCoreIdMappingConfig/*))"!][!//
[!ELSEIF "node:exists(as:modconf('Os')/OsCore) and count(as:modconf('Os')/OsCore/*) > 0"!][!//
[!VAR "vBrsHasMsrOsCore" = "true()"!][!//
[!VAR "vBrsCoreCount" = "num:i(count(as:modconf('Os')/OsCore/*))"!][!//
[!ENDIF!][!//
[!ENDIF!][!//
[!//
[!VAR "vBrsMultiCore" = "node:exists(as:modconf('vBRS')/vBRSGeneral/vBRSEnableMultiCoreSupport) and node:value(as:modconf('vBRS')/vBRSGeneral/vBRSEnableMultiCoreSupport) = 'true'"!][!//
[!IF "$vBrsMultiCore and $vBrsCoreCount = 0"!][!//
[!ERROR "vBRSEnableMultiCoreSupport is enabled, but Os has no core mapping (OsCoreIdMappingConfig / OsCore)"!][!//
[!ENDIF!][!//
[!//
[!/* Validate STACK_C<phys> exists in memory layout for every mapped core (or STACK_C0 when no OS cores). */!][!//
[!IF "$vBrsHasUserOsMap"!][!//
[!VAR "_idx" = "num:i(0)"!][!//
[!LOOP "as:modconf('Os')/OsCoreIdMappingConfig/*"!][!//
[!IF "node:exists(./OsPhysicalCoreId)"!][!//
[!VAR "_phys" = "num:i(node:value(./OsPhysicalCoreId))"!][!//
[!ELSEIF "node:refexists(./OsCoreId) and node:exists(node:ref(./OsCoreId)/EcucCoreId)"!][!//
[!VAR "_phys" = "num:i(node:value(node:ref(./OsCoreId)/EcucCoreId))"!][!//
[!ELSE!][!//
[!VAR "_phys" = "$_idx"!][!//
[!ENDIF!][!//
[!VAR "_stackName" = "concat('STACK_C', $_phys)"!][!//
[!IF "not(memmap:has-region($_stackName))"!][!//
[!ERROR!]Missing startup stack region in memory layout: [!"$_stackName"!][!ENDERROR!][!//
[!ENDIF!][!//
[!VAR "vBrsUsedPhysCores" = "concat($vBrsUsedPhysCores, $_phys, ',')"!][!//
[!VAR "_idx" = "num:i($_idx + 1)"!][!//
[!ENDLOOP!][!//
[!ELSEIF "$vBrsHasMsrOsCore"!][!//
[!VAR "_idx" = "num:i(0)"!][!//
[!LOOP "as:modconf('Os')/OsCore/*"!][!//
[!IF "node:exists(./OsPhysicalCoreId)"!][!//
[!VAR "_phys" = "num:i(node:value(./OsPhysicalCoreId))"!][!//
[!ELSEIF "node:exists(./OsCoreId) and node:refexists(./OsCoreId) and node:exists(node:ref(./OsCoreId)/EcucCoreId)"!][!//
[!VAR "_phys" = "num:i(node:value(node:ref(./OsCoreId)/EcucCoreId))"!][!//
[!ELSEIF "node:exists(./OsCoreId) and num:isnumber(node:value(./OsCoreId))"!][!//
[!VAR "_phys" = "num:i(node:value(./OsCoreId))"!][!//
[!ELSE!][!//
[!VAR "_phys" = "$_idx"!][!//
[!ENDIF!][!//
[!VAR "_stackName" = "concat('STACK_C', $_phys)"!][!//
[!IF "not(memmap:has-region($_stackName))"!][!//
[!ERROR!]Missing startup stack region in memory layout: [!"$_stackName"!][!ENDERROR!][!//
[!ENDIF!][!//
[!VAR "vBrsUsedPhysCores" = "concat($vBrsUsedPhysCores, $_phys, ',')"!][!//
[!VAR "_idx" = "num:i($_idx + 1)"!][!//
[!ENDLOOP!][!//
[!ELSE!][!//
[!IF "not(memmap:has-region('STACK_C0'))"!][!//
[!ERROR "Missing startup stack region in memory layout: STACK_C0"!][!//
[!ENDIF!][!//
[!ENDIF!][!//
[!//
[!/* Extract vBRS ExecutionInstance and common flags. */!][!//
[!VAR "vBrsExecInst" = "'Application'"!][!//
[!IF "node:exists(as:modconf('vBRS')/vBRSGeneral/vBRSExecutionInstance)"!][!//
[!VAR "vBrsExecInst" = "node:value(as:modconf('vBRS')/vBRSGeneral/vBRSExecutionInstance)"!][!//
[!ENDIF!][!//
[!VAR "vBrsOsInterruptOnly" = "$vBrsHasOs and node:exists(as:modconf('Os')/OsOS/OsUseCase) and node:value(as:modconf('Os')/OsOS/OsUseCase) = 'INTERRUPT_ONLY'"!][!//
[!ENDNOCODE!][!//
