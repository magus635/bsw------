[!/* GenTime rounds to nanoseconds and truncates to milliseconds. CanSMHelper
     then rounds the millisecond duration up to a whole main-function cycle. */!][!//
[!VAR "mainPeriodMs" = "floor(round(number(node:fallback(CanSMGeneral/CanSMMainFunctionTimePeriod, 0.01)) * 1000000000) div 1000000)"!][!//
[!IF "not($mainPeriodMs >= 1)"!][!ERROR "CanSMMainFunctionTimePeriod must be at least one millisecond."!][!ENDIF!][!//
[!VAR "repMax" = "num:i(node:fallback(CanSMConfiguration/CanSMModeRequestRepetitionMax, 10))"!][!//
[!VAR "repTimeTicks" = "num:i(ceiling(floor(round(number(node:fallback(CanSMConfiguration/CanSMModeRequestRepetitionTime, 0.1)) * 1000000000) div 1000000) div $mainPeriodMs))"!][!//
[!VAR "effChannels" = "num:i(count(CanSMConfiguration/CanSMManagerNetwork/*))"!][!//
[!IF "$effChannels < 1"!][!VAR "effChannels" = "num:i(1)"!][!ENDIF!][!//
[!VAR "anyTrcv" = "'false'"!][!//
[!VAR "anyPolling" = "'false'"!][!//
[!VAR "anyPn" = "'false'"!][!//
[!VAR "allPn" = "'true'"!][!//
[!VAR "anyTrcvInactive" = "'false'"!][!//
[!VAR "allTrcvInactive" = "'true'"!][!//
[!VAR "pnWakeupFilter" = "node:value(as:modconf('CanIf')[1]/CanIfPublicCfg/CanIfPnWakeupTxPduFilterSupport) = 'true'"!][!//
[!VAR "singleBorCnt" = "num:i(5)"!][!//
[!VAR "singleBorL1" = "num:i(ceiling(1000 div $mainPeriodMs))"!][!//
[!VAR "singleBorL2" = "num:i(ceiling(3000 div $mainPeriodMs))"!][!//
[!VAR "singleBorTx" = "num:i(ceiling(5000 div $mainPeriodMs))"!][!//
[!VAR "singleCtrlId" = "num:i(0)"!][!//
[!VAR "singleNetHandle" = "num:i(0)"!][!//
[!VAR "singleTrcvId" = "num:i(255)"!][!//
[!VAR "singleHasTrcv" = "'false'"!][!//
[!VAR "singlePolling" = "'false'"!][!//
[!VAR "maxBorL1" = "num:i(0)"!][!//
[!VAR "maxBorL2" = "num:i(0)"!][!//
[!VAR "maxBorTx" = "num:i(0)"!][!//
[!VAR "chIdx" = "num:i(0)"!][!//
[!LOOP "CanSMConfiguration/CanSMManagerNetwork/*"!][!//
[!INCLUDE "CanSM_Channel.m"!][!//
[!IF "$chHasTrcv = 'true'"!][!VAR "anyTrcv" = "'true'"!][!ENDIF!][!//
[!IF "$chPoll = 'true'"!][!VAR "anyPolling" = "'true'"!][!ENDIF!][!//
[!IF "$chPn = 'true'"!][!VAR "anyPn" = "'true'"!][!ELSE!][!VAR "allPn" = "'false'"!][!ENDIF!][!//
[!IF "$chTrcvInactive = 'true'"!][!VAR "anyTrcvInactive" = "'true'"!][!ELSE!][!VAR "allTrcvInactive" = "'false'"!][!ENDIF!][!//
[!IF "$chBorL1 > $maxBorL1"!][!VAR "maxBorL1" = "$chBorL1"!][!ENDIF!][!//
[!IF "$chBorL2 > $maxBorL2"!][!VAR "maxBorL2" = "$chBorL2"!][!ENDIF!][!//
[!IF "$chBorTx > $maxBorTx"!][!VAR "maxBorTx" = "$chBorTx"!][!ENDIF!][!//
[!IF "$chIdx = 0"!][!//
[!VAR "singleBorCnt" = "$chBorCnt"!][!//
[!VAR "singleBorL1" = "$chBorL1"!][!//
[!VAR "singleBorL2" = "$chBorL2"!][!//
[!VAR "singleBorTx" = "$chBorTx"!][!//
[!VAR "singleCtrlId" = "$chCtrlId"!][!//
[!VAR "singleNetHandle" = "$chNetHandle"!][!//
[!VAR "singleTrcvId" = "$chTrcvId"!][!//
[!VAR "singleHasTrcv" = "$chHasTrcv"!][!//
[!VAR "singlePolling" = "$chPoll"!][!//
[!ENDIF!][!//
[!VAR "chIdx" = "num:i($chIdx + 1)"!][!//
[!ENDLOOP!][!//
[!IF "$chIdx = 0"!][!//
[!VAR "maxBorL1" = "$singleBorL1"!][!//
[!VAR "maxBorL2" = "$singleBorL2"!][!//
[!VAR "maxBorTx" = "$singleBorTx"!][!//
[!ENDIF!][!//
[!IF "$maxBorL1 > 65535 or $maxBorL2 > 65535 or $maxBorTx > 65535 or $repTimeTicks > 65535"!][!//
[!ERROR "CanSM timer values must fit in 16-bit main-function cycles."!]
[!ENDIF!][!//
