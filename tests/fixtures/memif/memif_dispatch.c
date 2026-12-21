/* Link the SIP's MemIf.c with generated MemIf_Cfg.c and deterministic driver doubles. */
#include <stdlib.h>
#include <stdio.h>
#include "MemIf.h"
#include "Fee_30_FlexNor.h"
#include "BoardApi.h"

#define CHECK(condition) do { \
    if (!(condition)) { \
        fprintf(stderr, "line %d: %s\n", __LINE__, #condition); \
        exit(1); \
    } \
} while (0)

static uint8 data[17] = {0x25, 0x42, 0x3f};
static MemIf_StatusType status[2] = {MEMIF_IDLE, MEMIF_IDLE};
static const MemIf_JobResultType result[2] = {MEMIF_JOB_PENDING, MEMIF_BLOCK_INVALID};
static unsigned calls, reports;
static uint8 lastSid, lastError;
static int lastDriver, lastService, modes[2], seen[2];

static void trace(int driver, int service)
{
    calls++;
    lastDriver = driver;
    lastService = service;
}

Std_ReturnType Det_ReportError(uint16 module, uint8 instance, uint8 sid, uint8 error)
{
    CHECK(module == 22 && instance == 0);
    reports++;
    lastSid = sid;
    lastError = error;
    return E_OK;
}

/* Fee takes a const write pointer. The Ea adapter takes a writable pointer. */
#define DRIVER(P, ID, QUAL) \
Std_ReturnType P##_Read(uint16 b, uint16 offset, uint8 *ptr, uint16 size) \
{ \
    trace(ID, MEMIF_SID_READ); \
    CHECK(b == 0xD0 && offset == 3 && ptr == data && size == 9); \
    return E_OK; \
} \
Std_ReturnType P##_Write(uint16 b, QUAL uint8 *ptr) \
{ \
    trace(ID, MEMIF_SID_WRITE); \
    CHECK(b == 0xB0 && ptr == data && ptr[1] == 0x42); \
    return E_NOT_OK; \
} \
Std_ReturnType P##_EraseImmediateBlock(uint16 b) \
{ \
    trace(ID, MEMIF_SID_ERASE); \
    CHECK(b == 12); \
    return E_OK; \
} \
Std_ReturnType P##_InvalidateBlock(uint16 b) \
{ \
    trace(ID, MEMIF_SID_INVALIDATE); \
    CHECK(b == 29); \
    return E_NOT_OK; \
} \
void P##_Cancel(void) { trace(ID, MEMIF_SID_CANCEL); } \
MemIf_StatusType P##_GetStatus(void) \
{ \
    trace(ID, MEMIF_SID_GET_STATUS); \
    seen[ID]++; \
    return status[ID]; \
} \
MemIf_JobResultType P##_GetJobResult(void) \
{ \
    trace(ID, MEMIF_SID_GET_JOB_RESULT); \
    return result[ID]; \
} \
void P##_SetMode(MemIf_ModeType mode) \
{ \
    trace(ID, MEMIF_SID_SETMODE); \
    CHECK(mode == MEMIF_MODE_FAST); \
    modes[ID]++; \
}

DRIVER(Fee_30_FlexNor, MEMIF_Fee_30_FlexNor, const)
#if MEMIF_NUMBER_OF_DEVICES == 2u
DRIVER(Board, MEMIF_Ea, )
#endif

static void dispatch(uint8 id)
{
    CHECK(MemIf_Read(id, 0xD0, 3, data, 9) == E_OK);
    CHECK(lastDriver == id && lastService == MEMIF_SID_READ);
    CHECK(MemIf_Write(id, 0xB0, data) == E_NOT_OK);
    CHECK(lastDriver == id && lastService == MEMIF_SID_WRITE);
    CHECK(MemIf_InvalidateBlock(id, 29) == E_NOT_OK);
    CHECK(lastDriver == id && lastService == MEMIF_SID_INVALIDATE);
    CHECK(MemIf_EraseImmediateBlock(id, 12) == E_OK);
    CHECK(lastDriver == id && lastService == MEMIF_SID_ERASE);
    MemIf_Cancel(id);
    CHECK(lastDriver == id && lastService == MEMIF_SID_CANCEL);
    CHECK(MemIf_GetJobResult(id) == result[id]);
    CHECK(lastDriver == id && lastService == MEMIF_SID_GET_JOB_RESULT);
    CHECK(MemIf_GetStatus(id) == MEMIF_IDLE);
    CHECK(lastDriver == id && lastService == MEMIF_SID_GET_STATUS);
}

static void broadcast(int count)
{
    static const MemIf_StatusType priority[] = {MEMIF_UNINIT, MEMIF_BUSY, MEMIF_BUSY_INTERNAL, MEMIF_IDLE};
    MemIf_SetMode(MEMIF_MODE_FAST);
    CHECK(modes[0] == 1 && modes[1] == count - 1);
    for (int a = 0; a < 4; a++) {
        for (int b = 0; b < (count == 2 ? 4 : 1); b++) {
            status[0] = priority[a];
            status[1] = priority[b];
            seen[0] = seen[1] = 0;
            CHECK(MemIf_GetStatus(MEMIF_BROADCAST_ID) == priority[(count == 1 || a < b) ? a : b]);
            CHECK(seen[0] == 1 && seen[1] == count - 1);
        }
    }
}

#if MEMIF_DEV_ERROR_DETECT == STD_ON
static void expect_report(uint8 sid, uint8 error)
{
#if MEMIF_DEV_ERROR_REPORT == STD_ON
    static unsigned expected;
    expected++;
    CHECK(reports == expected && lastSid == sid && lastError == error);
#else
    (void)sid;
    (void)error;
    CHECK(reports == 0);
#endif
}

static void invalid_requests(uint8 invalid)
{
    const unsigned before = calls;
    CHECK(MemIf_Read(invalid, 0xD0, 3, data, 9) == E_NOT_OK);
    expect_report(MEMIF_SID_READ, MEMIF_E_PARAM_DEVICE);
    CHECK(MemIf_Write(MEMIF_BROADCAST_ID, 0xB0, data) == E_NOT_OK);
    expect_report(MEMIF_SID_WRITE, MEMIF_E_PARAM_DEVICE);
    CHECK(MemIf_InvalidateBlock(invalid, 29) == E_NOT_OK);
    expect_report(MEMIF_SID_INVALIDATE, MEMIF_E_PARAM_DEVICE);
    CHECK(MemIf_EraseImmediateBlock(invalid, 12) == E_NOT_OK);
    expect_report(MEMIF_SID_ERASE, MEMIF_E_PARAM_DEVICE);
    MemIf_Cancel(invalid);
    expect_report(MEMIF_SID_CANCEL, MEMIF_E_PARAM_DEVICE);
    CHECK(MemIf_GetStatus(invalid) == MEMIF_UNINIT);
    expect_report(MEMIF_SID_GET_STATUS, MEMIF_E_PARAM_DEVICE);
    CHECK(MemIf_GetJobResult(invalid) == MEMIF_JOB_FAILED);
    expect_report(MEMIF_SID_GET_JOB_RESULT, MEMIF_E_PARAM_DEVICE);
#if MEMIF_VERSION_INFO_API == STD_ON
    MemIf_GetVersionInfo(NULL_PTR);
    expect_report(MEMIF_SID_VERSION_INFO, MEMIF_E_PARAM_POINTER);
#endif
    CHECK(calls == before);
}
#endif

int main(void)
{
    const uint8 count = MEMIF_NUMBER_OF_DEVICES;
    CHECK(MemIf_NumberOfDevices == count);
    CHECK(MEMIF_Fee_30_FlexNor == count - 1);
#if MEMIF_NUMBER_OF_DEVICES == 2u
    CHECK(MEMIF_Ea == 0);
#endif
    for (uint8 id = 0; id < count; id++) {
        dispatch(id);
    }
    broadcast(count);
#if MEMIF_VERSION_INFO_API == STD_ON
    Std_VersionInfoType version;
    MemIf_GetVersionInfo(&version);
    CHECK(version.vendorID == 30 && version.moduleID == 22);
    CHECK(version.sw_major_version == 4 && version.sw_minor_version == 0 && version.sw_patch_version == 1);
#endif
    CHECK(reports == 0);
#if MEMIF_DEV_ERROR_DETECT == STD_ON
    invalid_requests(count);
#endif
    printf("devices=%u reports=%u calls=%u\n", (unsigned)count, reports, calls);
    return 0;
}
