/*
 * J613 AVHD resource selection (see include/apple_input_avhd_start.h).
 *
 * The first AppleMtpInput (EXP-054+) refused to start with Code 10 /
 * 0xC0000182 before it ever read the AVHD MAGIC register, i.e. in its
 * resource check, which demanded exactly one CmResourceTypeMemory whose raw
 * start was the IPA, exactly one interrupt, and identical raw/translated
 * types and counts. This version accepts any assignment in which one memory
 * range can be the page and records every descriptor so the next failure,
 * if any, names itself.
 */
#include "apple_input_avhd.h"
#include "apple_input_avhd_start.h"

static BOOLEAN AiAvhdIsMemoryType(UCHAR Type)
{
    return Type == CmResourceTypeMemory || Type == CmResourceTypeMemoryLarge;
}

BOOLEAN AiAvhdDecodeMemory(const CM_PARTIAL_RESOURCE_DESCRIPTOR *Descriptor,
                           ULONGLONG *Start, ULONGLONG *Length)
{
    *Start = 0;
    *Length = 0;
    if (!Descriptor)
        return FALSE;
    if (Descriptor->Type == CmResourceTypeMemory) {
        *Start = (ULONGLONG)Descriptor->u.Memory.Start.QuadPart;
        *Length = Descriptor->u.Memory.Length;
        return TRUE;
    }
    if (Descriptor->Type != CmResourceTypeMemoryLarge)
        return FALSE;
    /* Same decoding as RtlCmDecodeMemIoResource (wdm.h). */
    *Start = (ULONGLONG)Descriptor->u.Memory40.Start.QuadPart;
    switch (Descriptor->Flags & (CM_RESOURCE_MEMORY_LARGE_40 |
                                 CM_RESOURCE_MEMORY_LARGE_48 |
                                 CM_RESOURCE_MEMORY_LARGE_64)) {
    case CM_RESOURCE_MEMORY_LARGE_40:
        *Length = (ULONGLONG)Descriptor->u.Memory40.Length40 << 8;
        return TRUE;
    case CM_RESOURCE_MEMORY_LARGE_48:
        *Length = (ULONGLONG)Descriptor->u.Memory48.Length48 << 16;
        return TRUE;
    case CM_RESOURCE_MEMORY_LARGE_64:
        *Length = (ULONGLONG)Descriptor->u.Memory64.Length64 << 32;
        return TRUE;
    default:
        return FALSE;
    }
}

/* Does [Start, Start + Length) contain the whole AVHD page? */
static BOOLEAN AiAvhdCovers(ULONGLONG Start, ULONGLONG Length)
{
    const ULONGLONG ipa = (ULONGLONG)AI_AVHD_IPA;

    return Start <= ipa && Length >= AI_AVHD_SIZE &&
           ipa - Start <= Length - AI_AVHD_SIZE;
}

static VOID AiAvhdRecordSlot(AI_AVHD_RESOURCE_SLOT *Slot,
                             const CM_PARTIAL_RESOURCE_DESCRIPTOR *Descriptor)
{
    ULONGLONG start;
    ULONGLONG length;

    RtlZeroMemory(Slot, sizeof(*Slot));
    if (!Descriptor)
        return;
    Slot->Type = Descriptor->Type;
    Slot->ShareDisposition = Descriptor->ShareDisposition;
    Slot->Flags = Descriptor->Flags;
    if (AiAvhdDecodeMemory(Descriptor, &start, &length)) {
        Slot->Start = start;
        Slot->Length = length;
    } else if (Descriptor->Type == CmResourceTypeInterrupt) {
        Slot->Start = Descriptor->u.Interrupt.Vector;
        Slot->Length = Descriptor->u.Interrupt.Level;
    } else {
        Slot->Start = (ULONGLONG)Descriptor->u.DevicePrivate.Data[0] |
                      ((ULONGLONG)Descriptor->u.DevicePrivate.Data[1] << 32);
        Slot->Length = Descriptor->u.DevicePrivate.Data[2];
    }
}

NTSTATUS AiAvhdParseResources(WDFCMRESLIST Raw, WDFCMRESLIST Translated,
                              PAI_AVHD_START_RECORD Record)
{
    ULONG raw_count = Raw ? WdfCmResourceListGetCount(Raw) : 0;
    ULONG translated_count = Translated ? WdfCmResourceListGetCount(Translated) : 0;
    ULONG sole_memory = AI_AVHD_START_NONE;
    BOOLEAN too_small = FALSE;

    RtlZeroMemory(Record, sizeof(*Record));
    Record->Reason = AI_AVHD_START_IN_PROGRESS;
    Record->RawCount = raw_count;
    Record->TranslatedCount = translated_count;
    Record->MemoryIndex = AI_AVHD_START_NONE;
    Record->InterruptIndex = AI_AVHD_START_NONE;
    if (raw_count != translated_count)
        Record->Flags |= AI_AVHD_START_FLAG_COUNT_MISMATCH;
    if (translated_count > AI_AVHD_START_SLOTS || raw_count > AI_AVHD_START_SLOTS)
        Record->Flags |= AI_AVHD_START_FLAG_MORE_THAN_SLOTS;

    for (ULONG index = 0; index < raw_count && index < AI_AVHD_START_SLOTS; index++)
        AiAvhdRecordSlot(&Record->Raw[index],
                         WdfCmResourceListGetDescriptor(Raw, index));

    for (ULONG index = 0; index < translated_count; index++) {
        PCM_PARTIAL_RESOURCE_DESCRIPTOR translated =
            WdfCmResourceListGetDescriptor(Translated, index);
        PCM_PARTIAL_RESOURCE_DESCRIPTOR raw = index < raw_count ?
            WdfCmResourceListGetDescriptor(Raw, index) : NULL;
        ULONGLONG t_start = 0, t_length = 0, r_start = 0, r_length = 0, map;

        if (!translated)
            continue;
        if (index < AI_AVHD_START_SLOTS)
            AiAvhdRecordSlot(&Record->Translated[index], translated);
        if (raw && raw->Type != translated->Type &&
            !(AiAvhdIsMemoryType(raw->Type) && AiAvhdIsMemoryType(translated->Type)))
            Record->Flags |= AI_AVHD_START_FLAG_TYPE_MISMATCH;

        if (AiAvhdDecodeMemory(translated, &t_start, &t_length)) {
            if (Record->MemoryCount++ == 0)
                sole_memory = index;
            if (Record->MemoryIndex != AI_AVHD_START_NONE)
                continue;
            map = 0;
            if (raw && AiAvhdDecodeMemory(raw, &r_start, &r_length) &&
                AiAvhdCovers(r_start, r_length)) {
                /* Bus-relative range holds the IPA: same offset in the translated one. */
                ULONGLONG offset = (ULONGLONG)AI_AVHD_IPA - r_start;
                if (t_length < AI_AVHD_SIZE || offset > t_length - AI_AVHD_SIZE) {
                    too_small = TRUE;
                    continue;
                }
                map = t_start + offset;
            } else if (AiAvhdCovers(t_start, t_length)) {
                map = (ULONGLONG)AI_AVHD_IPA;
                Record->Flags |= AI_AVHD_START_FLAG_MATCH_TRANSLATED;
            } else {
                if (t_length < AI_AVHD_SIZE)
                    too_small = TRUE;
                continue;
            }
            Record->MemoryIndex = index;
            Record->MappedAddress = map;
            Record->MappedLength = AI_AVHD_SIZE;
            if (translated->Type == CmResourceTypeMemoryLarge)
                Record->Flags |= AI_AVHD_START_FLAG_MEMORY_LARGE;
        } else if (translated->Type == CmResourceTypeInterrupt) {
            if (Record->InterruptCount++ != 0) {
                Record->Flags |= AI_AVHD_START_FLAG_EXTRA_INTERRUPTS;
                continue;
            }
            /* KMDF hands the first interrupt resource to our one WDFINTERRUPT. */
            Record->InterruptIndex = index;
            Record->InterruptVector = translated->u.Interrupt.Vector;
            if (translated->Flags & CM_RESOURCE_INTERRUPT_MESSAGE)
                Record->Flags |= AI_AVHD_START_FLAG_MESSAGE_INTERRUPT;
        } else {
            Record->Flags |= AI_AVHD_START_FLAG_OTHER_DESCRIPTORS;
        }
    }

    if (Record->MemoryCount > 1)
        Record->Flags |= AI_AVHD_START_FLAG_EXTRA_MEMORY;
    if (Record->InterruptCount == 0)
        Record->Flags |= AI_AVHD_START_FLAG_NO_INTERRUPT;

    if (Record->MemoryIndex == AI_AVHD_START_NONE && Record->MemoryCount == 1) {
        /*
         * One memory range, not at the IPA: it is still the range firmware
         * gave this device. Map it and let MAGIC/VERSION decide.
         */
        PCM_PARTIAL_RESOURCE_DESCRIPTOR translated =
            WdfCmResourceListGetDescriptor(Translated, sole_memory);
        ULONGLONG t_start = 0, t_length = 0;

        if (AiAvhdDecodeMemory(translated, &t_start, &t_length) &&
            t_length >= AI_AVHD_SIZE) {
            Record->MemoryIndex = sole_memory;
            Record->MappedAddress = t_start;
            Record->MappedLength = AI_AVHD_SIZE;
            Record->Flags |= AI_AVHD_START_FLAG_MATCH_FALLBACK;
            if (translated->Type == CmResourceTypeMemoryLarge)
                Record->Flags |= AI_AVHD_START_FLAG_MEMORY_LARGE;
        } else {
            too_small = TRUE;
        }
    }

    if (Record->MemoryIndex != AI_AVHD_START_NONE) {
        Record->Reason = AI_AVHD_START_OK;
        Record->Status = STATUS_SUCCESS;
        return STATUS_SUCCESS;
    }
    if (translated_count == 0)
        Record->Reason = AI_AVHD_START_NO_RESOURCES;
    else if (Record->MemoryCount == 0)
        Record->Reason = AI_AVHD_START_NO_MEMORY;
    else if (too_small)
        Record->Reason = AI_AVHD_START_MEMORY_TOO_SMALL;
    else
        Record->Reason = AI_AVHD_START_MEMORY_NOT_AVHD;
    Record->Status = STATUS_DEVICE_CONFIGURATION_ERROR;
    return STATUS_DEVICE_CONFIGURATION_ERROR;
}
