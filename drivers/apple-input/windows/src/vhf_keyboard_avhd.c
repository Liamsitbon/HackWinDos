/*
 * J613 keyboard VHF device (AppleMtpInput). Same as vhf_keyboard.c plus the
 * LED output report: Windows' keyboard class driver writes output report 1
 * (Num/Caps/Scroll/Compose/Kana LEDs) when a lock key toggles; VHF hands it
 * to EvtVhfAsyncOperationWriteReport, which forwards the byte to m1n1
 * (AVHD KBD_LEDS). m1n1 sends the Caps Lock bit to the MTP keyboard as an HID
 * output report, like Linux hid-input's LED worker through dockchannel-hid
 * (dchid_raw_request -> dchid_set_report: HID_OUTPUT_REPORT, REQ_SET_REPORT).
 */
#include "apple_input_device.h"
#include "apple_input_avhd.h"

NTSTATUS AiKeyboardVhfStart(PAI_DEVICE_CONTEXT Context)
{
    const struct ai_descriptor_slot *descriptor;
    VHF_CONFIG config;
    VHFHANDLE handle = NULL;
    NTSTATUS status;

    PAGED_CODE();
    if (!Context || !Context->Device)
        return STATUS_INVALID_PARAMETER;
    descriptor = ai_descriptor_store_get(&Context->Descriptors, 1);
    if (!descriptor || !Context->KeyboardInputContract.valid)
        return STATUS_DEVICE_NOT_READY;
    if (Context->KeyboardVhf)
        return STATUS_SUCCESS;

    VHF_CONFIG_INIT(&config,
        WdfDeviceWdmGetDeviceObject(Context->Device),
        descriptor->length, (PUCHAR)descriptor->bytes);
    config.VhfClientContext = Context;
    config.EvtVhfAsyncOperationWriteReport = AiKeyboardVhfWriteReport;
    status = VhfCreate(&config, &handle);
    if (!NT_SUCCESS(status))
        return status;
    status = VhfStart(handle);
    if (!NT_SUCCESS(status)) {
        VhfDelete(handle, TRUE);
        return status;
    }
    Context->KeyboardVhf = handle;
    return STATUS_SUCCESS;
}

/* Output report 1: [report id, LED bits]; other output reports are not ours. */
VOID AiKeyboardVhfWriteReport(
    PVOID VhfClientContext,
    VHFOPERATIONHANDLE VhfOperationHandle,
    PVOID VhfOperationContext,
    PHID_XFER_PACKET HidTransferPacket)
{
    PAI_DEVICE_CONTEXT Context = (PAI_DEVICE_CONTEXT)VhfClientContext;
    NTSTATUS status = STATUS_INVALID_PARAMETER;
    const UCHAR *data;
    ULONG length;

    UNREFERENCED_PARAMETER(VhfOperationContext);
    if (!Context || !HidTransferPacket || !HidTransferPacket->reportBuffer ||
        HidTransferPacket->reportBufferLen == 0u)
        goto Complete;
    if (HidTransferPacket->reportId != AI_AVHD_KBD_LED_REPORT_ID) {
        status = STATUS_NOT_SUPPORTED;
        goto Complete;
    }
    data = HidTransferPacket->reportBuffer;
    length = HidTransferPacket->reportBufferLen;
    /* The buffer starts with the report ID when the descriptor uses IDs. */
    if (length >= 2u && data[0] == AI_AVHD_KBD_LED_REPORT_ID) {
        data++;
        length--;
    }
    if (length < 1u)
        goto Complete;
    AiAvhdWriteKeyboardLeds(Context, (UCHAR)(data[0] & AI_AVHD_KBD_LED_MASK));
    status = STATUS_SUCCESS;

Complete:
    (VOID)VhfAsyncOperationComplete(VhfOperationHandle, status);
}

NTSTATUS AiKeyboardVhfSubmit(PAI_DEVICE_CONTEXT Context,
                             const UCHAR *Report, SIZE_T Length)
{
    HID_XFER_PACKET packet;
    uint8_t report_id;

    if (!Context || !Context->KeyboardVhf)
        return STATUS_DEVICE_NOT_READY;
    if (!ai_hid_input_report_valid(&Context->KeyboardInputContract,
                                   Report, Length, &report_id))
        return STATUS_INVALID_BUFFER_SIZE;
    RtlZeroMemory(&packet, sizeof(packet));
    packet.reportBuffer = (PUCHAR)Report;
    packet.reportBufferLen = (ULONG)Length;
    packet.reportId = report_id;
    return VhfReadReportSubmit(Context->KeyboardVhf, &packet);
}

VOID AiKeyboardVhfStop(PAI_DEVICE_CONTEXT Context)
{
    VHFHANDLE handle;

    PAGED_CODE();
    if (!Context)
        return;
    handle = Context->KeyboardVhf;
    Context->KeyboardVhf = NULL;
    if (handle)
        VhfDelete(handle, TRUE);
}
