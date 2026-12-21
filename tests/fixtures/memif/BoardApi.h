#ifndef TEST_BOARD_API_H
#define TEST_BOARD_API_H
#include "MemIf.h"
Std_ReturnType Board_Read(uint16, uint16, uint8 *, uint16);
Std_ReturnType Board_Write(uint16, uint8 *);
Std_ReturnType Board_EraseImmediateBlock(uint16);
Std_ReturnType Board_InvalidateBlock(uint16);
void Board_Cancel(void);
MemIf_StatusType Board_GetStatus(void);
MemIf_JobResultType Board_GetJobResult(void);
void Board_SetMode(MemIf_ModeType);
#endif
