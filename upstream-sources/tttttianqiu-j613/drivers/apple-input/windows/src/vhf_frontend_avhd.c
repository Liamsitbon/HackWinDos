/*
 * J613 VHF frontend (AppleMtpInput). Differences from vhf_frontend.c (J313):
 *
 * - The VHF devices live as long as the WDF device: created by the readiness
 *   poll (AiVhfFrontendPublish), deleted only from the device's
 *   EvtCleanupCallback (AiVhfFrontendStop). VhfDelete(Wait = TRUE) inside
 *   D0Exit could hang a power transition, because it waits for the VHF child
 *   devnode to be removed while the parent's PnP/power transition is in
 *   progress; Microsoft's VhfDelete page recommends deleting from the
 *   cleanup callback that matches where VhfCreate was called.
 * - Dx only quiesces: every key, contact and button is reported up
 *   (AiVhfFrontendQuiesce) so nothing stays held while the device sleeps.
 * - A failed VhfCreate/VhfStart is retried with exponential back-off and given
 *   up after AI_AVHD_VHF_MAX_ATTEMPTS until the next D0 entry, instead of
 *   every 100 ms forever (apple_input_avhd.h).
 */
#include "apple_input_device.h"
#include "apple_input_avhd.h"

static VOID AiVhfFailure(ULONG *Failures, ULONGLONG *RetryMs,
                         BOOLEAN *GaveUp, ULONGLONG NowMs)
{
    (*Failures)++;
    if (*Failures >= AI_AVHD_VHF_MAX_ATTEMPTS)
        *GaveUp = TRUE;
    else
        *RetryMs = NowMs + AiAvhdVhfBackoffMs(*Failures);
}

NTSTATUS AiVhfFrontendPublish(PAI_DEVICE_CONTEXT Context, ULONGLONG NowMs)
{
    NTSTATUS keyboard_status = STATUS_SUCCESS;
    NTSTATUS trackpad_status;

    PAGED_CODE();
    if (!Context || !Context->FrontendLock)
        return STATUS_INVALID_PARAMETER;
    if (Context->TransportOnly ||
        (!Context->PublishKeyboard && !Context->PublishTrackpad))
        return STATUS_SUCCESS;

    WdfWaitLockAcquire(Context->FrontendLock, NULL);
    if (Context->PublishKeyboard && !Context->KeyboardPublicationFailed &&
        Context->KeyboardVhfState != AiVhfRunning &&
        Context->KeyboardVhfState != AiVhfStopping &&
        NowMs >= Context->KeyboardVhfRetryMs) {
        Context->KeyboardVhfState = AiVhfDescriptorsReady;
        if (!Context->Descriptors.keyboard.valid ||
            !Context->KeyboardInputContract.valid) {
            keyboard_status = STATUS_DEVICE_NOT_READY;
        } else {
            Context->KeyboardVhfState = AiVhfStarting;
            keyboard_status = AiKeyboardVhfStart(Context);
            if (NT_SUCCESS(keyboard_status)) {
                Context->KeyboardVhfState = AiVhfRunning;
                Context->KeyboardVhfFailures = 0;
            } else {
                Context->KeyboardVhfState = AiVhfDescriptorsReady;
                AiVhfFailure(&Context->KeyboardVhfFailures,
                             &Context->KeyboardVhfRetryMs,
                             &Context->KeyboardPublicationFailed, NowMs);
                InterlockedIncrement64((volatile LONG64 *)&
                    Context->Diagnostics.KeyboardVhfStartFailureCount);
            }
            Context->Diagnostics.KeyboardVhfLastStatus = keyboard_status;
        }
    }

    if (Context->PublishTrackpad && !Context->TrackpadPublicationFailed &&
        Context->TrackpadVhfState != AiVhfRunning &&
        Context->TrackpadVhfState != AiVhfStopping &&
        Context->TrackpadInit.phase == AI_TRACKPAD_INIT_READY &&
        NowMs >= Context->TrackpadVhfRetryMs) {
        Context->TrackpadVhfState = AiVhfStarting;
        trackpad_status = AiTrackpadVhfStart(Context);
        Context->Diagnostics.TrackpadVhfLastStatus = trackpad_status;
        if (NT_SUCCESS(trackpad_status)) {
            Context->TrackpadVhfState = AiVhfRunning;
            Context->TrackpadVhfFailures = 0;
        } else {
            Context->TrackpadVhfState = AiVhfDescriptorsReady;
            AiVhfFailure(&Context->TrackpadVhfFailures,
                         &Context->TrackpadVhfRetryMs,
                         &Context->TrackpadPublicationFailed, NowMs);
            InterlockedIncrement64((volatile LONG64 *)&
                Context->Diagnostics.TrackpadVhfStartFailureCount);
        }
    }
    WdfWaitLockRelease(Context->FrontendLock);
    return keyboard_status;
}

NTSTATUS AiVhfFrontendSubmitKeyboard(PAI_DEVICE_CONTEXT Context,
                                     const UCHAR *Report, SIZE_T Length)
{
    NTSTATUS status;

    if (!Context || !Context->FrontendLock)
        return STATUS_INVALID_PARAMETER;
    WdfWaitLockAcquire(Context->FrontendLock, NULL);
    if (!Context->PublishKeyboard ||
        Context->KeyboardVhfState != AiVhfRunning)
        status = STATUS_DEVICE_NOT_READY;
    else
        status = AiKeyboardVhfSubmit(Context, Report, Length);
    WdfWaitLockRelease(Context->FrontendLock);
    return status;
}

NTSTATUS AiVhfFrontendSubmitTrackpad(PAI_DEVICE_CONTEXT Context,
                                     const UCHAR *Report, SIZE_T Length)
{
    NTSTATUS status;

    if (!Context || !Context->FrontendLock)
        return STATUS_INVALID_PARAMETER;
    WdfWaitLockAcquire(Context->FrontendLock, NULL);
    if (!Context->PublishTrackpad ||
        Context->TrackpadVhfState != AiVhfRunning)
        status = STATUS_DEVICE_NOT_READY;
    else
        status = AiTrackpadVhfSubmit(Context, Report, Length);
    WdfWaitLockRelease(Context->FrontendLock);
    return status;
}

/*
 * All keys up: one all-zero report per keyboard input report ID (report 1
 * keys and modifiers, report 2 consumer/media in m1n1's guest descriptor).
 */
static VOID AiKeyboardQuiesce(PAI_DEVICE_CONTEXT Context)
{
    static UCHAR neutral[64];
    const struct ai_hid_input_contract *contract =
        &Context->KeyboardInputContract;
    ULONG id;

    if (!contract->valid)
        return;
    for (id = 0; id < AI_HID_REPORT_ID_CAPACITY; id++) {
        USHORT bytes = contract->bytes_by_id[id];

        if (!bytes || bytes > sizeof(neutral))
            continue;
        if (!contract->uses_report_ids && id != 0u)
            continue;
        RtlZeroMemory(neutral, sizeof(neutral));
        if (contract->uses_report_ids)
            neutral[0] = (UCHAR)id;
        (VOID)AiVhfFrontendSubmitKeyboard(Context, neutral, bytes);
    }
}

VOID AiVhfFrontendQuiesce(PAI_DEVICE_CONTEXT Context)
{
    PAGED_CODE();
    if (!Context || !Context->FrontendLock)
        return;
    AiTrackpadPipelineQuiesce(Context);
    if (Context->PublishKeyboard && !Context->TransportOnly &&
        Context->KeyboardVhfState == AiVhfRunning)
        AiKeyboardQuiesce(Context);
}

/*
 * Device cleanup only (AiAvhdEvtDeviceCleanup): delete both VHF devices.
 *
 * No FrontendLock (or any other WDF object) here: the wait locks, the timer
 * and the interrupt are children of the WDFDEVICE, and the framework deletes
 * child objects, child cleanup callbacks first, before it calls the parent's
 * EvtCleanupCallback (Microsoft, EVT_WDF_OBJECT_CONTEXT_CLEANUP remarks and
 * "Framework Object Life Cycle"), so a child handle is not valid in this
 * callback. Nothing else can touch the VHF state by now: ReleaseHardware
 * stopped the transport, the timer and the interrupt work item were deleted
 * with their parent, and the VHF callbacks never use FrontendLock.
 */
VOID AiVhfFrontendStop(PAI_DEVICE_CONTEXT Context)
{
    PAGED_CODE();
    if (!Context)
        return;
    if (Context->TrackpadVhfState != AiVhfAbsent) {
        Context->TrackpadVhfState = AiVhfStopping;
        AiTrackpadVhfStop(Context);
        Context->TrackpadVhfState = AiVhfAbsent;
    }
    if (Context->KeyboardVhfState != AiVhfAbsent) {
        Context->KeyboardVhfState = AiVhfStopping;
        AiKeyboardVhfStop(Context);
        Context->KeyboardVhfState = AiVhfAbsent;
    }
}
