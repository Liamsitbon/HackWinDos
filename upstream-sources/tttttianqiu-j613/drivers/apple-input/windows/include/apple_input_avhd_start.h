#pragma once
/*
 * J613 AppleMtpInput start path: what Windows handed the driver and why a
 * start failed, kept without a debugger.
 *
 * AiAvhdParseResources() (src/avhd_resources.c) is pure: it only reads the
 * WDF resource lists and fills an AI_AVHD_START_RECORD. device_avhd.c maps the
 * page, checks MAGIC/VERSION and writes the record to the registry (values
 * "Avhd*" under the devnode's Device Parameters key and under
 * Services\AppleMtpInput\Parameters), where tools/j613/autoinstall/
 * j613-input-state.cmd prints it.
 */
#include "apple_input_device.h"

#define AI_AVHD_START_SLOTS 8u
#define AI_AVHD_START_NONE  0xffffffffu

/* AvhdStartReason. Keep the numbers stable: the diag scripts decode them. */
enum ai_avhd_start_reason {
    AI_AVHD_START_OK = 0,
    AI_AVHD_START_NO_RESOURCES = 1,     /* empty translated resource list */
    AI_AVHD_START_NO_MEMORY = 2,        /* no memory descriptor at all */
    AI_AVHD_START_MEMORY_NOT_AVHD = 3,  /* several memory ranges, none is the AVHD page */
    AI_AVHD_START_MEMORY_TOO_SMALL = 4, /* the range is shorter than one AVHD page */
    AI_AVHD_START_MAP_FAILED = 5,       /* MmMapIoSpaceEx returned NULL */
    AI_AVHD_START_BAD_MAGIC = 6,        /* page is not m1n1's AVHD device */
    AI_AVHD_START_BAD_VERSION = 7,
    AI_AVHD_START_IN_PROGRESS = 8,      /* PrepareHardware entered, did not finish */
};

/* AvhdStartFlags: what was tolerated on the way. */
#define AI_AVHD_START_FLAG_COUNT_MISMATCH     0x0001u /* raw and translated counts differ */
#define AI_AVHD_START_FLAG_TYPE_MISMATCH      0x0002u /* raw/translated pair of different kinds */
#define AI_AVHD_START_FLAG_MEMORY_LARGE       0x0004u /* page came as CmResourceTypeMemoryLarge */
#define AI_AVHD_START_FLAG_MATCH_TRANSLATED   0x0008u /* only the translated range named the IPA */
#define AI_AVHD_START_FLAG_MATCH_FALLBACK     0x0010u /* sole memory range at another address */
#define AI_AVHD_START_FLAG_NO_INTERRUPT       0x0020u /* no interrupt: transport polls */
#define AI_AVHD_START_FLAG_EXTRA_INTERRUPTS   0x0040u
#define AI_AVHD_START_FLAG_EXTRA_MEMORY       0x0080u
#define AI_AVHD_START_FLAG_MESSAGE_INTERRUPT  0x0100u
#define AI_AVHD_START_FLAG_OTHER_DESCRIPTORS  0x0200u
#define AI_AVHD_START_FLAG_MORE_THAN_SLOTS    0x0400u

/*
 * One descriptor as the driver saw it. Memory: decoded start/length (also for
 * CmResourceTypeMemoryLarge). Interrupt: Start = Vector, Length = Level.
 * Anything else: Start/Length = DevicePrivate.Data[0..1] / Data[2].
 */
typedef struct _AI_AVHD_RESOURCE_SLOT {
    UCHAR Type;
    UCHAR ShareDisposition;
    USHORT Flags;
    ULONGLONG Start;
    ULONGLONG Length;
} AI_AVHD_RESOURCE_SLOT;

typedef struct _AI_AVHD_START_RECORD {
    ULONG Reason;
    NTSTATUS Status;
    ULONG Flags;
    ULONG RawCount;
    ULONG TranslatedCount;
    ULONG MemoryCount;
    ULONG InterruptCount;
    ULONG MemoryIndex;      /* translated index of the page, or AI_AVHD_START_NONE */
    ULONG InterruptIndex;   /* translated index of the interrupt, or AI_AVHD_START_NONE */
    ULONG Magic;
    ULONG Version;
    ULONG MappedLength;
    ULONGLONG MappedAddress; /* translated physical address that was / would be mapped */
    ULONG InterruptVector;
    AI_AVHD_RESOURCE_SLOT Raw[AI_AVHD_START_SLOTS];
    AI_AVHD_RESOURCE_SLOT Translated[AI_AVHD_START_SLOTS];
} AI_AVHD_START_RECORD, *PAI_AVHD_START_RECORD;

/*
 * Pick the AVHD page and the interrupt from what Windows assigned. Accepts:
 * the page inside a larger range (raw or translated start below the IPA),
 * CmResourceTypeMemoryLarge, unrelated extra descriptors, mismatched list
 * counts, and no interrupt at all (then the transport polls). Refuses only
 * when no memory range can be the page. MAGIC/VERSION stay the authority on
 * whether the page is m1n1's (device_avhd.c).
 */
NTSTATUS AiAvhdParseResources(WDFCMRESLIST Raw, WDFCMRESLIST Translated,
                              PAI_AVHD_START_RECORD Record);
BOOLEAN AiAvhdDecodeMemory(const CM_PARTIAL_RESOURCE_DESCRIPTOR *Descriptor,
                           ULONGLONG *Start, ULONGLONG *Length);
