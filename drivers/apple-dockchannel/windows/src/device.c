/* SPDX-License-Identifier: MIT
 * Device initialization, hardware prepare/release, and interrupt handlers for DockChannel.
 */
#include "dockchannel_windows.h"

static uint32_t DcRead32(void *context, uint32_t offset)
{
    PDC_DEVICE_CONTEXT dc = (PDC_DEVICE_CONTEXT)context;
    if (!dc || !dc->BaseAddress || offset + sizeof(uint32_t) > dc->MemoryLength)
        return 0;
    return READ_REGISTER_NOFENCE_ULONG((PULONG)(dc->BaseAddress + offset));
}

static void DcWrite32(void *context, uint32_t offset, uint32_t value)
{
    PDC_DEVICE_CONTEXT dc = (PDC_DEVICE_CONTEXT)context;
    if (!dc || !dc->BaseAddress || offset + sizeof(uint32_t) > dc->MemoryLength)
        return;
    WRITE_REGISTER_NOFENCE_ULONG((PULONG)(dc->BaseAddress + offset), value);
}

static void DcWrite8(void *context, uint32_t offset, uint8_t value)
{
    PDC_DEVICE_CONTEXT dc = (PDC_DEVICE_CONTEXT)context;
    if (!dc || !dc->BaseAddress || offset + sizeof(uint8_t) > dc->MemoryLength)
        return;
    WRITE_REGISTER_NOFENCE_UCHAR((PUCHAR)(dc->BaseAddress + offset), value);
}

NTSTATUS DcEvtDeviceAdd(
    _In_ WDFDRIVER Driver,
    _Inout_ PWDFDEVICE_INIT DeviceInit)
{
    WDF_OBJECT_ATTRIBUTES deviceAttributes;
    WDF_PNPPOWER_EVENT_CALLBACKS pnpPowerCallbacks;
    WDF_INTERRUPT_CONFIG interruptConfig;
    WDF_WORKITEM_CONFIG workItemConfig;
    WDF_OBJECT_ATTRIBUTES childAttributes;
    WDFDEVICE device;
    PDC_DEVICE_CONTEXT context;
    NTSTATUS status;

    UNREFERENCED_PARAMETER(Driver);

    WDF_PNPPOWER_EVENT_CALLBACKS_INIT(&pnpPowerCallbacks);
    pnpPowerCallbacks.EvtDevicePrepareHardware = DcEvtDevicePrepareHardware;
    pnpPowerCallbacks.EvtDeviceReleaseHardware = DcEvtDeviceReleaseHardware;
    pnpPowerCallbacks.EvtDeviceD0Entry = DcEvtDeviceD0Entry;
    pnpPowerCallbacks.EvtDeviceD0Exit = DcEvtDeviceD0Exit;
    WdfDeviceInitSetPnpPowerEventCallbacks(DeviceInit, &pnpPowerCallbacks);

    WDF_OBJECT_ATTRIBUTES_INIT_CONTEXT_TYPE(&deviceAttributes, DC_DEVICE_CONTEXT);

    status = WdfDeviceCreate(&DeviceInit, &deviceAttributes, &device);
    if (!NT_SUCCESS(status))
        return status;

    context = DcGetDeviceContext(device);
    RtlZeroMemory(context, sizeof(*context));
    context->Device = device;

    WDF_OBJECT_ATTRIBUTES_INIT(&childAttributes);
    childAttributes.ParentObject = device;
    status = WdfSpinLockCreate(&childAttributes, &context->Lock);
    if (!NT_SUCCESS(status))
        return status;
    status = WdfWaitLockCreate(&childAttributes, &context->ReceiveLock);
    if (!NT_SUCCESS(status))
        return status;

    WDF_INTERRUPT_CONFIG_INIT(&interruptConfig, DcEvtInterruptIsr, DcEvtInterruptDpc);
    status = WdfInterruptCreate(device, &interruptConfig, WDF_NO_OBJECT_ATTRIBUTES, &context->Interrupt);
    if (!NT_SUCCESS(status))
        return status;

    WDF_WORKITEM_CONFIG_INIT(&workItemConfig, DcEvtWorkItem);
    workItemConfig.AutomaticSerialization = FALSE;
    status = WdfWorkItemCreate(&workItemConfig, &childAttributes, &context->WorkItem);
    if (!NT_SUCCESS(status))
        return status;

    context->Io.context = context;
    context->Io.read32 = DcRead32;
    context->Io.write32 = DcWrite32;
    context->Io.write8 = DcWrite8;
    context->Io.fifo_size = DC_FIFO_SIZE;

    return STATUS_SUCCESS;
}

NTSTATUS DcEvtDevicePrepareHardware(
    _In_ WDFDEVICE Device,
    _In_ WDFCMRESLIST ResourcesRaw,
    _In_ WDFCMRESLIST ResourcesTranslated)
{
    PDC_DEVICE_CONTEXT context = DcGetDeviceContext(Device);
    ULONG count = WdfCmResourceListGetCount(ResourcesTranslated);
    ULONG index;
    PCM_PARTIAL_RESOURCE_DESCRIPTOR dataBank = NULL;

    UNREFERENCED_PARAMETER(ResourcesRaw);

    for (index = 0; index < count; ++index) {
        PCM_PARTIAL_RESOURCE_DESCRIPTOR desc = WdfCmResourceListGetDescriptor(ResourcesTranslated, index);
        if (!desc)
            continue;
        if (desc->Type != CmResourceTypeMemory ||
            desc->u.Memory.Start.QuadPart != DC_J413_DATA_BASE)
            continue;
        if (dataBank != NULL || desc->u.Memory.Length < DC_DATA_MIN_SIZE)
            return STATUS_DEVICE_CONFIGURATION_ERROR;
        dataBank = desc;
    }

    if (dataBank == NULL)
        return STATUS_DEVICE_CONFIGURATION_ERROR;

    // Prepare/Release can repeat on the same WDFDEVICE after resource changes.
    // Match the allocation to the callback that releases it, not DeviceAdd.
    context->StreamBuffer = (PUCHAR)ExAllocatePool2(
        POOL_FLAG_NON_PAGED, DC_STREAM_BUF_SIZE, DC_WIN_POOL_TAG);
    if (context->StreamBuffer == NULL)
        return STATUS_INSUFFICIENT_RESOURCES;
    context->BaseAddress = (PUCHAR)MmMapIoSpace(dataBank->u.Memory.Start,
        DC_DATA_MIN_SIZE, MmNonCached);
    if (context->BaseAddress == NULL) {
        ExFreePoolWithTag(context->StreamBuffer, DC_WIN_POOL_TAG);
        context->StreamBuffer = NULL;
        return STATUS_DEVICE_CONFIGURATION_ERROR;
    }
    context->MemoryLength = DC_DATA_MIN_SIZE;
    (void)dchid_stream_reset(&context->Stream, context->StreamBuffer, DC_STREAM_BUF_SIZE);

    return STATUS_SUCCESS;
}

static void DcQueueReceive(PDC_DEVICE_CONTEXT context)
{
    WdfSpinLockAcquire(context->Lock);
    if (context->ReceiveEnabled)
        WdfWorkItemEnqueue(context->WorkItem);
    WdfSpinLockRelease(context->Lock);
}

static void DcStopReceive(PDC_DEVICE_CONTEXT context)
{
    WdfSpinLockAcquire(context->Lock);
    context->ReceiveEnabled = FALSE;
    WdfSpinLockRelease(context->Lock);
    WdfWorkItemFlush(context->WorkItem);
}

NTSTATUS DcEvtDeviceReleaseHardware(
    _In_ WDFDEVICE Device,
    _In_ WDFCMRESLIST ResourcesTranslated)
{
    PDC_DEVICE_CONTEXT context = DcGetDeviceContext(Device);

    UNREFERENCED_PARAMETER(ResourcesTranslated);

    DcStopReceive(context);
    DcVhfTeardown(context);

    if (context->BaseAddress != NULL) {
        MmUnmapIoSpace(context->BaseAddress, context->MemoryLength);
        context->BaseAddress = NULL;
        context->MemoryLength = 0;
    }

    if (context->StreamBuffer != NULL) {
        ExFreePoolWithTag(context->StreamBuffer, DC_WIN_POOL_TAG);
        context->StreamBuffer = NULL;
    }

    return STATUS_SUCCESS;
}

NTSTATUS DcEvtDeviceD0Entry(
    _In_ WDFDEVICE Device,
    _In_ WDF_POWER_DEVICE_STATE PreviousState)
{
    PDC_DEVICE_CONTEXT context = DcGetDeviceContext(Device);
    NTSTATUS status;
    UNREFERENCED_PARAMETER(PreviousState);

    status = DcVhfInitialize(context);
    if (NT_SUCCESS(status)) {
        WdfSpinLockAcquire(context->Lock);
        context->ReceiveEnabled = TRUE;
        WdfSpinLockRelease(context->Lock);
    }
    return status;
}

NTSTATUS DcEvtDeviceD0Exit(
    _In_ WDFDEVICE Device,
    _In_ WDF_POWER_DEVICE_STATE TargetState)
{
    PDC_DEVICE_CONTEXT context = DcGetDeviceContext(Device);
    UNREFERENCED_PARAMETER(TargetState);

    DcStopReceive(context);
    DcVhfTeardown(context);
    return STATUS_SUCCESS;
}

BOOLEAN DcEvtInterruptIsr(
    _In_ WDFINTERRUPT Interrupt,
    _In_ ULONG MessageID)
{
    UNREFERENCED_PARAMETER(MessageID);

    WdfInterruptQueueDpcForIsr(Interrupt);
    return TRUE;
}

VOID DcEvtInterruptDpc(
    _In_ WDFINTERRUPT Interrupt,
    _In_ WDFOBJECT AssociatedObject)
{
    PDC_DEVICE_CONTEXT context = DcGetDeviceContext(WdfInterruptGetDevice(Interrupt));
    UNREFERENCED_PARAMETER(AssociatedObject);

    DcQueueReceive(context);
}

VOID DcEvtWorkItem(
    _In_ WDFWORKITEM WorkItem)
{
    PDC_DEVICE_CONTEXT context = DcGetDeviceContext(WdfWorkItemGetParentObject(WorkItem));
    uint8_t temp[512];
    size_t remaining = DC_FIFO_SIZE;
    BOOLEAN enabled;

    if (!context || !NT_SUCCESS(WdfWaitLockAcquire(context->ReceiveLock, NULL)))
        return;
    WdfSpinLockAcquire(context->Lock);
    enabled = context->ReceiveEnabled;
    WdfSpinLockRelease(context->Lock);
    if (!enabled || !context->BaseAddress || context->Stream.fault != DCHID_OK)
        goto done;

    while (remaining != 0) {
        struct dc_result result;
        result = dc_try_receive(&context->Io, temp, sizeof(temp), remaining);
        if (result.transferred == 0)
            break;
        remaining -= result.transferred;
        if (result.status == DC_COMPLETE || result.status == DC_PARTIAL) {
            size_t offset = 0;
            while (offset < result.transferred) {
                size_t consumed = 0;
                struct dchid_packet packet;
                enum dchid_status s = dchid_stream_feed(
                    &context->Stream,
                    temp + offset,
                    result.transferred - offset,
                    &consumed,
                    &packet);

                if (s == DCHID_OK && packet.consumed > 0) {
                    (void)DcVhfDispatchReport(context, &packet);
                    // The borrowed packet view has been consumed. The stream
                    // intentionally retains a complete frame until reset.
                    // Reset only this successful frame, never a latched error.
                    (void)dchid_stream_reset(&context->Stream,
                        context->StreamBuffer, DC_STREAM_BUF_SIZE);
                }

                if (s != DCHID_OK && s != DCHID_INCOMPLETE)
                    goto done;
                if (consumed == 0)
                    goto done;
                offset += consumed;
            }
        }
        if (result.status != DC_COMPLETE)
            break;
    }
    if (remaining == 0)
        DcQueueReceive(context);
done:
    WdfWaitLockRelease(context->ReceiveLock);
}
