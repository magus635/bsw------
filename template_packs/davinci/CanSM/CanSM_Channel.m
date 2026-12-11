[!/* Read the attributes of the current CanSMManagerNetwork. */!][!//
[!VAR "chBorCnt" = "num:i(node:fallback(CanSMBorCounterL1ToL2, 5))"!][!//
[!VAR "chBorL1" = "num:i(ceiling(floor(round(number(node:fallback(CanSMBorTimeL1, 1)) * 1000000000) div 1000000) div $mainPeriodMs))"!][!//
[!VAR "chBorL2" = "num:i(ceiling(floor(round(number(node:fallback(CanSMBorTimeL2, 3)) * 1000000000) div 1000000) div $mainPeriodMs))"!][!//
[!VAR "chBorTx" = "num:i(ceiling(floor(round(number(node:fallback(CanSMBorTimeTxEnsured, 5)) * 1000000000) div 1000000) div $mainPeriodMs))"!][!//
[!VAR "chPoll" = "node:value(CanSMBorTxConfirmationPolling) = 'true'"!][!//
[!IF "not(node:refvalid(CanSMController/*[1]/CanSMControllerId) = 'true') or not(node:exists(node:ref(CanSMController/*[1]/CanSMControllerId)/CanIfCtrlId))"!][!//
[!ERROR "CanSMControllerId must resolve to a CanIf controller with CanIfCtrlId."!]
[!ENDIF!][!//
[!VAR "chCtrlId" = "num:i(node:value(node:ref(CanSMController/*[1]/CanSMControllerId)/CanIfCtrlId))"!][!//
[!IF "not(node:refvalid(CanSMComMNetworkHandleRef) = 'true') or not(node:exists(node:ref(CanSMComMNetworkHandleRef)/ComMChannelId))"!][!//
[!ERROR "CanSMComMNetworkHandleRef must resolve to a ComM channel with ComMChannelId."!]
[!ENDIF!][!//
[!VAR "chNetHandle" = "num:i(node:value(node:ref(CanSMComMNetworkHandleRef)/ComMChannelId))"!][!//
[!VAR "chHasTrcv" = "'false'"!][!//
[!VAR "chPn" = "'false'"!][!//
[!VAR "chTrcvId" = "num:i(255)"!][!//
[!IF "node:exists(CanSMTransceiverId)"!][!//
[!IF "not(node:refvalid(CanSMTransceiverId) = 'true') or not(node:exists(node:ref(CanSMTransceiverId)/CanIfTrcvId))"!][!//
[!ERROR "CanSMTransceiverId must resolve to a CanIf transceiver with CanIfTrcvId."!]
[!ENDIF!][!//
[!VAR "chHasTrcv" = "'true'"!][!//
[!IF "node:exists(node:ref(CanSMTransceiverId)/CanIfTrcvCanTrcvRef)"!][!//
[!IF "not(node:refvalid(node:ref(CanSMTransceiverId)/CanIfTrcvCanTrcvRef) = 'true')"!][!//
[!ERROR "CanIfTrcvCanTrcvRef must resolve to a CAN transceiver channel."!]
[!ENDIF!][!//
[!SELECT "node:ref(node:ref(CanSMTransceiverId)/CanIfTrcvCanTrcvRef)"!][!//
[!IF "node:value(CanTrcvChannelUsed) = 'false'"!][!VAR "chHasTrcv" = "'false'"!][!ENDIF!][!//
[!IF "node:value(CanTrcvHwPnSupport) = 'true'"!][!VAR "chPn" = "'true'"!][!ENDIF!][!//
[!ENDSELECT!][!//
[!ENDIF!][!//
[!IF "$chHasTrcv = 'true'"!][!VAR "chTrcvId" = "num:i(node:value(node:ref(CanSMTransceiverId)/CanIfTrcvId))"!][!ENDIF!][!//
[!ENDIF!][!//
[!VAR "chTrcvInactive" = "$chPn = 'true' or $chHasTrcv = 'false'"!][!//
