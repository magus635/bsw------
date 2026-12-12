[!NOCODE!]
[!IF "not(var:defined('COMM_COMMON_M_INCLUDED'))"!][!//
[!VAR "COMM_COMMON_M_INCLUDED" = "'true'"!][!//

[!/* ============================================================================
 *  ComM_Common.m
 *  Shared EB Tresos model analysis and helper macros for ComM
 *  (Aligned with Vector ComM Java Generator / ComStackLib pre-compile ABI)
 * ============================================================================ */!]

[!/* --- Helper: Map lookup (map stores key::=val~ entries; sets g_Ret) --- */!]
[!MACRO "ComM_MapGet", "mapStr"="", "key"="", "defaultVal"=""!][!NOCODE!]
[!IF "not(var:defined('mapStr')) or $mapStr = ''"!][!VAR "mapStr" = "''"!][!ENDIF!]
[!IF "not(var:defined('defaultVal'))"!][!VAR "defaultVal" = "''"!][!ENDIF!]
[!IF "$key != '' and contains(concat('~', $mapStr), concat('~', $key, '::='))"!]
  [!VAR "g_Ret" = "substring-before(substring-after(concat('~', $mapStr), concat('~', $key, '::=')), '~')"!]
[!ELSE!]
  [!VAR "g_Ret" = "$defaultVal"!]
[!ENDIF!]
[!ENDNOCODE!][!ENDMACRO!]

[!/* --- Helper: Set membership test (sets g_Ret = 'true'/'false') --- */!]
[!MACRO "ComM_SetHas", "setStr"="", "item"=""!][!NOCODE!]
[!IF "$item != '' and contains(concat('~', $setStr), concat('~', $item, '~'))"!]
  [!VAR "g_Ret" = "'true'"!]
[!ELSE!]
  [!VAR "g_Ret" = "'false'"!]
[!ENDIF!]
[!ENDNOCODE!][!ENDMACRO!]

[!/* --- Helper: Zero-pad non-negative integer to width digits (sets g_Ret) --- */!]
[!MACRO "ComM_ZeroPad", "val"="0", "width"="6", "_s"="", "_len"="", "_zeros"=""!][!NOCODE!]
[!VAR "_zeros" = "'0000000000000000'"!]
[!VAR "_s" = "string(num:i($val))"!]
[!VAR "_len" = "num:i(string-length($_s))"!]
[!IF "num:i($_len) < num:i($width)"!]
  [!VAR "g_Ret" = "concat(substring($_zeros, 1, num:i(num:i($width) - num:i($_len))), $_s)"!]
[!ELSE!]
  [!VAR "g_Ret" = "$_s"!]
[!ENDIF!]
[!ENDNOCODE!][!ENDMACRO!]

[!/* --- Helper: Format 0..255 integer as 0xXXu (sets g_Ret) --- */!]
[!MACRO "ComM_FormatHex2", "val"="0", "_hex"=""!][!NOCODE!]
[!VAR "_hex" = "text:toupper(substring-after(num:inttohex(num:i($val), num:i(2)), '0x'))"!]
[!VAR "g_Ret" = "concat('0x', $_hex, 'u')"!]
[!ENDNOCODE!][!ENDMACRO!]

[!/* --- Helper: Extract last '/' segment of a path (sets g_Ret) --- */!]
[!MACRO "ComM_LastSeg", "p"="", "_cur"=""!][!NOCODE!]
[!VAR "_cur" = "string($p)"!]
[!LOOP "text:split($_cur, '/')"!]
  [!VAR "_cur" = "."!]
[!ENDLOOP!]
[!VAR "g_Ret" = "$_cur"!]
[!ENDNOCODE!][!ENDMACRO!]

[!/* --- Helper: Wrapper-safe collection of child container paths matching childDef (sets g_Ret) --- */!]
[!MACRO "ComM_CollectChildPaths", "childDef"="", "_res"="", "_match"="", "_p"=""!][!NOCODE!]
[!VAR "_res" = "''"!]
[!LOOP "*"!]
  [!VAR "_match" = "'false'"!]
  [!IF "node:name(.) = $childDef or DEFINITION-NAME = $childDef"!]
    [!VAR "_match" = "'true'"!]
  [!ENDIF!]
  [!IF "$_match = 'true'"!]
    [!IF "count(*) > 0 and *[1]/DEFINITION-REF = DEFINITION-REF"!]
      [!LOOP "*"!]
        [!VAR "_p" = "node:path(.)"!]
        [!VAR "_res" = "concat($_res, $_p, '~')"!]
      [!ENDLOOP!]
    [!ELSE!]
      [!VAR "_p" = "node:path(.)"!]
      [!VAR "_res" = "concat($_res, $_p, '~')"!]
    [!ENDIF!]
  [!ENDIF!]
[!ENDLOOP!]
[!VAR "g_Ret" = "$_res"!]
[!ENDNOCODE!][!ENDMACRO!]

[!/* --- Helper: Resolve reference path cleanly (sets g_Ret) --- */!]
[!MACRO "ComM_ResolveRefPath", "refVal"=""!][!NOCODE!]
[!VAR "g_Ret" = "''"!]
[!IF "$refVal != '' and node:exists(node:ref($refVal))"!]
  [!VAR "g_Ret" = "node:path(node:ref($refVal))"!]
[!ENDIF!]
[!ENDNOCODE!][!ENDMACRO!]

[!/* --- Helper: Integer width & invalid sentinel helpers (sets g_Ret) --- */!]
[!MACRO "ComM_Width", "cnt"="0", "reserveInvalid"="'false'", "_max"=""!][!NOCODE!]
[!VAR "_max" = "num:i($cnt)"!]
[!IF "$reserveInvalid = 'true'"!]
  [!VAR "_max" = "num:i($_max + 1)"!]
[!ENDIF!]
[!IF "num:i($_max) <= 255"!]
  [!VAR "g_Ret" = "'uint8'"!]
[!ELSEIF "num:i($_max) <= 65535"!]
  [!VAR "g_Ret" = "'uint16'"!]
[!ELSE!]
  [!VAR "g_Ret" = "'uint32'"!]
[!ENDIF!]
[!ENDNOCODE!][!ENDMACRO!]

[!MACRO "ComM_Sentinel", "w"="'uint8'"!][!NOCODE!]
[!IF "$w = 'uint8'"!]
  [!VAR "g_Ret" = "'255u'"!]
[!ELSEIF "$w = 'uint16'"!]
  [!VAR "g_Ret" = "'65535u'"!]
[!ELSE!]
  [!VAR "g_Ret" = "'4294967295u'"!]
[!ENDIF!]
[!ENDNOCODE!][!ENDMACRO!]

[!/* --- Helper: Convert ComM duration (s) & period (s) to ceil(duration_ms / period_ms) ticks (sets g_Ret) --- */!]
[!MACRO "ComM_CalcTimerTicks", "periodStr"="", "durationStr"="0", "_pMs"="", "_dMs"="", "_ticks"=""!][!NOCODE!]
[!IF "not(num:isnumber($periodStr)) or not(num:isnumber($durationStr))"!]
  [!ERROR "Invalid ComM timer or main function period"!]
[!ENDIF!]
[!IF "num:f($periodStr) <= 0 or num:f($durationStr) < 0"!]
  [!ERROR "Invalid ComM timer or main function period"!]
[!ENDIF!]
[!VAR "_pMs" = "num:i(num:floor(num:round(num:f($periodStr) * 1000000000) div 1000000))"!]
[!VAR "_dMs" = "num:i(num:floor(num:round(num:f($durationStr) * 1000000000) div 1000000))"!]
[!IF "num:i($_pMs) <= 0"!]
  [!ERROR "Invalid ComM timer or main function period"!]
[!ENDIF!]
[!VAR "_ticks" = "num:i(num:floor(num:i($_dMs + $_pMs - 1) div num:i($_pMs)))"!]
[!IF "num:i($_ticks) > 65535"!]
  [!ERROR "ComM timer exceeds 65535 ticks"!]
[!ENDIF!]
[!VAR "g_Ret" = "string($_ticks)"!]
[!ENDNOCODE!][!ENDMACRO!]

[!/* --- Helper: Fold a single CSL table field across rows ---
 * Inputs:
 *   table, member, vals ('~'-separated), enabled ('true'/'false'), allowFold ('true'/'false'),
 *   unused ('0u'/'FALSE'), isBool ('true'/'false')
 * Outputs:
 *   g_F_Sw       = STD_ON / STD_OFF
 *   g_F_IsDef    = STD_ON / STD_OFF
 *   g_F_Eq2      = constant string or ''
 *   g_F_InStruct = 'true' / 'false'
 *   g_F_Expr     = inline accessor expression inside ComM_Private_Cfg.h
 */!]
[!MACRO "ComM_FoldField", "table"="", "member"="", "vals"="", "enabled"="", "allowFold"="", "unused"="", "isBool"="", "_first"="", "_same"="", "_v"="", "_en"="", "_af"="", "_un"="", "_ib"=""!][!NOCODE!]
[!VAR "_en" = "concat('', $enabled)"!][!IF "$_en = ''"!][!VAR "_en" = "'true'"!][!ENDIF!]
[!VAR "_af" = "concat('', $allowFold)"!][!IF "$_af = ''"!][!VAR "_af" = "'true'"!][!ENDIF!]
[!VAR "_un" = "concat('', $unused)"!][!IF "$_un = ''"!][!VAR "_un" = "'0u'"!][!ENDIF!]
[!VAR "_ib" = "concat('', $isBool)"!][!IF "$_ib = ''"!][!VAR "_ib" = "'false'"!][!ENDIF!]
[!VAR "g_F_Sw" = "'STD_OFF'"!]
[!VAR "g_F_IsDef" = "'STD_OFF'"!]
[!VAR "g_F_Eq2" = "''"!]
[!VAR "g_F_InStruct" = "'false'"!]
[!IF "$_en = 'true' and concat('', $vals) != ''"!]
  [!VAR "g_F_Sw" = "'STD_ON'"!]
  [!VAR "_same" = "'false'"!]
  [!IF "$_af = 'true'"!]
    [!VAR "_first" = "text:split($vals, '~')[1]"!]
    [!VAR "_same" = "'true'"!]
    [!LOOP "text:split($vals, '~')"!]
      [!IF ". != $_first"!][!VAR "_same" = "'false'"!][!ENDIF!]
    [!ENDLOOP!]
  [!ENDIF!]
  [!IF "$_same = 'true'"!]
    [!VAR "g_F_IsDef" = "'STD_ON'"!]
    [!VAR "g_F_Eq2" = "$_first"!]
    [!IF "$_ib = 'true'"!]
      [!VAR "g_F_Expr" = "concat('(((', $_first, ')) != FALSE)')"!]
    [!ELSE!]
      [!VAR "g_F_Expr" = "$_first"!]
    [!ENDIF!]
  [!ELSE!]
    [!VAR "g_F_InStruct" = "'true'"!]
    [!IF "$_ib = 'true'"!]
      [!VAR "g_F_Expr" = "concat('((ComM_Get', $table, 'OfPCPartitionConfig()[(Index)].', $member, 'Of', $table, ') != FALSE)')"!]
    [!ELSE!]
      [!VAR "g_F_Expr" = "concat('(ComM_Get', $table, 'OfPCPartitionConfig()[(Index)].', $member, 'Of', $table, ')')"!]
    [!ENDIF!]
  [!ENDIF!]
[!ELSE!]
  [!IF "$_ib = 'true'"!]
    [!VAR "g_F_Expr" = "concat('((', $_un, ') != FALSE)')"!]
  [!ELSE!]
    [!VAR "g_F_Expr" = "concat('(', $_un, ')')"!]
  [!ENDIF!]
[!ENDIF!]
[!ENDNOCODE!][!ENDMACRO!]

[!/* --- Helper: Append value for rowIdx to existing column list and row string --- */!]
[!MACRO "ComM_RowAppend", "rowStr"="", "val"="", "inStruct"="'false'"!][!NOCODE!]
[!IF "$inStruct = 'true'"!]
  [!IF "$rowStr = ''"!][!VAR "g_Ret" = "$val"!][!ELSE!][!VAR "g_Ret" = "concat($rowStr, ', ', $val)"!][!ENDIF!]
[!ELSE!]
  [!VAR "g_Ret" = "$rowStr"!]
[!ENDIF!]
[!ENDNOCODE!][!ENDMACRO!]

[!/* --- Helper: Emit symbolic struct body fields for per-channel RAM unions --- */!]
[!MACRO "ComM_EmitChanUnionFields", "fieldType"=""!][!//
[!LOOP "text:split($g_ChanOrder, '~')"!][!//
  [!"$fieldType"!] ComMChannel_[!"text:split(., '|')[1]"!];
[!ENDLOOP!][!//
[!ENDMACRO!]

[!/* --- Helper: Emit ~-separated struct member lines --- */!]
[!MACRO "ComM_EmitStructMembers", "members"=""!][!//
[!LOOP "text:split($members, '~')"!][!//
  [!"."!]
[!ENDLOOP!][!//
[!ENDMACRO!]

[!/* ============================================================================
 *  Main Model Builder: ComM_InitModel
 * ============================================================================ */!]
[!MACRO "ComM_InitModel"!][!NOCODE!]
[!IF "not(var:defined('COMM_MODEL_INITIALIZED'))"!][!//
[!VAR "COMM_MODEL_INITIALIZED" = "'true'"!][!//

[!/* ------------------------------------------------------------------------
 * 1. Generation Timestamp & Platform Configuration (vSet / EcuC / Chip)
 * ------------------------------------------------------------------------ */!]
[!IF "var:defined('generation_time')"!]
  [!VAR "g_GenTime" = "$generation_time"!]
[!ELSEIF "var:defined('datetime')"!]
  [!VAR "g_GenTime" = "$datetime"!]
[!ELSE!]
  [!VAR "g_GenTime" = "'1970-01-01 00:00:00'"!]
[!ENDIF!]

[!VAR "g_DummyKind" = "'SelfAssignment'"!]
[!IF "node:exists(as:modconf('vSet')[1])"!]
  [!SELECT "as:modconf('vSet')[1]"!]
    [!CALL "ComM_CollectChildPaths", "childDef" = "'vSetGeneral'"!]
    [!LOOP "text:split($g_Ret, '~')"!]
      [!SELECT "node:ref(.)"!]
        [!IF "node:exists(vSetDummyStatementKind) and string(node:value(vSetDummyStatementKind)) != ''"!]
          [!VAR "g_DummyKind" = "string(node:value(vSetDummyStatementKind))"!]
        [!ENDIF!]
      [!ENDSELECT!]
    [!ENDLOOP!]
  [!ENDSELECT!]
[!ELSEIF "node:exists(as:modconf('EcuC')[1])"!]
  [!SELECT "as:modconf('EcuC')[1]"!]
    [!CALL "ComM_CollectChildPaths", "childDef" = "'EcucGeneral'"!]
    [!LOOP "text:split($g_Ret, '~')"!]
      [!SELECT "node:ref(.)"!]
        [!IF "node:exists(DummyStatement) and DummyStatement = 'false'"!]
          [!VAR "g_DummyKind" = "'None'"!]
        [!ELSEIF "node:exists(DummyStatementKind) and string(node:value(DummyStatementKind)) != ''"!]
          [!VAR "g_DummyKind" = "string(node:value(DummyStatementKind))"!]
        [!ENDIF!]
      [!ENDSELECT!]
    [!ENDLOOP!]
  [!ENDSELECT!]
[!ENDIF!]

[!VAR "g_AtomicBitAccess" = "'STD_OFF'"!]
[!VAR "g_AtomicVarAccess" = "'32u'"!]
[!VAR "g_BitOrder" = "'LSB_to_MSB'"!]
[!IF "node:exists(as:modconf('EcuC')[1])"!]
  [!SELECT "as:modconf('EcuC')[1]"!]
    [!CALL "ComM_CollectChildPaths", "childDef" = "'EcucGeneral'"!]
    [!LOOP "text:split($g_Ret, '~')"!]
      [!SELECT "node:ref(.)"!]
        [!IF "node:exists(AtomicBitAccessInBitfield) and AtomicBitAccessInBitfield = 'true'"!]
          [!VAR "g_AtomicBitAccess" = "'STD_ON'"!]
        [!ENDIF!]
        [!IF "node:exists(AtomicVariableAccess)"!]
          [!VAR "_ava" = "string(node:value(AtomicVariableAccess))"!]
          [!IF "$_ava = 'Atomic8BitAccess'"!][!VAR "g_AtomicVarAccess" = "'8u'"!]
          [!ELSEIF "$_ava = 'Atomic16BitAccess'"!][!VAR "g_AtomicVarAccess" = "'16u'"!]
          [!ELSEIF "$_ava = 'Atomic32BitAccess'"!][!VAR "g_AtomicVarAccess" = "'32u'"!]
          [!ELSEIF "$_ava = 'Atomic64BitAccess'"!][!VAR "g_AtomicVarAccess" = "'64u'"!]
          [!ENDIF!]
        [!ENDIF!]
        [!IF "node:exists(BitOrder) and string(node:value(BitOrder)) != ''"!]
          [!VAR "g_BitOrder" = "string(node:value(BitOrder))"!]
        [!ENDIF!]
      [!ENDSELECT!]
    [!ENDLOOP!]
  [!ENDSELECT!]
[!ENDIF!]
[!IF "node:exists(as:modconf('vSet')[1])"!]
  [!SELECT "as:modconf('vSet')[1]"!]
    [!CALL "ComM_CollectChildPaths", "childDef" = "'vSetPlatform'"!]
    [!LOOP "text:split($g_Ret, '~')"!]
      [!SELECT "node:ref(.)"!]
        [!IF "node:exists(vSetBitOrder) and string(node:value(vSetBitOrder)) != ''"!]
          [!VAR "g_BitOrder" = "string(node:value(vSetBitOrder))"!]
        [!ENDIF!]
      [!ENDSELECT!]
    [!ENDLOOP!]
  [!ENDSELECT!]
[!ENDIF!]

[!VAR "g_ProcessorDefine" = "'COMM_PROCESSOR_TONGXIN_THA6206'"!]
[!IF "ecu:has('ComM.Processor')"!][!VAR "g_ProcessorDefine" = "ecu:get('ComM.Processor')"!][!ENDIF!]
[!VAR "g_CompilerDefine" = "'COMM_COMP_LLVMHIGHTEC'"!]
[!IF "ecu:has('ComM.Compiler')"!][!VAR "g_CompilerDefine" = "ecu:get('ComM.Compiler')"!][!ENDIF!]

[!/* ------------------------------------------------------------------------
 * 2. Read & Validate ComM Module Configuration
 * ------------------------------------------------------------------------ */!]
[!IF "not(node:exists(as:modconf('ComM')[1]))"!]
  [!ERROR "ComM module configuration is missing!"!]
[!ENDIF!]

[!IF "node:exists(as:modconf('J1939Nm')[1])"!]
  [!ERROR "ComM template does not support J1939Nm"!]
[!ENDIF!]

[!SELECT "as:modconf('ComM')[1]"!]

[!CALL "ComM_CollectChildPaths", "childDef" = "'ComMGeneral'"!]
[!IF "$g_Ret = ''"!]
  [!ERROR "ComM requires ComMGeneral and ComMConfigSet"!]
[!ENDIF!]
[!VAR "_genPath" = "text:split($g_Ret, '~')[1]"!]

[!CALL "ComM_CollectChildPaths", "childDef" = "'ComMConfigSet'"!]
[!IF "$g_Ret = ''"!]
  [!ERROR "ComM requires ComMGeneral and ComMConfigSet"!]
[!ENDIF!]
[!VAR "_cfgPath" = "text:split($g_Ret, '~')[1]"!]

[!VAR "g_DevErrorDetect" = "'STD_ON'"!]
[!VAR "g_DevErrorReport" = "'STD_ON'"!]
[!VAR "g_VersionInfoApi" = "'STD_OFF'"!]
[!VAR "_modeLimit" = "'false'"!]
[!VAR "_wakeupInhib" = "'false'"!]
[!VAR "_syncWakeUp" = "'false'"!]
[!VAR "_ecuGroupClass" = "num:i(0)"!]
[!VAR "_hasGroupClass" = "'false'"!]
[!VAR "_genDefaultMinDur" = "'0'"!]
[!VAR "_partitionsSet" = "''"!]
[!VAR "_partitionCount" = "num:i(0)"!]

[!SELECT "node:ref($_genPath)"!]
  [!IF "node:exists(ComMPncSupport) and ComMPncSupport = 'true'"!][!ERROR "ComM template does not support ComMPncSupport"!][!ENDIF!]
  [!IF "node:exists(ComMExtendedRamCheck) and ComMExtendedRamCheck = 'true'"!][!ERROR "ComM template does not support ComMExtendedRamCheck"!][!ENDIF!]
  [!IF "node:exists(ComMResetAfterForcingNoComm) and ComMResetAfterForcingNoComm = 'true'"!][!ERROR "ComM template does not support ComMResetAfterForcingNoComm"!][!ENDIF!]
  [!IF "node:exists(ComMGlobalNvMBlockDescriptor) and string(node:value(ComMGlobalNvMBlockDescriptor)) != ''"!][!ERROR "ComM template does not support ComMGlobalNvMBlockDescriptor"!][!ENDIF!]

  [!CALL "ComM_CollectChildPaths", "childDef" = "'ComMGeneration'"!]
  [!LOOP "text:split($g_Ret, '~')"!]
    [!SELECT "node:ref(.)"!]
      [!IF "node:exists(ComMOutOfBoundsReadSanitizer) and ComMOutOfBoundsReadSanitizer = 'true'"!][!ERROR "ComM template does not support ComMOutOfBoundsReadSanitizer"!][!ENDIF!]
      [!IF "node:exists(ComMOutOfBoundsWriteSanitizer) and ComMOutOfBoundsWriteSanitizer = 'true'"!][!ERROR "ComM template does not support ComMOutOfBoundsWriteSanitizer"!][!ENDIF!]
    [!ENDSELECT!]
  [!ENDLOOP!]

  [!IF "node:exists(ComMDevErrorDetect) and ComMDevErrorDetect != 'true'"!]
    [!VAR "g_DevErrorDetect" = "'STD_OFF'"!]
    [!VAR "g_DevErrorReport" = "'STD_OFF'"!]
  [!ENDIF!]
  [!IF "node:exists(ComMVersionInfoApi) and ComMVersionInfoApi = 'true'"!][!VAR "g_VersionInfoApi" = "'STD_ON'"!][!ENDIF!]
  [!IF "node:exists(ComMModeLimitationEnabled) and ComMModeLimitationEnabled = 'true'"!][!VAR "_modeLimit" = "'true'"!][!ENDIF!]
  [!IF "node:exists(ComMWakeupInhibitionEnabled) and ComMWakeupInhibitionEnabled = 'true'"!][!VAR "_wakeupInhib" = "'true'"!][!ENDIF!]
  [!IF "node:exists(ComMSynchronousWakeUp) and ComMSynchronousWakeUp = 'true'"!][!VAR "_syncWakeUp" = "'true'"!][!ENDIF!]
  [!IF "node:exists(ComMEcuGroupClassification)"!]
    [!VAR "_hasGroupClass" = "'true'"!]
    [!VAR "_ecuGroupClass" = "num:i(ComMEcuGroupClassification)"!]
    [!IF "num:i($_ecuGroupClass) < 0 or num:i($_ecuGroupClass) > 3"!][!ERROR "ComMEcuGroupClassification exceeds 3"!][!ENDIF!]
  [!ENDIF!]
  [!IF "node:exists(ComMTMinFullComModeDuration) and string(node:value(ComMTMinFullComModeDuration)) != ''"!]
    [!VAR "_genDefaultMinDur" = "string(node:value(ComMTMinFullComModeDuration))"!]
  [!ENDIF!]
[!ENDSELECT!]

[!VAR "_groupClass" = "num:i(0)"!]
[!IF "$_modeLimit = 'true' or $_wakeupInhib = 'true'"!]
  [!VAR "_groupClass" = "num:i($_ecuGroupClass)"!]
[!ENDIF!]
[!IF "num:i($_groupClass) > 0"!]
  [!VAR "_hexGc" = "text:toupper(substring-after(num:inttohex(num:i($_groupClass), num:i(2)), '0x'))"!]
  [!VAR "g_GroupClassInit" = "concat('0x', $_hexGc)"!]
[!ELSE!]
  [!VAR "g_GroupClassInit" = "'0x0'"!]
[!ENDIF!]

[!/* ------------------------------------------------------------------------
 * 3. Collect Channels and Users from ComMConfigSet
 * ------------------------------------------------------------------------ */!]
[!VAR "_chanSortKeys" = "''"!]
[!VAR "_chanEcucPaths" = "''"!]
[!VAR "_chanIdSeen" = "''"!]
[!VAR "_chanPathToIdMap" = "''"!]
[!VAR "g_ChanCount" = "num:i(0)"!]

[!VAR "_userSortKeys" = "''"!]
[!VAR "_userIdSeen" = "''"!]
[!VAR "_userPathToIdMap" = "''"!]
[!VAR "g_UserCount" = "num:i(0)"!]
[!VAR "_maxUserId" = "num:i(-1)"!]

[!SELECT "node:ref($_cfgPath)"!]
  [!IF "node:exists(ComMPncEnabled) and ComMPncEnabled = 'true'"!]
    [!ERROR "ComM template does not support ComMPncEnabled"!]
  [!ENDIF!]

  [!/* Collect Users */!]
  [!CALL "ComM_CollectChildPaths", "childDef" = "'ComMUser'"!]
  [!LOOP "text:split($g_Ret, '~')"!]
    [!VAR "_uPath" = "."!]
    [!SELECT "node:ref($_uPath)"!]
      [!IF "node:exists(ComMUserModeNotification) and ComMUserModeNotification = 'true'"!]
        [!ERROR "ComM template does not support ComMUserModeNotification"!]
      [!ENDIF!]
      [!IF "node:exists(ComMUserEcucPartitionRef) and string(node:value(ComMUserEcucPartitionRef)) != ''"!]
        [!VAR "_pr" = "string(node:value(ComMUserEcucPartitionRef))"!]
        [!CALL "ComM_SetHas", "setStr" = "$_partitionsSet", "item" = "$_pr"!]
        [!IF "$g_Ret = 'false'"!]
          [!VAR "_partitionsSet" = "concat($_partitionsSet, $_pr, '~')"!]
          [!VAR "_partitionCount" = "num:i($_partitionCount + 1)"!]
        [!ENDIF!]
      [!ENDIF!]
      [!IF "not(node:exists(ComMUserIdentifier))"!][!ERROR "ComMUserIdentifier is required on ComMUser"!][!ENDIF!]
      [!VAR "_uid" = "num:i(ComMUserIdentifier)"!]
      [!IF "num:i($_uid) < 0 or num:i($_uid) > 65534"!][!ERROR "ComMUserIdentifier exceeds 65534"!][!ENDIF!]
      [!CALL "ComM_SetHas", "setStr" = "$_userIdSeen", "item" = "string($_uid)"!]
      [!IF "$g_Ret = 'true'"!][!ERROR "duplicate ComMUserIdentifier"!][!ENDIF!]
      [!VAR "_userIdSeen" = "concat($_userIdSeen, string($_uid), '~')"!]
      [!VAR "_uName" = "node:name(.)"!]
      [!CALL "ComM_ZeroPad", "val" = "$_uid", "width" = "6"!]
      [!VAR "_userSortKeys" = "concat($_userSortKeys, $g_Ret, '|', string($_uid), '|', $_uName, '~')"!]
      [!VAR "_userPathToIdMap" = "concat($_userPathToIdMap, $_uPath, '::=', string($_uid), '~')"!]
      [!VAR "g_UserCount" = "num:i($g_UserCount + 1)"!]
      [!IF "num:i($_uid) > num:i($_maxUserId)"!][!VAR "_maxUserId" = "num:i($_uid)"!][!ENDIF!]
    [!ENDSELECT!]
  [!ENDLOOP!]

  [!/* Collect Channels */!]
  [!CALL "ComM_CollectChildPaths", "childDef" = "'ComMChannel'"!]
  [!LOOP "text:split($g_Ret, '~')"!]
    [!VAR "_cPath" = "."!]
    [!VAR "_chanEcucPaths" = "concat($_chanEcucPaths, $_cPath, '~')"!]
    [!SELECT "node:ref($_cPath)"!]
      [!IF "node:exists(ComMFullCommRequestNotificationEnabled) and ComMFullCommRequestNotificationEnabled = 'true'"!]
        [!ERROR "ComM template does not support ComMFullCommRequestNotificationEnabled"!]
      [!ENDIF!]
      [!IF "node:exists(ComMManageReference) and string(node:value(ComMManageReference)) != ''"!]
        [!ERROR "ComM template does not support ComMManageReference"!]
      [!ENDIF!]
      [!IF "node:exists(ComMChannelPartitionRef) and string(node:value(ComMChannelPartitionRef)) != ''"!]
        [!VAR "_pr" = "string(node:value(ComMChannelPartitionRef))"!]
        [!CALL "ComM_SetHas", "setStr" = "$_partitionsSet", "item" = "$_pr"!]
        [!IF "$g_Ret = 'false'"!]
          [!VAR "_partitionsSet" = "concat($_partitionsSet, $_pr, '~')"!]
          [!VAR "_partitionCount" = "num:i($_partitionCount + 1)"!]
        [!ENDIF!]
      [!ENDIF!]
      [!IF "not(node:exists(ComMChannelId))"!][!ERROR "ComMChannelId is required on ComMChannel"!][!ENDIF!]
      [!VAR "_cid" = "num:i(ComMChannelId)"!]
      [!IF "num:i($_cid) < 0 or num:i($_cid) > 255"!][!ERROR "ComMChannelId exceeds 255"!][!ENDIF!]
      [!CALL "ComM_SetHas", "setStr" = "$_chanIdSeen", "item" = "string($_cid)"!]
      [!IF "$g_Ret = 'true'"!][!ERROR "duplicate ComMChannelId"!][!ENDIF!]
      [!VAR "_chanIdSeen" = "concat($_chanIdSeen, string($_cid), '~')"!]
      [!VAR "_cName" = "node:name(.)"!]
      [!CALL "ComM_ZeroPad", "val" = "$_cid", "width" = "6"!]
      [!VAR "_chanSortKeys" = "concat($_chanSortKeys, $g_Ret, '|', string($_cid), '|', $_cName, '|', $_cPath, '~')"!]
      [!VAR "_chanPathToIdMap" = "concat($_chanPathToIdMap, $_cPath, '::=', string($_cid), '~')"!]
      [!VAR "g_ChanCount" = "num:i($g_ChanCount + 1)"!]
    [!ENDSELECT!]
  [!ENDLOOP!]
[!ENDSELECT!]

[!IF "num:i($_partitionCount) > 1"!]
  [!ERROR "ComM templates use one partition"!]
[!ENDIF!]
[!IF "num:i($g_ChanCount) = 0"!]
  [!ERROR "ComMChannelId must start at zero and be consecutive"!]
[!ENDIF!]

[!/* Sort Channels & validate consecutive 0..N-1 handles */!]
[!VAR "g_ChanOrder" = "''"!]
[!VAR "_expCid" = "num:i(0)"!]
[!LOOP "text:order(text:split($_chanSortKeys, '~'))"!]
  [!VAR "_cid" = "num:i(text:split(., '|')[2])"!]
  [!VAR "_cName" = "text:split(., '|')[3]"!]
  [!VAR "_cPath" = "text:split(., '|')[4]"!]
  [!IF "num:i($_cid) != num:i($_expCid)"!]
    [!ERROR "ComMChannelId must start at zero and be consecutive"!]
  [!ENDIF!]
  [!VAR "g_ChanOrder" = "concat($g_ChanOrder, string($_cid), '|', $_cName, '|', $_cPath, '~')"!]
  [!VAR "_expCid" = "num:i($_expCid + 1)"!]
[!ENDLOOP!]

[!/* Sort Users by ComMUserIdentifier */!]
[!VAR "g_UserOrder" = "''"!]
[!LOOP "text:order(text:split($_userSortKeys, '~'))"!]
  [!VAR "_uid" = "text:split(., '|')[2]"!]
  [!VAR "_uName" = "text:split(., '|')[3]"!]
  [!VAR "g_UserOrder" = "concat($g_UserOrder, $_uid, '|', $_uName, '~')"!]
[!ENDLOOP!]

[!VAR "g_UserSize" = "num:i($_maxUserId + 1)"!]

[!/* ------------------------------------------------------------------------
 * 4. Build Channel Properties & Track Bus/NM Feature Flags
 * ------------------------------------------------------------------------ */!]
[!VAR "_hasBusCAN" = "'false'"!]
[!VAR "_hasBusLIN" = "'false'"!]
[!VAR "_hasBusETH" = "'false'"!]
[!VAR "_hasNmFULL" = "'false'"!]
[!VAR "_hasNmPASSIVE" = "'false'"!]
[!VAR "_hasNmLIGHT" = "'false'"!]
[!VAR "_hasNmNONE" = "'false'"!]
[!VAR "_hasNmLINSLAVE" = "'false'"!]
[!VAR "_onlyPassive" = "'true'"!]
[!VAR "_onlyNone" = "'true'"!]

[!VAR "_colChBus" = "''"!]
[!VAR "_colChInhib" = "''"!]
[!VAR "_colChMinTime" = "''"!]
[!VAR "_colChNmLight" = "''"!]
[!VAR "_colChNmSilent" = "''"!]
[!VAR "_colChNmSupp" = "''"!]
[!VAR "_colChPassLin" = "''"!]
[!VAR "_colChSilSupp" = "''"!]
[!VAR "_colChNmType" = "''"!]
[!VAR "_colChWakeup" = "''"!]
[!VAR "_colChGetApi" = "''"!]
[!VAR "_colChReqApi" = "''"!]

[!VAR "_anyMinTime" = "'false'"!]
[!VAR "_anyLightTime" = "'false'"!]
[!VAR "_anySilentTime" = "'false'"!]
[!VAR "_anyNmSupp" = "'false'"!]
[!VAR "_anyPassLin" = "'false'"!]
[!VAR "_anySilSupp" = "'false'"!]

[!LOOP "text:split($g_ChanOrder, '~')"!]
  [!VAR "_cid" = "text:split(., '|')[1]"!]
  [!VAR "_cPath" = "text:split(., '|')[3]"!]
  [!SELECT "node:ref($_cPath)"!]
    [!VAR "_busRaw" = "'COMM_BUS_TYPE_CAN'"!]
    [!IF "node:exists(ComMBusType) and string(node:value(ComMBusType)) != ''"!]
      [!VAR "_busRaw" = "string(node:value(ComMBusType))"!]
    [!ENDIF!]
    [!IF "contains($_busRaw, 'COMM_BUS_TYPE_')"!]
      [!VAR "_bus" = "substring-after($_busRaw, 'COMM_BUS_TYPE_')"!]
    [!ELSE!]
      [!VAR "_bus" = "$_busRaw"!]
    [!ENDIF!]
    [!IF "$_bus != 'CAN' and $_bus != 'LIN' and $_bus != 'ETH'"!]
      [!ERROR "unsupported ComM bus type"!]
    [!ENDIF!]
    [!IF "$_bus = 'CAN'"!][!VAR "_hasBusCAN" = "'true'"!][!VAR "_busMod" = "'CanSM'"!]
    [!ELSEIF "$_bus = 'LIN'"!][!VAR "_hasBusLIN" = "'true'"!][!VAR "_busMod" = "'LinSM'"!]
    [!ELSE!][!VAR "_hasBusETH" = "'true'"!][!VAR "_busMod" = "'EthSM'"!]
    [!ENDIF!]

    [!VAR "_nmVar" = "'NONE'"!]
    [!VAR "_chMinDur" = "''"!]
    [!VAR "_chLightDur" = "'0'"!]
    [!VAR "_chSilentDur" = "'0'"!]
    [!CALL "ComM_CollectChildPaths", "childDef" = "'ComMNetworkManagement'"!]
    [!IF "$g_Ret != ''"!]
      [!SELECT "node:ref(text:split($g_Ret, '~')[1])"!]
        [!IF "node:exists(ComMNmVariant) and string(node:value(ComMNmVariant)) != ''"!]
          [!VAR "_nmVar" = "string(node:value(ComMNmVariant))"!]
        [!ENDIF!]
        [!IF "node:exists(ComMTMinFullComModeDurationOfChannel) and string(node:value(ComMTMinFullComModeDurationOfChannel)) != ''"!]
          [!VAR "_chMinDur" = "string(node:value(ComMTMinFullComModeDurationOfChannel))"!]
        [!ENDIF!]
        [!IF "node:exists(ComMNmLightTimeout) and string(node:value(ComMNmLightTimeout)) != ''"!]
          [!VAR "_chLightDur" = "string(node:value(ComMNmLightTimeout))"!]
        [!ENDIF!]
        [!IF "node:exists(ComMNmLightSilentTimeout) and string(node:value(ComMNmLightSilentTimeout)) != ''"!]
          [!VAR "_chSilentDur" = "string(node:value(ComMNmLightSilentTimeout))"!]
        [!ENDIF!]
      [!ENDSELECT!]
    [!ENDIF!]

    [!IF "$_nmVar != 'FULL' and $_nmVar != 'PASSIVE' and $_nmVar != 'LIGHT' and $_nmVar != 'NONE' and $_nmVar != 'LINSLAVE'"!]
      [!ERROR "unsupported ComM Nm variant"!]
    [!ENDIF!]
    [!IF "$_nmVar = 'FULL'"!][!VAR "_hasNmFULL" = "'true'"!]
    [!ELSEIF "$_nmVar = 'PASSIVE'"!][!VAR "_hasNmPASSIVE" = "'true'"!]
    [!ELSEIF "$_nmVar = 'LIGHT'"!][!VAR "_hasNmLIGHT" = "'true'"!]
    [!ELSEIF "$_nmVar = 'NONE'"!][!VAR "_hasNmNONE" = "'true'"!]
    [!ELSE!][!VAR "_hasNmLINSLAVE" = "'true'"!]
    [!ENDIF!]
    [!IF "$_nmVar != 'PASSIVE'"!][!VAR "_onlyPassive" = "'false'"!][!ENDIF!]
    [!IF "$_nmVar != 'NONE'"!][!VAR "_onlyNone" = "'false'"!][!ENDIF!]

    [!VAR "_periodStr" = "''"!]
    [!IF "node:exists(ComMMainFunctionPeriod) and string(node:value(ComMMainFunctionPeriod)) != ''"!]
      [!VAR "_periodStr" = "string(node:value(ComMMainFunctionPeriod))"!]
    [!ENDIF!]

    [!IF "$_nmVar = 'LIGHT' and $_chMinDur = ''"!][!VAR "_chMinDur" = "$_genDefaultMinDur"!][!ENDIF!]
    [!VAR "_tMin" = "num:i(0)"!]
    [!IF "($_nmVar = 'FULL' or $_nmVar = 'LIGHT') and $_chMinDur != ''"!]
      [!CALL "ComM_CalcTimerTicks", "periodStr" = "$_periodStr", "durationStr" = "$_chMinDur"!]
      [!VAR "_tMin" = "num:i($g_Ret)"!]
    [!ENDIF!]
    [!VAR "_tLight" = "num:i(0)"!]
    [!VAR "_tSilent" = "num:i(0)"!]
    [!IF "$_nmVar = 'LIGHT'"!]
      [!CALL "ComM_CalcTimerTicks", "periodStr" = "$_periodStr", "durationStr" = "$_chLightDur"!]
      [!VAR "_tLight" = "num:i($g_Ret)"!]
      [!CALL "ComM_CalcTimerTicks", "periodStr" = "$_periodStr", "durationStr" = "$_chSilentDur"!]
      [!VAR "_tSilent" = "num:i($g_Ret)"!]
    [!ENDIF!]

    [!VAR "_inhVal" = "num:i(0)"!]
    [!IF "node:exists(ComMNoWakeup) and ComMNoWakeup = 'true'"!][!VAR "_inhVal" = "num:i($_inhVal + 1)"!][!ENDIF!]
    [!IF "node:exists(ComMNoCom) and ComMNoCom = 'true'"!][!VAR "_inhVal" = "num:i($_inhVal + 2)"!][!ENDIF!]
    [!CALL "ComM_FormatHex2", "val" = "$_inhVal"!]
    [!VAR "_inhHex" = "$g_Ret"!]

    [!VAR "_isNm" = "'false'"!][!IF "$_nmVar = 'FULL' or $_nmVar = 'PASSIVE'"!][!VAR "_isNm" = "'true'"!][!ENDIF!]
    [!VAR "_isPassLin" = "'false'"!][!IF "$_nmVar = 'PASSIVE' or $_nmVar = 'LINSLAVE'"!][!VAR "_isPassLin" = "'true'"!][!ENDIF!]
    [!VAR "_isSil" = "'false'"!]
    [!IF "($_bus = 'CAN' or $_bus = 'ETH') and ($_isNm = 'true' or num:i($_tSilent) != 0)"!][!VAR "_isSil" = "'true'"!][!ENDIF!]

    [!IF "num:i($_tMin) != 0"!][!VAR "_anyMinTime" = "'true'"!][!ENDIF!]
    [!IF "num:i($_tLight) != 0"!][!VAR "_anyLightTime" = "'true'"!][!ENDIF!]
    [!IF "num:i($_tSilent) != 0"!][!VAR "_anySilentTime" = "'true'"!][!ENDIF!]
    [!IF "$_isNm = 'true'"!][!VAR "_anyNmSupp" = "'true'"!][!ENDIF!]
    [!IF "$_isPassLin = 'true'"!][!VAR "_anyPassLin" = "'true'"!][!ENDIF!]
    [!IF "$_isSil = 'true'"!][!VAR "_anySilSupp" = "'true'"!][!ENDIF!]

    [!VAR "_bNm" = "'FALSE'"!][!IF "$_isNm = 'true'"!][!VAR "_bNm" = "'TRUE'"!][!ENDIF!]
    [!VAR "_bPL" = "'FALSE'"!][!IF "$_isPassLin = 'true'"!][!VAR "_bPL" = "'TRUE'"!][!ENDIF!]
    [!VAR "_bSil" = "'FALSE'"!][!IF "$_isSil = 'true'"!][!VAR "_bSil" = "'TRUE'"!][!ENDIF!]
    [!VAR "_wakeSt" = "'COMM_FULL_COM_READY_SLEEP'"!]
    [!IF "$_nmVar = 'NONE' or $_nmVar = 'LINSLAVE' or num:i($_tMin) != 0"!]
      [!VAR "_wakeSt" = "'COMM_FULL_COM_NETWORK_REQUESTED'"!]
    [!ENDIF!]

    [!VAR "_colChBus"      = "concat($_colChBus,      'COMM_BUS_TYPE_', $_bus, '~')"!]
    [!VAR "_colChInhib"    = "concat($_colChInhib,    $_inhHex, '~')"!]
    [!VAR "_colChMinTime"  = "concat($_colChMinTime,  string($_tMin), 'u~')"!]
    [!VAR "_colChNmLight"  = "concat($_colChNmLight,  string($_tLight), 'u~')"!]
    [!VAR "_colChNmSilent" = "concat($_colChNmSilent, string($_tSilent), 'u~')"!]
    [!VAR "_colChNmSupp"   = "concat($_colChNmSupp,   $_bNm, '~')"!]
    [!VAR "_colChPassLin"  = "concat($_colChPassLin,  $_bPL, '~')"!]
    [!VAR "_colChSilSupp"  = "concat($_colChSilSupp,  $_bSil, '~')"!]
    [!VAR "_colChNmType"   = "concat($_colChNmType,   'COMM_', $_nmVar, '_NMTYPEOFCHANNEL~')"!]
    [!VAR "_colChWakeup"   = "concat($_colChWakeup,   $_wakeSt, '~')"!]
    [!VAR "_colChGetApi"   = "concat($_colChGetApi,   $_busMod, '_GetCurrentComMode~')"!]
    [!VAR "_colChReqApi"   = "concat($_colChReqApi,   $_busMod, '_RequestComMode~')"!]
  [!ENDSELECT!]
[!ENDLOOP!]

[!VAR "g_BusSmHeaders" = "''"!]
[!IF "$_hasBusCAN = 'true'"!][!VAR "g_BusSmHeaders" = "concat($g_BusSmHeaders, 'CanSM_ComM.h~CanSM.h~')"!][!ENDIF!]
[!IF "$_hasBusLIN = 'true'"!][!VAR "g_BusSmHeaders" = "concat($g_BusSmHeaders, 'LinSM.h~')"!][!ENDIF!]
[!IF "$_hasBusETH = 'true'"!][!VAR "g_BusSmHeaders" = "concat($g_BusSmHeaders, 'EthSM.h~')"!][!ENDIF!]

[!VAR "g_SwBusTypeLinPresent"   = "'STD_OFF'"!][!IF "$_hasBusLIN = 'true'"!][!VAR "g_SwBusTypeLinPresent" = "'STD_ON'"!][!ENDIF!]
[!VAR "g_SwNmVariantFullPresent" = "'STD_OFF'"!][!IF "$_hasNmFULL = 'true'"!][!VAR "g_SwNmVariantFullPresent" = "'STD_ON'"!][!ENDIF!]
[!VAR "g_SwExistsFullNm"         = "'STD_OFF'"!][!IF "$_hasNmFULL = 'true'"!][!VAR "g_SwExistsFullNm" = "'STD_ON'"!][!ENDIF!]
[!VAR "g_SwExistsPassiveNm"      = "'STD_OFF'"!][!IF "$_hasNmPASSIVE = 'true'"!][!VAR "g_SwExistsPassiveNm" = "'STD_ON'"!][!ENDIF!]
[!VAR "g_SwExistsLightNm"        = "'STD_OFF'"!][!IF "$_hasNmLIGHT = 'true'"!][!VAR "g_SwExistsLightNm" = "'STD_ON'"!][!ENDIF!]
[!VAR "g_SwExistsNoneNm"         = "'STD_OFF'"!][!IF "$_hasNmNONE = 'true'"!][!VAR "g_SwExistsNoneNm" = "'STD_ON'"!][!ENDIF!]
[!VAR "g_SwExistsLinslaveNm"     = "'STD_OFF'"!][!IF "$_hasNmLINSLAVE = 'true'"!][!VAR "g_SwExistsLinslaveNm" = "'STD_ON'"!][!ENDIF!]
[!VAR "g_SwOnlyNoneNm"           = "'STD_OFF'"!][!IF "$_onlyNone = 'true'"!][!VAR "g_SwOnlyNoneNm" = "'STD_ON'"!][!ENDIF!]

[!VAR "_minTimer" = "'false'"!][!IF "$_anyMinTime = 'true'"!][!VAR "_minTimer" = "'true'"!][!ENDIF!]
[!VAR "_lightTimer" = "'false'"!][!IF "$_anyLightTime = 'true' or $_anySilentTime = 'true'"!][!VAR "_lightTimer" = "'true'"!][!ENDIF!]

[!/* Fold Channel fields and assemble ComM_Channel struct & rows */!]
[!CALL "ComM_FoldField", "table"="'Channel'", "member"="'BusType'", "vals"="$_colChBus", "enabled"="'true'", "allowFold"="'true'"!]
[!VAR "g_Sw_Ch_BusType" = "$g_F_Sw"!][!VAR "g_IsDef_Ch_BusType" = "$g_F_IsDef"!][!VAR "g_Eq2_Ch_BusType" = "$g_F_Eq2"!][!VAR "g_In_Ch_BusType" = "$g_F_InStruct"!][!VAR "g_Expr_Ch_BusType" = "$g_F_Expr"!]

[!CALL "ComM_FoldField", "table"="'Channel'", "member"="'InhibitionInitValue'", "vals"="$_colChInhib", "enabled"="'true'", "allowFold"="'true'"!]
[!VAR "g_Sw_Ch_Inhib" = "$g_F_Sw"!][!VAR "g_IsDef_Ch_Inhib" = "$g_F_IsDef"!][!VAR "g_Eq2_Ch_Inhib" = "$g_F_Eq2"!][!VAR "g_In_Ch_Inhib" = "$g_F_InStruct"!][!VAR "g_Expr_Ch_Inhib" = "$g_F_Expr"!]

[!CALL "ComM_FoldField", "table"="'Channel'", "member"="'MinFullComTime'", "vals"="$_colChMinTime", "enabled"="$_anyMinTime", "allowFold"="'true'"!]
[!VAR "g_Sw_Ch_MinTime" = "$g_F_Sw"!][!VAR "g_IsDef_Ch_MinTime" = "$g_F_IsDef"!][!VAR "g_Eq2_Ch_MinTime" = "$g_F_Eq2"!][!VAR "g_In_Ch_MinTime" = "$g_F_InStruct"!][!VAR "g_Expr_Ch_MinTime" = "$g_F_Expr"!]

[!CALL "ComM_FoldField", "table"="'Channel'", "member"="'NmLightDuration'", "vals"="$_colChNmLight", "enabled"="$_anyLightTime", "allowFold"="'true'"!]
[!VAR "g_Sw_Ch_NmLight" = "$g_F_Sw"!][!VAR "g_IsDef_Ch_NmLight" = "$g_F_IsDef"!][!VAR "g_Eq2_Ch_NmLight" = "$g_F_Eq2"!][!VAR "g_In_Ch_NmLight" = "$g_F_InStruct"!][!VAR "g_Expr_Ch_NmLight" = "$g_F_Expr"!]

[!CALL "ComM_FoldField", "table"="'Channel'", "member"="'NmLightSilentDuration'", "vals"="$_colChNmSilent", "enabled"="$_anySilentTime", "allowFold"="'true'"!]
[!VAR "g_Sw_Ch_NmSilent" = "$g_F_Sw"!][!VAR "g_IsDef_Ch_NmSilent" = "$g_F_IsDef"!][!VAR "g_Eq2_Ch_NmSilent" = "$g_F_Eq2"!][!VAR "g_In_Ch_NmSilent" = "$g_F_InStruct"!][!VAR "g_Expr_Ch_NmSilent" = "$g_F_Expr"!]

[!CALL "ComM_FoldField", "table"="'Channel'", "member"="'NmSupport'", "vals"="$_colChNmSupp", "enabled"="$_anyNmSupp", "allowFold"="'true'", "unused"="'FALSE'", "isBool"="'true'"!]
[!VAR "g_Sw_Ch_NmSupp" = "$g_F_Sw"!][!VAR "g_IsDef_Ch_NmSupp" = "$g_F_IsDef"!][!VAR "g_Eq2_Ch_NmSupp" = "$g_F_Eq2"!][!VAR "g_In_Ch_NmSupp" = "$g_F_InStruct"!][!VAR "g_Expr_Ch_NmSupp" = "$g_F_Expr"!]

[!CALL "ComM_FoldField", "table"="'Channel'", "member"="'PassiveOrLinSlave'", "vals"="$_colChPassLin", "enabled"="$_anyPassLin", "allowFold"="'true'", "unused"="'FALSE'", "isBool"="'true'"!]
[!VAR "g_Sw_Ch_PassLin" = "$g_F_Sw"!][!VAR "g_IsDef_Ch_PassLin" = "$g_F_IsDef"!][!VAR "g_Eq2_Ch_PassLin" = "$g_F_Eq2"!][!VAR "g_In_Ch_PassLin" = "$g_F_InStruct"!][!VAR "g_Expr_Ch_PassLin" = "$g_F_Expr"!]

[!CALL "ComM_FoldField", "table"="'Channel'", "member"="'SilentSupport'", "vals"="$_colChSilSupp", "enabled"="$_anySilSupp", "allowFold"="'true'", "unused"="'FALSE'", "isBool"="'true'"!]
[!VAR "g_Sw_Ch_SilSupp" = "$g_F_Sw"!][!VAR "g_IsDef_Ch_SilSupp" = "$g_F_IsDef"!][!VAR "g_Eq2_Ch_SilSupp" = "$g_F_Eq2"!][!VAR "g_In_Ch_SilSupp" = "$g_F_InStruct"!][!VAR "g_Expr_Ch_SilSupp" = "$g_F_Expr"!]

[!CALL "ComM_FoldField", "table"="'Channel'", "member"="'NmType'", "vals"="$_colChNmType", "enabled"="'true'", "allowFold"="'true'"!]
[!VAR "g_Sw_Ch_NmType" = "$g_F_Sw"!][!VAR "g_IsDef_Ch_NmType" = "$g_F_IsDef"!][!VAR "g_Eq2_Ch_NmType" = "$g_F_Eq2"!][!VAR "g_In_Ch_NmType" = "$g_F_InStruct"!][!VAR "g_Expr_Ch_NmType" = "$g_F_Expr"!]

[!CALL "ComM_FoldField", "table"="'Channel'", "member"="'WakeupState'", "vals"="$_colChWakeup", "enabled"="'true'", "allowFold"="'true'"!]
[!VAR "g_Sw_Ch_Wakeup" = "$g_F_Sw"!][!VAR "g_IsDef_Ch_Wakeup" = "$g_F_IsDef"!][!VAR "g_Eq2_Ch_Wakeup" = "$g_F_Eq2"!][!VAR "g_In_Ch_Wakeup" = "$g_F_InStruct"!][!VAR "g_Expr_Ch_Wakeup" = "$g_F_Expr"!]

[!CALL "ComM_FoldField", "table"="'Channel'", "member"="'GetCurrentBusSMModeApi'", "vals"="$_colChGetApi", "enabled"="'true'", "allowFold"="'false'"!]
[!VAR "g_Sw_Ch_GetApi" = "$g_F_Sw"!][!VAR "g_IsDef_Ch_GetApi" = "$g_F_IsDef"!][!VAR "g_Eq2_Ch_GetApi" = "$g_F_Eq2"!][!VAR "g_In_Ch_GetApi" = "$g_F_InStruct"!][!VAR "g_Expr_Ch_GetApi" = "$g_F_Expr"!]

[!CALL "ComM_FoldField", "table"="'Channel'", "member"="'RequestBusSMModeApi'", "vals"="$_colChReqApi", "enabled"="'true'", "allowFold"="'false'"!]
[!VAR "g_Sw_Ch_ReqApi" = "$g_F_Sw"!][!VAR "g_IsDef_Ch_ReqApi" = "$g_F_IsDef"!][!VAR "g_Eq2_Ch_ReqApi" = "$g_F_Eq2"!][!VAR "g_In_Ch_ReqApi" = "$g_F_InStruct"!][!VAR "g_Expr_Ch_ReqApi" = "$g_F_Expr"!]

[!VAR "g_StructMembers_Channel" = "''"!]
[!IF "$g_In_Ch_BusType  = 'true'"!][!VAR "g_StructMembers_Channel" = "concat($g_StructMembers_Channel, 'ComM_BusType BusTypeOfChannel;~')"!][!ENDIF!]
[!IF "$g_In_Ch_Inhib    = 'true'"!][!VAR "g_StructMembers_Channel" = "concat($g_StructMembers_Channel, 'ComM_InhibitionInitValueOfChannelType InhibitionInitValueOfChannel;~')"!][!ENDIF!]
[!IF "$g_In_Ch_MinTime  = 'true'"!][!VAR "g_StructMembers_Channel" = "concat($g_StructMembers_Channel, 'ComM_MinFullComTimeOfChannelType MinFullComTimeOfChannel;~')"!][!ENDIF!]
[!IF "$g_In_Ch_NmLight  = 'true'"!][!VAR "g_StructMembers_Channel" = "concat($g_StructMembers_Channel, 'ComM_NmLightDurationOfChannelType NmLightDurationOfChannel;~')"!][!ENDIF!]
[!IF "$g_In_Ch_NmSilent = 'true'"!][!VAR "g_StructMembers_Channel" = "concat($g_StructMembers_Channel, 'ComM_NmLightSilentDurationOfChannelType NmLightSilentDurationOfChannel;~')"!][!ENDIF!]
[!IF "$g_In_Ch_NmSupp   = 'true'"!][!VAR "g_StructMembers_Channel" = "concat($g_StructMembers_Channel, 'ComM_NmSupportOfChannelType NmSupportOfChannel;~')"!][!ENDIF!]
[!IF "$g_In_Ch_PassLin  = 'true'"!][!VAR "g_StructMembers_Channel" = "concat($g_StructMembers_Channel, 'ComM_PassiveOrLinSlaveOfChannelType PassiveOrLinSlaveOfChannel;~')"!][!ENDIF!]
[!IF "$g_In_Ch_SilSupp  = 'true'"!][!VAR "g_StructMembers_Channel" = "concat($g_StructMembers_Channel, 'ComM_SilentSupportOfChannelType SilentSupportOfChannel;~')"!][!ENDIF!]
[!IF "$g_In_Ch_NmType   = 'true'"!][!VAR "g_StructMembers_Channel" = "concat($g_StructMembers_Channel, 'ComM_NmTypeOfChannelType NmTypeOfChannel;~')"!][!ENDIF!]
[!IF "$g_In_Ch_Wakeup   = 'true'"!][!VAR "g_StructMembers_Channel" = "concat($g_StructMembers_Channel, 'ComM_WakeupStateOfChannelType WakeupStateOfChannel;~')"!][!ENDIF!]
[!IF "$g_In_Ch_GetApi   = 'true'"!][!VAR "g_StructMembers_Channel" = "concat($g_StructMembers_Channel, 'GetCurrentBusSMModeApiType GetCurrentBusSMModeApiOfChannel;  /**< Query the current communication mode from the corresponding BusSM */~')"!][!ENDIF!]
[!IF "$g_In_Ch_ReqApi   = 'true'"!][!VAR "g_StructMembers_Channel" = "concat($g_StructMembers_Channel, 'RequestBusSMModeApiType RequestBusSMModeApiOfChannel;  /**< Request the communication mode from the corresponding BusSM */~')"!][!ENDIF!]

[!VAR "g_Rows_Channel" = "''"!]
[!FOR "_idx" = "1" TO "num:i($g_ChanCount)"!]
  [!VAR "_row" = "''"!]
  [!IF "$g_In_Ch_BusType  = 'true'"!][!CALL "ComM_RowAppend", "rowStr"="$_row", "val"="text:split($_colChBus, '~')[num:i($_idx)]",      "inStruct"="'true'"!][!VAR "_row"="$g_Ret"!][!ENDIF!]
  [!IF "$g_In_Ch_Inhib    = 'true'"!][!CALL "ComM_RowAppend", "rowStr"="$_row", "val"="text:split($_colChInhib, '~')[num:i($_idx)]",    "inStruct"="'true'"!][!VAR "_row"="$g_Ret"!][!ENDIF!]
  [!IF "$g_In_Ch_MinTime  = 'true'"!][!CALL "ComM_RowAppend", "rowStr"="$_row", "val"="text:split($_colChMinTime, '~')[num:i($_idx)]",  "inStruct"="'true'"!][!VAR "_row"="$g_Ret"!][!ENDIF!]
  [!IF "$g_In_Ch_NmLight  = 'true'"!][!CALL "ComM_RowAppend", "rowStr"="$_row", "val"="text:split($_colChNmLight, '~')[num:i($_idx)]",  "inStruct"="'true'"!][!VAR "_row"="$g_Ret"!][!ENDIF!]
  [!IF "$g_In_Ch_NmSilent = 'true'"!][!CALL "ComM_RowAppend", "rowStr"="$_row", "val"="text:split($_colChNmSilent, '~')[num:i($_idx)]", "inStruct"="'true'"!][!VAR "_row"="$g_Ret"!][!ENDIF!]
  [!IF "$g_In_Ch_NmSupp   = 'true'"!][!CALL "ComM_RowAppend", "rowStr"="$_row", "val"="text:split($_colChNmSupp, '~')[num:i($_idx)]",   "inStruct"="'true'"!][!VAR "_row"="$g_Ret"!][!ENDIF!]
  [!IF "$g_In_Ch_PassLin  = 'true'"!][!CALL "ComM_RowAppend", "rowStr"="$_row", "val"="text:split($_colChPassLin, '~')[num:i($_idx)]",  "inStruct"="'true'"!][!VAR "_row"="$g_Ret"!][!ENDIF!]
  [!IF "$g_In_Ch_SilSupp  = 'true'"!][!CALL "ComM_RowAppend", "rowStr"="$_row", "val"="text:split($_colChSilSupp, '~')[num:i($_idx)]",  "inStruct"="'true'"!][!VAR "_row"="$g_Ret"!][!ENDIF!]
  [!IF "$g_In_Ch_NmType   = 'true'"!][!CALL "ComM_RowAppend", "rowStr"="$_row", "val"="text:split($_colChNmType, '~')[num:i($_idx)]",   "inStruct"="'true'"!][!VAR "_row"="$g_Ret"!][!ENDIF!]
  [!IF "$g_In_Ch_Wakeup   = 'true'"!][!CALL "ComM_RowAppend", "rowStr"="$_row", "val"="text:split($_colChWakeup, '~')[num:i($_idx)]",   "inStruct"="'true'"!][!VAR "_row"="$g_Ret"!][!ENDIF!]
  [!IF "$g_In_Ch_GetApi   = 'true'"!][!CALL "ComM_RowAppend", "rowStr"="$_row", "val"="text:split($_colChGetApi, '~')[num:i($_idx)]",   "inStruct"="'true'"!][!VAR "_row"="$g_Ret"!][!ENDIF!]
  [!IF "$g_In_Ch_ReqApi   = 'true'"!][!CALL "ComM_RowAppend", "rowStr"="$_row", "val"="text:split($_colChReqApi, '~')[num:i($_idx)]",   "inStruct"="'true'"!][!VAR "_row"="$g_Ret"!][!ENDIF!]
  [!VAR "g_Rows_Channel" = "concat($g_Rows_Channel, '{ ', $_row, ' }~')"!]
[!ENDFOR!]
[!VAR "g_Emit_Channel" = "'true'"!]
[!VAR "g_SwChannel" = "'STD_ON'"!]

[!/* ------------------------------------------------------------------------
 * 5. Build User Request Bytes, ChannelPb, User, and UserByteMask
 * ------------------------------------------------------------------------ */!]
[!VAR "_chAttachedMap" = "''"!]
[!VAR "_chReqStartMap" = "''"!]
[!VAR "_chSpanList" = "''"!]
[!VAR "g_UserReqFullComSize" = "num:i(0)"!]

[!LOOP "text:split($g_ChanOrder, '~')"!]
  [!VAR "_cid" = "text:split(., '|')[1]"!]
  [!VAR "_cPath" = "text:split(., '|')[3]"!]
  [!VAR "_uSeenCh" = "''"!]
  [!VAR "_uListCh" = "''"!]
  [!VAR "_uCntCh" = "num:i(0)"!]
  [!SELECT "node:ref($_cPath)"!]
    [!CALL "ComM_CollectChildPaths", "childDef" = "'ComMUserPerChannel'"!]
    [!LOOP "text:split($g_Ret, '~')"!]
      [!SELECT "node:ref(.)"!]
        [!VAR "_refP" = "''"!]
        [!IF "node:exists(ComMUserChannel)"!]
          [!CALL "ComM_ResolveRefPath", "refVal" = "string(node:value(ComMUserChannel))"!]
          [!VAR "_refP" = "$g_Ret"!]
        [!ENDIF!]
        [!IF "$_refP = ''"!]
          [!ERROR "ComMUserChannel must reference a ComMUser"!]
        [!ENDIF!]
        [!CALL "ComM_MapGet", "mapStr" = "$_userPathToIdMap", "key" = "$_refP", "defaultVal" = "''"!]
        [!IF "$g_Ret = ''"!]
          [!ERROR "ComMUserChannel must reference a ComMUser"!]
        [!ENDIF!]
        [!VAR "_uid" = "$g_Ret"!]
        [!CALL "ComM_SetHas", "setStr" = "$_uSeenCh", "item" = "$_uid"!]
        [!IF "$g_Ret = 'false'"!]
          [!VAR "_uSeenCh" = "concat($_uSeenCh, $_uid, '~')"!]
          [!VAR "_uListCh" = "concat($_uListCh, $_uid, '|', string($_uCntCh), '~')"!]
          [!VAR "_uCntCh" = "num:i($_uCntCh + 1)"!]
        [!ENDIF!]
      [!ENDSELECT!]
    [!ENDLOOP!]
  [!ENDSELECT!]
  [!VAR "_chAttachedMap" = "concat($_chAttachedMap, $_cid, '::=', $_uListCh, '~')"!]
  [!VAR "_start" = "num:i($g_UserReqFullComSize)"!]
  [!VAR "_chReqStartMap" = "concat($_chReqStartMap, $_cid, '::=', string($_start), '~')"!]
  [!VAR "_nBytes" = "num:i(num:floor(num:i($_uCntCh + 7) div 8))"!]
  [!VAR "g_UserReqFullComSize" = "num:i($_start + $_nBytes)"!]
  [!IF "num:i($_uCntCh) > 0"!]
    [!VAR "_chSpanList" = "concat($_chSpanList, string($_start), '|', string($g_UserReqFullComSize), '|TRUE~')"!]
  [!ELSE!]
    [!VAR "_chSpanList" = "concat($_chSpanList, 'NONE|NONE|FALSE~')"!]
  [!ENDIF!]
[!ENDLOOP!]

[!/* Accumulate per-user mask rows iterating channels in ECUC order (matching Java) */!]
[!VAR "_userMasksMap" = "''"!]
[!LOOP "text:split($_chanEcucPaths, '~')"!]
  [!VAR "_cPath" = "."!]
  [!CALL "ComM_MapGet", "mapStr" = "$_chanPathToIdMap", "key" = "$_cPath", "defaultVal" = "'0'"!]
  [!VAR "_cid" = "$g_Ret"!]
  [!CALL "ComM_MapGet", "mapStr" = "$_chReqStartMap", "key" = "$_cid", "defaultVal" = "'0'"!]
  [!VAR "_reqStart" = "num:i($g_Ret)"!]
  [!VAR "_uList" = "''"!]
  [!/* Lookup cid in _chAttachedMap (note nested '~' inside value cannot use ComM_MapGet; split cleanly with marker ::# ) */!]
  [!SELECT "node:ref($_cPath)"!]
    [!VAR "_uSeenEc" = "''"!]
    [!VAR "_bitIdx" = "num:i(0)"!]
    [!CALL "ComM_CollectChildPaths", "childDef" = "'ComMUserPerChannel'"!]
    [!LOOP "text:split($g_Ret, '~')"!]
      [!SELECT "node:ref(.)"!]
        [!CALL "ComM_ResolveRefPath", "refVal" = "string(node:value(ComMUserChannel))"!]
        [!CALL "ComM_MapGet", "mapStr" = "$_userPathToIdMap", "key" = "$g_Ret", "defaultVal" = "''"!]
        [!VAR "_uid" = "$g_Ret"!]
        [!CALL "ComM_SetHas", "setStr" = "$_uSeenEc", "item" = "$_uid"!]
        [!IF "$g_Ret = 'false'"!]
          [!VAR "_uSeenEc" = "concat($_uSeenEc, $_uid, '~')"!]
          [!VAR "_byteIdx" = "num:i($_reqStart + num:floor(num:i($_bitIdx) div 8))"!]
          [!VAR "_bitInByte" = "num:i(num:i($_bitIdx) - (num:floor(num:i($_bitIdx) div 8) * 8))"!]
          [!VAR "_setVal" = "num:i(bit:shl(1, num:i($_bitInByte)))"!]
          [!VAR "_clrVal" = "num:i(255 - num:i($_setVal))"!]
          [!CALL "ComM_FormatHex2", "val" = "$_clrVal"!][!VAR "_clrHex" = "$g_Ret"!]
          [!CALL "ComM_FormatHex2", "val" = "$_setVal"!][!VAR "_setHex" = "$g_Ret"!]
          [!VAR "_rowTok" = "concat($_cid, 'u|', $_clrHex, '|', $_setHex, '|', string($_byteIdx), 'u')"!]
          [!VAR "_userMasksMap" = "concat($_userMasksMap, $_uid, '|', $_rowTok, '~')"!]
          [!VAR "_bitIdx" = "num:i($_bitIdx + 1)"!]
        [!ENDIF!]
      [!ENDSELECT!]
    [!ENDLOOP!]
  [!ENDSELECT!]
[!ENDLOOP!]

[!/* Flatten mask rows by user handle 0 .. g_UserSize - 1 */!]
[!VAR "_colUbmCh" = "''"!]
[!VAR "_colUbmClr" = "''"!]
[!VAR "_colUbmSet" = "''"!]
[!VAR "_colUbmIdx" = "''"!]
[!VAR "g_UserByteMaskCount" = "num:i(0)"!]
[!VAR "_uSpanList" = "''"!]
[!VAR "_colUserPnc" = "''"!]

[!IF "num:i($g_UserSize) > 0"!]
  [!FOR "_u" = "0" TO "num:i($g_UserSize - 1)"!]
    [!VAR "_colUserPnc" = "concat($_colUserPnc, 'FALSE~')"!]
    [!VAR "_uStart" = "num:i($g_UserByteMaskCount)"!]
    [!VAR "_uStr" = "string($_u)"!]
    [!LOOP "text:split($_userMasksMap, '~')"!]
      [!IF "text:split(., '|')[1] = $_uStr"!]
        [!VAR "_colUbmCh"  = "concat($_colUbmCh,  text:split(., '|')[2], '~')"!]
        [!VAR "_colUbmClr" = "concat($_colUbmClr, text:split(., '|')[3], '~')"!]
        [!VAR "_colUbmSet" = "concat($_colUbmSet, text:split(., '|')[4], '~')"!]
        [!VAR "_colUbmIdx" = "concat($_colUbmIdx, text:split(., '|')[5], '~')"!]
        [!VAR "g_UserByteMaskCount" = "num:i($g_UserByteMaskCount + 1)"!]
      [!ENDIF!]
    [!ENDLOOP!]
    [!IF "num:i($g_UserByteMaskCount) > num:i($_uStart)"!]
      [!VAR "_uSpanList" = "concat($_uSpanList, string($_uStart), '|', string($g_UserByteMaskCount), '|TRUE~')"!]
    [!ELSE!]
      [!VAR "_uSpanList" = "concat($_uSpanList, 'NONE|NONE|FALSE~')"!]
    [!ENDIF!]
  [!ENDFOR!]
[!ENDIF!]

[!/* Compute ChannelPb range widths, sentinels, and folded fields */!]
[!CALL "ComM_Width", "cnt" = "$g_UserReqFullComSize", "reserveInvalid" = "'true'"!]
[!VAR "g_Width_UserReqFullComSpan" = "$g_Ret"!]
[!CALL "ComM_Sentinel", "w" = "$g_Width_UserReqFullComSpan"!]
[!VAR "g_Sentinel_UserReqFullComSpan" = "$g_Ret"!]

[!VAR "_colChPbEnd" = "''"!]
[!VAR "_colChPbStart" = "''"!]
[!VAR "_colChPbUsed" = "''"!]
[!VAR "_hasChPbData" = "'false'"!]
[!IF "num:i($g_UserReqFullComSize) > 0"!][!VAR "_hasChPbData" = "'true'"!][!ENDIF!]
[!LOOP "text:split($_chSpanList, '~')"!]
  [!VAR "_s0" = "text:split(., '|')[1]"!]
  [!VAR "_s1" = "text:split(., '|')[2]"!]
  [!VAR "_sU" = "text:split(., '|')[3]"!]
  [!IF "$_s0 = 'NONE'"!]
    [!VAR "_colChPbStart" = "concat($_colChPbStart, $g_Sentinel_UserReqFullComSpan, '~')"!]
    [!VAR "_colChPbEnd"   = "concat($_colChPbEnd,   $g_Sentinel_UserReqFullComSpan, '~')"!]
  [!ELSE!]
    [!VAR "_colChPbStart" = "concat($_colChPbStart, $_s0, 'u~')"!]
    [!VAR "_colChPbEnd"   = "concat($_colChPbEnd,   $_s1, 'u~')"!]
  [!ENDIF!]
  [!VAR "_colChPbUsed" = "concat($_colChPbUsed, $_sU, '~')"!]
[!ENDLOOP!]

[!CALL "ComM_FoldField", "table"="'ChannelPb'", "member"="'UserReqFullComEndIdx'", "vals"="$_colChPbEnd", "enabled"="$_hasChPbData", "allowFold"="'true'"!]
[!VAR "g_Sw_ChPb_End"="$g_F_Sw"!][!VAR "g_IsDef_ChPb_End"="$g_F_IsDef"!][!VAR "g_Eq2_ChPb_End"="$g_F_Eq2"!][!VAR "g_In_ChPb_End"="$g_F_InStruct"!][!VAR "g_Expr_ChPb_End"="$g_F_Expr"!]

[!CALL "ComM_FoldField", "table"="'ChannelPb'", "member"="'UserReqFullComStartIdx'", "vals"="$_colChPbStart", "enabled"="$_hasChPbData", "allowFold"="'true'"!]
[!VAR "g_Sw_ChPb_Start"="$g_F_Sw"!][!VAR "g_IsDef_ChPb_Start"="$g_F_IsDef"!][!VAR "g_Eq2_ChPb_Start"="$g_F_Eq2"!][!VAR "g_In_ChPb_Start"="$g_F_InStruct"!][!VAR "g_Expr_ChPb_Start"="$g_F_Expr"!]

[!CALL "ComM_FoldField", "table"="'ChannelPb'", "member"="'UserReqFullComUsed'", "vals"="$_colChPbUsed", "enabled"="$_hasChPbData", "allowFold"="'true'", "unused"="'FALSE'", "isBool"="'true'"!]
[!VAR "g_Sw_ChPb_Used"="$g_F_Sw"!][!VAR "g_IsDef_ChPb_Used"="$g_F_IsDef"!][!VAR "g_Eq2_ChPb_Used"="$g_F_Eq2"!][!VAR "g_In_ChPb_Used"="$g_F_InStruct"!][!VAR "g_Expr_ChPb_Used"="$g_F_Expr"!]

[!VAR "g_StructMembers_ChannelPb" = "''"!]
[!IF "$g_In_ChPb_End   = 'true'"!][!VAR "g_StructMembers_ChannelPb" = "concat($g_StructMembers_ChannelPb, 'ComM_UserReqFullComEndIdxOfChannelPbType UserReqFullComEndIdxOfChannelPb;~')"!][!ENDIF!]
[!IF "$g_In_ChPb_Start = 'true'"!][!VAR "g_StructMembers_ChannelPb" = "concat($g_StructMembers_ChannelPb, 'ComM_UserReqFullComStartIdxOfChannelPbType UserReqFullComStartIdxOfChannelPb;~')"!][!ENDIF!]
[!IF "$g_In_ChPb_Used  = 'true'"!][!VAR "g_StructMembers_ChannelPb" = "concat($g_StructMembers_ChannelPb, 'ComM_UserReqFullComUsedOfChannelPbType UserReqFullComUsedOfChannelPb;~')"!][!ENDIF!]

[!VAR "g_Emit_ChannelPb" = "'false'"!]
[!VAR "g_Rows_ChannelPb" = "''"!]
[!IF "$g_StructMembers_ChannelPb != ''"!]
  [!VAR "g_Emit_ChannelPb" = "'true'"!]
  [!FOR "_idx" = "1" TO "num:i($g_ChanCount)"!]
    [!VAR "_row" = "''"!]
    [!IF "$g_In_ChPb_End   = 'true'"!][!CALL "ComM_RowAppend", "rowStr"="$_row", "val"="text:split($_colChPbEnd, '~')[num:i($_idx)]",   "inStruct"="'true'"!][!VAR "_row"="$g_Ret"!][!ENDIF!]
    [!IF "$g_In_ChPb_Start = 'true'"!][!CALL "ComM_RowAppend", "rowStr"="$_row", "val"="text:split($_colChPbStart, '~')[num:i($_idx)]", "inStruct"="'true'"!][!VAR "_row"="$g_Ret"!][!ENDIF!]
    [!IF "$g_In_ChPb_Used  = 'true'"!][!CALL "ComM_RowAppend", "rowStr"="$_row", "val"="text:split($_colChPbUsed, '~')[num:i($_idx)]",  "inStruct"="'true'"!][!VAR "_row"="$g_Ret"!][!ENDIF!]
    [!VAR "g_Rows_ChannelPb" = "concat($g_Rows_ChannelPb, '{ ', $_row, ' }~')"!]
  [!ENDFOR!]
[!ENDIF!]
[!VAR "g_SwChannelPb" = "'STD_OFF'"!][!IF "$_hasChPbData = 'true'"!][!VAR "g_SwChannelPb" = "'STD_ON'"!][!ENDIF!]

[!/* Compute User spans & User fields */!]
[!CALL "ComM_Width", "cnt" = "$g_UserByteMaskCount", "reserveInvalid" = "'true'"!]
[!VAR "g_Width_UserByteMaskSpan" = "$g_Ret"!]
[!CALL "ComM_Sentinel", "w" = "$g_Width_UserByteMaskSpan"!]
[!VAR "g_Sentinel_UserByteMaskSpan" = "$g_Ret"!]

[!VAR "_colUsrEnd" = "''"!]
[!VAR "_colUsrStart" = "''"!]
[!VAR "_colUsrUsed" = "''"!]
[!LOOP "text:split($_uSpanList, '~')"!]
  [!VAR "_s0" = "text:split(., '|')[1]"!]
  [!VAR "_s1" = "text:split(., '|')[2]"!]
  [!VAR "_sU" = "text:split(., '|')[3]"!]
  [!IF "$_s0 = 'NONE'"!]
    [!VAR "_colUsrStart" = "concat($_colUsrStart, $g_Sentinel_UserByteMaskSpan, '~')"!]
    [!VAR "_colUsrEnd"   = "concat($_colUsrEnd,   $g_Sentinel_UserByteMaskSpan, '~')"!]
  [!ELSE!]
    [!VAR "_colUsrStart" = "concat($_colUsrStart, $_s0, 'u~')"!]
    [!VAR "_colUsrEnd"   = "concat($_colUsrEnd,   $_s1, 'u~')"!]
  [!ENDIF!]
  [!VAR "_colUsrUsed" = "concat($_colUsrUsed, $_sU, '~')"!]
[!ENDLOOP!]

[!VAR "_hasUsr" = "'false'"!][!IF "num:i($g_UserSize) > 0"!][!VAR "_hasUsr" = "'true'"!][!ENDIF!]
[!VAR "_hasUbm" = "'false'"!][!IF "num:i($g_UserByteMaskCount) > 0"!][!VAR "_hasUbm" = "'true'"!][!ENDIF!]

[!CALL "ComM_FoldField", "table"="'User'", "member"="'PncUser'", "vals"="$_colUserPnc", "enabled"="$_hasUsr", "allowFold"="'false'", "unused"="'FALSE'", "isBool"="'true'"!]
[!VAR "g_Sw_Usr_Pnc"="$g_F_Sw"!][!VAR "g_IsDef_Usr_Pnc"="$g_F_IsDef"!][!VAR "g_Eq2_Usr_Pnc"="$g_F_Eq2"!][!VAR "g_In_Usr_Pnc"="$g_F_InStruct"!][!VAR "g_Expr_Usr_Pnc"="$g_F_Expr"!]

[!CALL "ComM_FoldField", "table"="'User'", "member"="'UserByteMaskEndIdx'", "vals"="$_colUsrEnd", "enabled"="$_hasUbm", "allowFold"="'true'"!]
[!VAR "g_Sw_Usr_End"="$g_F_Sw"!][!VAR "g_IsDef_Usr_End"="$g_F_IsDef"!][!VAR "g_Eq2_Usr_End"="$g_F_Eq2"!][!VAR "g_In_Usr_End"="$g_F_InStruct"!][!VAR "g_Expr_Usr_End"="$g_F_Expr"!]

[!CALL "ComM_FoldField", "table"="'User'", "member"="'UserByteMaskStartIdx'", "vals"="$_colUsrStart", "enabled"="$_hasUbm", "allowFold"="'true'"!]
[!VAR "g_Sw_Usr_Start"="$g_F_Sw"!][!VAR "g_IsDef_Usr_Start"="$g_F_IsDef"!][!VAR "g_Eq2_Usr_Start"="$g_F_Eq2"!][!VAR "g_In_Usr_Start"="$g_F_InStruct"!][!VAR "g_Expr_Usr_Start"="$g_F_Expr"!]

[!CALL "ComM_FoldField", "table"="'User'", "member"="'UserByteMaskUsed'", "vals"="$_colUsrUsed", "enabled"="$_hasUbm", "allowFold"="'true'", "unused"="'FALSE'", "isBool"="'true'"!]
[!VAR "g_Sw_Usr_Used"="$g_F_Sw"!][!VAR "g_IsDef_Usr_Used"="$g_F_IsDef"!][!VAR "g_Eq2_Usr_Used"="$g_F_Eq2"!][!VAR "g_In_Usr_Used"="$g_F_InStruct"!][!VAR "g_Expr_Usr_Used"="$g_F_Expr"!]

[!VAR "g_StructMembers_User" = "''"!]
[!IF "$g_In_Usr_Pnc   = 'true'"!][!VAR "g_StructMembers_User" = "concat($g_StructMembers_User, 'ComM_PncUserOfUserType PncUserOfUser;  /**< decides if a user is a partial network user or a direct channel user */~')"!][!ENDIF!]
[!IF "$g_In_Usr_End   = 'true'"!][!VAR "g_StructMembers_User" = "concat($g_StructMembers_User, 'ComM_UserByteMaskEndIdxOfUserType UserByteMaskEndIdxOfUser;~')"!][!ENDIF!]
[!IF "$g_In_Usr_Start = 'true'"!][!VAR "g_StructMembers_User" = "concat($g_StructMembers_User, 'ComM_UserByteMaskStartIdxOfUserType UserByteMaskStartIdxOfUser;~')"!][!ENDIF!]
[!IF "$g_In_Usr_Used  = 'true'"!][!VAR "g_StructMembers_User" = "concat($g_StructMembers_User, 'ComM_UserByteMaskUsedOfUserType UserByteMaskUsedOfUser;~')"!][!ENDIF!]

[!VAR "g_Emit_User" = "'false'"!]
[!VAR "g_Rows_User" = "''"!]
[!IF "$g_StructMembers_User != ''"!]
  [!VAR "g_Emit_User" = "'true'"!]
  [!FOR "_idx" = "1" TO "num:i($g_UserSize)"!]
    [!VAR "_row" = "''"!]
    [!IF "$g_In_Usr_Pnc   = 'true'"!][!CALL "ComM_RowAppend", "rowStr"="$_row", "val"="text:split($_colUserPnc, '~')[num:i($_idx)]",  "inStruct"="'true'"!][!VAR "_row"="$g_Ret"!][!ENDIF!]
    [!IF "$g_In_Usr_End   = 'true'"!][!CALL "ComM_RowAppend", "rowStr"="$_row", "val"="text:split($_colUsrEnd, '~')[num:i($_idx)]",   "inStruct"="'true'"!][!VAR "_row"="$g_Ret"!][!ENDIF!]
    [!IF "$g_In_Usr_Start = 'true'"!][!CALL "ComM_RowAppend", "rowStr"="$_row", "val"="text:split($_colUsrStart, '~')[num:i($_idx)]", "inStruct"="'true'"!][!VAR "_row"="$g_Ret"!][!ENDIF!]
    [!IF "$g_In_Usr_Used  = 'true'"!][!CALL "ComM_RowAppend", "rowStr"="$_row", "val"="text:split($_colUsrUsed, '~')[num:i($_idx)]",  "inStruct"="'true'"!][!VAR "_row"="$g_Ret"!][!ENDIF!]
    [!VAR "g_Rows_User" = "concat($g_Rows_User, '{ ', $_row, ' }~')"!]
  [!ENDFOR!]
[!ENDIF!]
[!VAR "g_SwUser" = "'STD_OFF'"!][!IF "$_hasUsr = 'true'"!][!VAR "g_SwUser" = "'STD_ON'"!][!ENDIF!]

[!/* Fold UserByteMask fields */!]
[!CALL "ComM_FoldField", "table"="'UserByteMask'", "member"="'Channel'", "vals"="$_colUbmCh", "enabled"="$_hasUbm", "allowFold"="'true'"!]
[!VAR "g_Sw_Ubm_Ch"="$g_F_Sw"!][!VAR "g_IsDef_Ubm_Ch"="$g_F_IsDef"!][!VAR "g_Eq2_Ubm_Ch"="$g_F_Eq2"!][!VAR "g_In_Ubm_Ch"="$g_F_InStruct"!][!VAR "g_Expr_Ubm_Ch"="$g_F_Expr"!]

[!CALL "ComM_FoldField", "table"="'UserByteMask'", "member"="'ClearMask'", "vals"="$_colUbmClr", "enabled"="$_hasUbm", "allowFold"="'true'"!]
[!VAR "g_Sw_Ubm_Clr"="$g_F_Sw"!][!VAR "g_IsDef_Ubm_Clr"="$g_F_IsDef"!][!VAR "g_Eq2_Ubm_Clr"="$g_F_Eq2"!][!VAR "g_In_Ubm_Clr"="$g_F_InStruct"!][!VAR "g_Expr_Ubm_Clr"="$g_F_Expr"!]

[!CALL "ComM_FoldField", "table"="'UserByteMask'", "member"="'SetMask'", "vals"="$_colUbmSet", "enabled"="$_hasUbm", "allowFold"="'true'"!]
[!VAR "g_Sw_Ubm_Set"="$g_F_Sw"!][!VAR "g_IsDef_Ubm_Set"="$g_F_IsDef"!][!VAR "g_Eq2_Ubm_Set"="$g_F_Eq2"!][!VAR "g_In_Ubm_Set"="$g_F_InStruct"!][!VAR "g_Expr_Ubm_Set"="$g_F_Expr"!]

[!CALL "ComM_FoldField", "table"="'UserByteMask'", "member"="'UserReqFullComIdx'", "vals"="$_colUbmIdx", "enabled"="$_hasUbm", "allowFold"="'true'"!]
[!VAR "g_Sw_Ubm_Idx"="$g_F_Sw"!][!VAR "g_IsDef_Ubm_Idx"="$g_F_IsDef"!][!VAR "g_Eq2_Ubm_Idx"="$g_F_Eq2"!][!VAR "g_In_Ubm_Idx"="$g_F_InStruct"!][!VAR "g_Expr_Ubm_Idx"="$g_F_Expr"!]

[!VAR "g_StructMembers_UserByteMask" = "''"!]
[!IF "$g_In_Ubm_Ch  = 'true'"!][!VAR "g_StructMembers_UserByteMask" = "concat($g_StructMembers_UserByteMask, 'ComM_ChannelOfUserByteMaskType ChannelOfUserByteMask;~')"!][!ENDIF!]
[!IF "$g_In_Ubm_Clr = 'true'"!][!VAR "g_StructMembers_UserByteMask" = "concat($g_StructMembers_UserByteMask, 'ComM_ClearMaskOfUserByteMaskType ClearMaskOfUserByteMask;~')"!][!ENDIF!]
[!IF "$g_In_Ubm_Set = 'true'"!][!VAR "g_StructMembers_UserByteMask" = "concat($g_StructMembers_UserByteMask, 'ComM_SetMaskOfUserByteMaskType SetMaskOfUserByteMask;~')"!][!ENDIF!]
[!IF "$g_In_Ubm_Idx = 'true'"!][!VAR "g_StructMembers_UserByteMask" = "concat($g_StructMembers_UserByteMask, 'ComM_UserReqFullComIdxOfUserByteMaskType UserReqFullComIdxOfUserByteMask;~')"!][!ENDIF!]

[!VAR "g_Emit_UserByteMask" = "'false'"!]
[!VAR "g_Rows_UserByteMask" = "''"!]
[!IF "$g_StructMembers_UserByteMask != ''"!]
  [!VAR "g_Emit_UserByteMask" = "'true'"!]
  [!FOR "_idx" = "1" TO "num:i($g_UserByteMaskCount)"!]
    [!VAR "_row" = "''"!]
    [!IF "$g_In_Ubm_Ch  = 'true'"!][!CALL "ComM_RowAppend", "rowStr"="$_row", "val"="text:split($_colUbmCh, '~')[num:i($_idx)]",  "inStruct"="'true'"!][!VAR "_row"="$g_Ret"!][!ENDIF!]
    [!IF "$g_In_Ubm_Clr = 'true'"!][!CALL "ComM_RowAppend", "rowStr"="$_row", "val"="text:split($_colUbmClr, '~')[num:i($_idx)]", "inStruct"="'true'"!][!VAR "_row"="$g_Ret"!][!ENDIF!]
    [!IF "$g_In_Ubm_Set = 'true'"!][!CALL "ComM_RowAppend", "rowStr"="$_row", "val"="text:split($_colUbmSet, '~')[num:i($_idx)]", "inStruct"="'true'"!][!VAR "_row"="$g_Ret"!][!ENDIF!]
    [!IF "$g_In_Ubm_Idx = 'true'"!][!CALL "ComM_RowAppend", "rowStr"="$_row", "val"="text:split($_colUbmIdx, '~')[num:i($_idx)]", "inStruct"="'true'"!][!VAR "_row"="$g_Ret"!][!ENDIF!]
    [!VAR "g_Rows_UserByteMask" = "concat($g_Rows_UserByteMask, '{ ', $_row, ' }~')"!]
  [!ENDFOR!]
[!ENDIF!]
[!VAR "g_SwUserByteMask" = "'STD_OFF'"!][!IF "$_hasUbm = 'true'"!][!VAR "g_SwUserByteMask" = "'STD_ON'"!][!ENDIF!]

[!/* ------------------------------------------------------------------------
 * 6. Global Feature Flags, RAM Object Sizes, and Typedef Widths
 * ------------------------------------------------------------------------ */!]
[!VAR "_hasDcm" = "'false'"!]
[!IF "node:exists(as:modconf('Dcm')[1])"!][!VAR "_hasDcm" = "'true'"!][!ENDIF!]
[!VAR "_keepAwake" = "'true'"!]
[!IF "$_onlyPassive = 'true'"!][!VAR "_keepAwake" = "'false'"!][!ENDIF!]

[!VAR "g_SwDcmIndication"         = "'STD_OFF'"!][!VAR "g_Eq2_DcmIndication" = "''"!][!VAR "g_Sz_DcmIndication" = "'0'"!][!VAR "g_Val_DcmIndication" = "'FALSE'"!]
[!IF "$_hasDcm = 'true'"!][!VAR "g_SwDcmIndication" = "'STD_ON'"!][!VAR "g_Eq2_DcmIndication" = "'TRUE'"!][!VAR "g_Sz_DcmIndication" = "'1'"!][!VAR "g_Val_DcmIndication" = "'TRUE'"!][!ENDIF!]

[!VAR "g_SwKeepAwakeChannels"     = "'STD_OFF'"!][!VAR "g_Eq2_KeepAwakeChannels" = "''"!][!VAR "g_Sz_KeepAwakeChannels" = "'0'"!][!VAR "g_Val_KeepAwakeChannels" = "'FALSE'"!]
[!IF "$_keepAwake = 'true'"!][!VAR "g_SwKeepAwakeChannels" = "'STD_ON'"!][!VAR "g_Eq2_KeepAwakeChannels" = "'TRUE'"!][!VAR "g_Sz_KeepAwakeChannels" = "'1'"!][!VAR "g_Val_KeepAwakeChannels" = "'TRUE'"!][!ENDIF!]

[!VAR "g_SwModeLimitation"        = "'STD_OFF'"!][!VAR "g_Eq2_ModeLimitation" = "''"!][!VAR "g_Sz_ModeLimitation" = "'0'"!][!VAR "g_Val_ModeLimitation" = "'FALSE'"!]
[!IF "$_modeLimit = 'true'"!][!VAR "g_SwModeLimitation" = "'STD_ON'"!][!VAR "g_Eq2_ModeLimitation" = "'TRUE'"!][!VAR "g_Sz_ModeLimitation" = "'1'"!][!VAR "g_Val_ModeLimitation" = "'TRUE'"!][!ENDIF!]

[!VAR "g_SwWakeupInhibition"      = "'STD_OFF'"!][!VAR "g_Eq2_WakeupInhibition" = "''"!][!VAR "g_Sz_WakeupInhibition" = "'0'"!][!VAR "g_Val_WakeupInhibition" = "'FALSE'"!]
[!IF "$_wakeupInhib = 'true'"!][!VAR "g_SwWakeupInhibition" = "'STD_ON'"!][!VAR "g_Eq2_WakeupInhibition" = "'TRUE'"!][!VAR "g_Sz_WakeupInhibition" = "'1'"!][!VAR "g_Val_WakeupInhibition" = "'TRUE'"!][!ENDIF!]

[!VAR "g_SwFullNmType"            = "'STD_OFF'"!][!VAR "g_Eq2_FullNmType" = "''"!][!VAR "g_Sz_FullNmType" = "'0'"!][!VAR "g_Val_FullNmType" = "'FALSE'"!]
[!IF "$_hasNmFULL = 'true'"!][!VAR "g_SwFullNmType" = "'STD_ON'"!][!VAR "g_Eq2_FullNmType" = "'TRUE'"!][!VAR "g_Sz_FullNmType" = "'1'"!][!VAR "g_Val_FullNmType" = "'TRUE'"!][!ENDIF!]

[!VAR "g_SwLightNmType"           = "'STD_OFF'"!][!VAR "g_Eq2_LightNmType" = "''"!][!VAR "g_Sz_LightNmType" = "'0'"!][!VAR "g_Val_LightNmType" = "'FALSE'"!]
[!IF "$_hasNmLIGHT = 'true'"!][!VAR "g_SwLightNmType" = "'STD_ON'"!][!VAR "g_Eq2_LightNmType" = "'TRUE'"!][!VAR "g_Sz_LightNmType" = "'1'"!][!VAR "g_Val_LightNmType" = "'TRUE'"!][!ENDIF!]

[!VAR "g_SwLinslaveNmType"        = "'STD_OFF'"!][!VAR "g_Eq2_LinslaveNmType" = "''"!][!VAR "g_Sz_LinslaveNmType" = "'0'"!][!VAR "g_Val_LinslaveNmType" = "'FALSE'"!]
[!IF "$_hasNmLINSLAVE = 'true'"!][!VAR "g_SwLinslaveNmType" = "'STD_ON'"!][!VAR "g_Eq2_LinslaveNmType" = "'TRUE'"!][!VAR "g_Sz_LinslaveNmType" = "'1'"!][!VAR "g_Val_LinslaveNmType" = "'TRUE'"!][!ENDIF!]

[!VAR "g_SwNoneNmType"            = "'STD_OFF'"!][!VAR "g_Eq2_NoneNmType" = "''"!][!VAR "g_Sz_NoneNmType" = "'0'"!][!VAR "g_Val_NoneNmType" = "'FALSE'"!]
[!IF "$_hasNmNONE = 'true'"!][!VAR "g_SwNoneNmType" = "'STD_ON'"!][!VAR "g_Eq2_NoneNmType" = "'TRUE'"!][!VAR "g_Sz_NoneNmType" = "'1'"!][!VAR "g_Val_NoneNmType" = "'TRUE'"!][!ENDIF!]

[!VAR "g_SwOnlyNoneNmType"        = "'STD_OFF'"!][!VAR "g_Eq2_OnlyNoneNmType" = "''"!][!VAR "g_Sz_OnlyNoneNmType" = "'0'"!][!VAR "g_Val_OnlyNoneNmType" = "'FALSE'"!]
[!IF "$_onlyNone = 'true'"!][!VAR "g_SwOnlyNoneNmType" = "'STD_ON'"!][!VAR "g_Eq2_OnlyNoneNmType" = "'TRUE'"!][!VAR "g_Sz_OnlyNoneNmType" = "'1'"!][!VAR "g_Val_OnlyNoneNmType" = "'TRUE'"!][!ENDIF!]

[!VAR "g_SwSynchronousWakeUp"     = "'STD_OFF'"!][!VAR "g_Eq2_SynchronousWakeUp" = "''"!][!VAR "g_Sz_SynchronousWakeUp" = "'0'"!][!VAR "g_Val_SynchronousWakeUp" = "'FALSE'"!]
[!IF "$_syncWakeUp = 'true'"!][!VAR "g_SwSynchronousWakeUp" = "'STD_ON'"!][!VAR "g_Eq2_SynchronousWakeUp" = "'TRUE'"!][!VAR "g_Sz_SynchronousWakeUp" = "'1'"!][!VAR "g_Val_SynchronousWakeUp" = "'TRUE'"!][!ENDIF!]

[!/* Optional RAM sizes */!]
[!VAR "g_BusSleepModeIndicatedSize" = "num:i(0)"!]
[!VAR "g_SwBusSleepModeIndicated"   = "'STD_OFF'"!]
[!IF "$_hasNmLINSLAVE = 'true'"!]
  [!VAR "g_BusSleepModeIndicatedSize" = "num:i($g_ChanCount)"!]
  [!VAR "g_SwBusSleepModeIndicated"   = "'STD_ON'"!]
[!ENDIF!]

[!VAR "g_DcmRequestActiveSize" = "num:i(0)"!]
[!VAR "g_SwDcmRequestActive"   = "'STD_OFF'"!]
[!VAR "g_SizeExpr_DcmRequestActive" = "'0u'"!]
[!IF "$_hasDcm = 'true' and $_keepAwake = 'true'"!]
  [!VAR "g_DcmRequestActiveSize" = "num:i($g_ChanCount)"!]
  [!VAR "g_SwDcmRequestActive"   = "'STD_ON'"!]
  [!VAR "g_SizeExpr_DcmRequestActive" = "'ComM_GetSizeOfChannelOfPCPartitionConfig()'"!]
[!ENDIF!]

[!VAR "g_MinFullComModeTimerSize" = "num:i(0)"!]
[!VAR "g_SwMinFullComModeTimer"   = "'STD_OFF'"!]
[!IF "$_minTimer = 'true'"!]
  [!VAR "g_MinFullComModeTimerSize" = "num:i($g_ChanCount)"!]
  [!VAR "g_SwMinFullComModeTimer"   = "'STD_ON'"!]
[!ENDIF!]

[!VAR "g_NmLightTimerSize" = "num:i(0)"!]
[!VAR "g_SwNmLightTimer"   = "'STD_OFF'"!]
[!IF "$_lightTimer = 'true'"!]
  [!VAR "g_NmLightTimerSize" = "num:i($g_ChanCount)"!]
  [!VAR "g_SwNmLightTimer"   = "'STD_ON'"!]
[!ENDIF!]

[!VAR "g_SwUserReqFullCom" = "'STD_OFF'"!]
[!IF "num:i($g_UserReqFullComSize) > 0"!][!VAR "g_SwUserReqFullCom" = "'STD_ON'"!][!ENDIF!]

[!/* Width typedefs */!]
[!CALL "ComM_Width", "cnt" = "$g_ChanCount", "reserveInvalid" = "'false'"!][!VAR "g_W_Chan" = "$g_Ret"!]
[!CALL "ComM_Width", "cnt" = "$g_UserSize",  "reserveInvalid" = "'false'"!][!VAR "g_W_User" = "$g_Ret"!]
[!CALL "ComM_Width", "cnt" = "$g_UserByteMaskCount", "reserveInvalid" = "'false'"!][!VAR "g_W_Ubm" = "$g_Ret"!]
[!CALL "ComM_Width", "cnt" = "$g_UserReqFullComSize", "reserveInvalid" = "'false'"!][!VAR "g_W_Urfc" = "$g_Ret"!]
[!CALL "ComM_Width", "cnt" = "$g_BusSleepModeIndicatedSize", "reserveInvalid" = "'false'"!][!VAR "g_W_Bsmi" = "$g_Ret"!]
[!CALL "ComM_Width", "cnt" = "$g_DcmRequestActiveSize", "reserveInvalid" = "'false'"!][!VAR "g_W_DcmReq" = "$g_Ret"!]
[!CALL "ComM_Width", "cnt" = "$g_MinFullComModeTimerSize", "reserveInvalid" = "'false'"!][!VAR "g_W_MinTimer" = "$g_Ret"!]
[!CALL "ComM_Width", "cnt" = "$g_NmLightTimerSize", "reserveInvalid" = "'false'"!][!VAR "g_W_LightTimer" = "$g_Ret"!]

[!ENDSELECT!][!//
[!ENDIF!][!//
[!ENDNOCODE!][!ENDMACRO!]

[!/* ============================================================================
 *  Shared Global Object Declaration/Definition Emitter: ComM_EmitObjects
 *  isExtern = 'true'  -> ComM_Cfg.h / ComM_Private_Cfg.h extern declarations
 *  isExtern = 'false' -> ComM_Lcfg.c definitions & initializers
 * ============================================================================ */!]
[!MACRO "ComM_EmitObjects", "isExtern"="'false'", "_kw"="", "_ri"="", "_row"="", "_rows"=""!][!//
[!VAR "_kw" = "''"!][!IF "$isExtern = 'true'"!][!VAR "_kw" = "'extern '"!][!ENDIF!][!//
/**********************************************************************************************************************
  ComM_Channel
**********************************************************************************************************************/
#define COMM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!IF "$isExtern = 'true'"!][!//
extern CONST(ComM_ChannelType, COMM_CONST) ComM_Channel[[!"$g_ChanCount"!]];
[!ELSE!][!//
CONST(ComM_ChannelType, COMM_CONST) ComM_Channel[[!"$g_ChanCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
[!VAR "_ri" = "num:i(0)"!][!//
[!LOOP "text:split($g_Rows_Channel, '~')"!][!//
  [!"."!][!IF "num:i($_ri + 1) < num:i($g_ChanCount)"!],[!ENDIF!]
[!VAR "_ri" = "num:i($_ri + 1)"!][!//
[!ENDLOOP!][!//
};
[!ENDIF!][!//
#define COMM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!IF "$g_Emit_ChannelPb = 'true'"!]

/**********************************************************************************************************************
  ComM_ChannelPb
**********************************************************************************************************************/
#define COMM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!IF "$isExtern = 'true'"!][!//
extern CONST(ComM_ChannelPbType, COMM_CONST) ComM_ChannelPb[[!"$g_ChanCount"!]];
[!ELSE!][!//
CONST(ComM_ChannelPbType, COMM_CONST) ComM_ChannelPb[[!"$g_ChanCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
[!VAR "_ri" = "num:i(0)"!][!//
[!LOOP "text:split($g_Rows_ChannelPb, '~')"!][!//
  [!"."!][!IF "num:i($_ri + 1) < num:i($g_ChanCount)"!],[!ENDIF!]
[!VAR "_ri" = "num:i($_ri + 1)"!][!//
[!ENDLOOP!][!//
};
[!ENDIF!][!//
#define COMM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!ENDIF!][!//

/**********************************************************************************************************************
  ComM_PartitionIdentifiers
**********************************************************************************************************************/
#define COMM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!IF "$isExtern = 'true'"!][!//
extern CONST(ComM_PartitionIdentifiersType, COMM_CONST) ComM_PartitionIdentifiers[1];
[!ELSE!][!//
CONST(ComM_PartitionIdentifiersType, COMM_CONST) ComM_PartitionIdentifiers[1] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
  { COMM_SINGLEPARTITION, 0u }
};
[!ENDIF!][!//
#define COMM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!IF "$g_Emit_User = 'true'"!]

/**********************************************************************************************************************
  ComM_User
**********************************************************************************************************************/
#define COMM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!IF "$isExtern = 'true'"!][!//
extern CONST(ComM_UserType, COMM_CONST) ComM_User[[!"$g_UserSize"!]];
[!ELSE!][!//
CONST(ComM_UserType, COMM_CONST) ComM_User[[!"$g_UserSize"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
[!VAR "_ri" = "num:i(0)"!][!//
[!LOOP "text:split($g_Rows_User, '~')"!][!//
  [!"."!][!IF "num:i($_ri + 1) < num:i($g_UserSize)"!],[!ENDIF!]
[!VAR "_ri" = "num:i($_ri + 1)"!][!//
[!ENDLOOP!][!//
};
[!ENDIF!][!//
#define COMM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!ENDIF!][!//
[!IF "$g_Emit_UserByteMask = 'true'"!]

/**********************************************************************************************************************
  ComM_UserByteMask
**********************************************************************************************************************/
#define COMM_START_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!IF "$isExtern = 'true'"!][!//
extern CONST(ComM_UserByteMaskType, COMM_CONST) ComM_UserByteMask[[!"$g_UserByteMaskCount"!]];
[!ELSE!][!//
CONST(ComM_UserByteMaskType, COMM_CONST) ComM_UserByteMask[[!"$g_UserByteMaskCount"!]] = {  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
[!VAR "_ri" = "num:i(0)"!][!//
[!LOOP "text:split($g_Rows_UserByteMask, '~')"!][!//
  [!"."!][!IF "num:i($_ri + 1) < num:i($g_UserByteMaskCount)"!],[!ENDIF!]
[!VAR "_ri" = "num:i($_ri + 1)"!][!//
[!ENDLOOP!][!//
};
[!ENDIF!][!//
#define COMM_STOP_SEC_CONST_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!ENDIF!][!//

/**********************************************************************************************************************
  ComM_ActiveComMode
**********************************************************************************************************************/
#define COMM_START_SEC_VAR_NO_INIT_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!"$_kw"!]VAR(ComM_ActiveComModeUType, COMM_VAR_NO_INIT) ComM_ActiveComMode;  /* PRQA S 0759, 1514, 1533 */  /* MD_CSL_Union, MD_CSL_ObjectOnlyAccessedOnce, MD_CSL_ObjectOnlyAccessedOnce */
#define COMM_STOP_SEC_VAR_NO_INIT_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  ComM_BusComModeReq
**********************************************************************************************************************/
#define COMM_START_SEC_VAR_NO_INIT_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!"$_kw"!]VAR(ComM_BusComModeReqUType, COMM_VAR_NO_INIT) ComM_BusComModeReq;  /* PRQA S 0759, 1514, 1533 */  /* MD_CSL_Union, MD_CSL_ObjectOnlyAccessedOnce, MD_CSL_ObjectOnlyAccessedOnce */
#define COMM_STOP_SEC_VAR_NO_INIT_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!IF "num:i($g_BusSleepModeIndicatedSize) > 0"!]

/**********************************************************************************************************************
  ComM_BusSleepModeIndicated
**********************************************************************************************************************/
#define COMM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!"$_kw"!]VAR(ComM_BusSleepModeIndicatedUType, COMM_VAR_NO_INIT) ComM_BusSleepModeIndicated;  /* PRQA S 0759, 1514, 1533 */  /* MD_CSL_Union, MD_CSL_ObjectOnlyAccessedOnce, MD_CSL_ObjectOnlyAccessedOnce */
#define COMM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!ENDIF!][!//

/**********************************************************************************************************************
  ComM_BusSmState
**********************************************************************************************************************/
#define COMM_START_SEC_VAR_NO_INIT_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!"$_kw"!]VAR(ComM_BusSmStateUType, COMM_VAR_NO_INIT) ComM_BusSmState;  /* PRQA S 0759, 1514, 1533 */  /* MD_CSL_Union, MD_CSL_ObjectOnlyAccessedOnce, MD_CSL_ObjectOnlyAccessedOnce */
#define COMM_STOP_SEC_VAR_NO_INIT_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  ComM_ComAllowed
**********************************************************************************************************************/
#define COMM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!"$_kw"!]VAR(ComM_ComAllowedUType, COMM_VAR_NO_INIT) ComM_ComAllowed;  /* PRQA S 0759, 1514, 1533 */  /* MD_CSL_Union, MD_CSL_ObjectOnlyAccessedOnce, MD_CSL_ObjectOnlyAccessedOnce */
#define COMM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!IF "num:i($g_DcmRequestActiveSize) > 0"!]

/**********************************************************************************************************************
  ComM_DcmRequestActive
**********************************************************************************************************************/
#define COMM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!"$_kw"!]VAR(ComM_DcmRequestActiveUType, COMM_VAR_NO_INIT) ComM_DcmRequestActive;  /* PRQA S 0759, 1514, 1533 */  /* MD_CSL_Union, MD_CSL_ObjectOnlyAccessedOnce, MD_CSL_ObjectOnlyAccessedOnce */
#define COMM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!ENDIF!][!//

/**********************************************************************************************************************
  ComM_EcuMWakeUpIndicated
**********************************************************************************************************************/
#define COMM_START_SEC_VAR_NOCACHE_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!"$_kw"!]volatile VAR(ComM_EcuMWakeUpIndicatedType, COMM_VAR_NO_INIT) ComM_EcuMWakeUpIndicated[1];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  ComM_Inhibition
**********************************************************************************************************************/
#define COMM_START_SEC_VAR_SAVED_ZONE0_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!"$_kw"!]VAR(ComM_InhibitionType, COMM_NVM_DATA_NO_INIT) ComM_Inhibition;  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COMM_STOP_SEC_VAR_SAVED_ZONE0_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  ComM_InitStatus
**********************************************************************************************************************/
#define COMM_START_SEC_VAR_NO_INIT_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!"$_kw"!]VAR(ComM_InitStatusType, COMM_VAR_NO_INIT) ComM_InitStatus;  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COMM_STOP_SEC_VAR_NO_INIT_UNSPECIFIED
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!IF "num:i($g_MinFullComModeTimerSize) > 0"!]

/**********************************************************************************************************************
  ComM_MinFullComModeTimer
**********************************************************************************************************************/
#define COMM_START_SEC_VAR_NO_INIT_16
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!"$_kw"!]VAR(ComM_MinFullComModeTimerUType, COMM_VAR_NO_INIT) ComM_MinFullComModeTimer;  /* PRQA S 0759, 1514, 1533 */  /* MD_CSL_Union, MD_CSL_ObjectOnlyAccessedOnce, MD_CSL_ObjectOnlyAccessedOnce */
#define COMM_STOP_SEC_VAR_NO_INIT_16
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!ENDIF!][!//
[!IF "num:i($g_NmLightTimerSize) > 0"!]

/**********************************************************************************************************************
  ComM_NmLightTimer
**********************************************************************************************************************/
#define COMM_START_SEC_VAR_NO_INIT_16
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!"$_kw"!]VAR(ComM_NmLightTimerUType, COMM_VAR_NO_INIT) ComM_NmLightTimer;  /* PRQA S 0759, 1514, 1533 */  /* MD_CSL_Union, MD_CSL_ObjectOnlyAccessedOnce, MD_CSL_ObjectOnlyAccessedOnce */
#define COMM_STOP_SEC_VAR_NO_INIT_16
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!ENDIF!][!//

/**********************************************************************************************************************
  ComM_NmStartUpIndicated
**********************************************************************************************************************/
#define COMM_START_SEC_VAR_NOCACHE_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!"$_kw"!]volatile VAR(ComM_NmStartUpIndicatedType, COMM_VAR_NO_INIT) ComM_NmStartUpIndicated[1];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COMM_STOP_SEC_VAR_NOCACHE_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */

/**********************************************************************************************************************
  ComM_PostInitialized
**********************************************************************************************************************/
#define COMM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!"$_kw"!]VAR(ComM_PostInitializedType, COMM_VAR_NO_INIT) ComM_PostInitialized[1];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COMM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!IF "num:i($g_UserReqFullComSize) > 0"!]

/**********************************************************************************************************************
  ComM_UserReqFullCom
**********************************************************************************************************************/
#define COMM_START_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!"$_kw"!]VAR(ComM_UserReqFullComType, COMM_VAR_NO_INIT) ComM_UserReqFullCom[[!"$g_UserReqFullComSize"!]];  /* PRQA S 1514, 1533 */  /* MD_CSL_ObjectOnlyAccessedOnce */
#define COMM_STOP_SEC_VAR_NO_INIT_8
/*lint -save -esym(961, 19.1) */
#include "ComM_MemMap.h"  /* PRQA S 5087 */  /* MD_MSR_MemMap */
/*lint -restore */
[!ENDIF!][!//
[!ENDMACRO!]

[!ENDIF!][!//
[!ENDNOCODE!]