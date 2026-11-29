/*
 * Host test of the J613 AppleMtpInput start path (device_avhd.c +
 * avhd_resources.c) against fake KMDF resource lists.
 *
 * The shapes cover what the old parser refused with Code 10 / 0xC0000182
 * before reading MAGIC (CmResourceTypeMemoryLarge, a page inside a larger
 * range, extra descriptors, mismatched counts, no or two interrupts), the
 * shapes that must still fail, and the registry record every start writes.
 */
#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <wchar.h>

#include "apple_input_device.h"
#include "apple_input_avhd.h"
#include "apple_input_avhd_start.h"

#define IPA ((ULONGLONG)AI_AVHD_IPA)

/* ---------------- fake WDF resource lists ---------------- */

struct fake_list {
    ULONG count;
    CM_PARTIAL_RESOURCE_DESCRIPTOR d[12];
};
static struct fake_list g_raw, g_trans;

ULONG WdfCmResourceListGetCount(WDFCMRESLIST l)
{
    return ((struct fake_list *)l)->count;
}

PCM_PARTIAL_RESOURCE_DESCRIPTOR WdfCmResourceListGetDescriptor(WDFCMRESLIST l, ULONG i)
{
    struct fake_list *list = (struct fake_list *)l;
    return i < list->count ? &list->d[i] : NULL;
}

static void reset_lists(void)
{
    memset(&g_raw, 0, sizeof(g_raw));
    memset(&g_trans, 0, sizeof(g_trans));
}

static void add(struct fake_list *l, CM_PARTIAL_RESOURCE_DESCRIPTOR d)
{
    assert(l->count < 12);
    l->d[l->count++] = d;
}

static CM_PARTIAL_RESOURCE_DESCRIPTOR mem(ULONGLONG start, ULONG length)
{
    CM_PARTIAL_RESOURCE_DESCRIPTOR d;
    memset(&d, 0, sizeof(d));
    d.Type = CmResourceTypeMemory;
    d.ShareDisposition = 1;
    d.u.Memory.Start.QuadPart = (LONGLONG)start;
    d.u.Memory.Length = length;
    return d;
}

static CM_PARTIAL_RESOURCE_DESCRIPTOR mem_large40(ULONGLONG start, ULONGLONG length)
{
    CM_PARTIAL_RESOURCE_DESCRIPTOR d;
    memset(&d, 0, sizeof(d));
    d.Type = CmResourceTypeMemoryLarge;
    d.Flags = CM_RESOURCE_MEMORY_LARGE_40;
    d.u.Memory40.Start.QuadPart = (LONGLONG)start;
    d.u.Memory40.Length40 = (ULONG)(length >> 8);
    return d;
}

static CM_PARTIAL_RESOURCE_DESCRIPTOR irq(ULONG vector)
{
    CM_PARTIAL_RESOURCE_DESCRIPTOR d;
    memset(&d, 0, sizeof(d));
    d.Type = CmResourceTypeInterrupt;
    d.ShareDisposition = 1;
    d.Flags = CM_RESOURCE_INTERRUPT_LATCHED;
    d.u.Interrupt.Level = (USHORT)vector;
    d.u.Interrupt.Vector = vector;
    return d;
}

static CM_PARTIAL_RESOURCE_DESCRIPTOR priv(ULONG a)
{
    CM_PARTIAL_RESOURCE_DESCRIPTOR d;
    memset(&d, 0, sizeof(d));
    d.Type = CmResourceTypeDevicePrivate;
    d.u.DevicePrivate.Data[0] = a;
    return d;
}

/* Both lists, like acpi.sys/PnP builds them for Device(AVHD) (DSDT.asl). */
static void dsdt_shape(void)
{
    reset_lists();
    add(&g_raw, mem(IPA, AI_AVHD_SIZE));
    add(&g_raw, irq(65));
    add(&g_trans, mem(IPA, AI_AVHD_SIZE));
    add(&g_trans, irq(0x41));
}

/* ---------------- fake page, mapping, registry ---------------- */

static UCHAR g_page[AI_AVHD_SIZE];
static ULONG g_magic = AI_AVHD_MAGIC_VALUE, g_version = 1;
static int g_maps, g_unmaps, g_magic_reads, g_map_fail;
static ULONGLONG g_mapped_at;

PVOID MmMapIoSpaceEx(PHYSICAL_ADDRESS a, SIZE_T n, ULONG p)
{
    (void)p;
    assert(n == AI_AVHD_SIZE);
    g_maps++;
    g_mapped_at = (ULONGLONG)a.QuadPart;
    return g_map_fail ? NULL : g_page;
}
void MmUnmapIoSpace(PVOID v, SIZE_T n) { assert(v == g_page && n == AI_AVHD_SIZE); g_unmaps++; }
ULONG READ_REGISTER_ULONG(volatile ULONG *addr)
{
    ULONG off = (ULONG)((volatile UCHAR *)addr - g_page);
    if (off == AI_AVHD_MAGIC) { g_magic_reads++; return g_magic; }
    if (off == AI_AVHD_VERSION) return g_version;
    return 0;
}
void WRITE_REGISTER_ULONG(volatile ULONG *addr, ULONG v) { (void)addr; (void)v; }

#define REG_MAX 128
static struct { int key; wchar_t name[40]; ULONG type; ULONGLONG value; } g_reg[REG_MAX];
static int g_reg_count;

static void reg_put(WDFKEY key, PUNICODE_STRING name, ULONG type, ULONGLONG value)
{
    int k = (int)(uintptr_t)key, i;
    for (i = 0; i < g_reg_count; i++)
        if (g_reg[i].key == k && !wcscmp(g_reg[i].name, name->Buffer))
            break;
    if (i == g_reg_count) {
        assert(g_reg_count < REG_MAX);
        g_reg_count++;
        g_reg[i].key = k;
        assert(wcslen(name->Buffer) < 40);
        wcscpy(g_reg[i].name, name->Buffer);
    }
    g_reg[i].type = type;
    g_reg[i].value = value;
}

static ULONGLONG reg_get(int key, const wchar_t *name)
{
    for (int i = 0; i < g_reg_count; i++)
        if (g_reg[i].key == key && !wcscmp(g_reg[i].name, name))
            return g_reg[i].value;
    fprintf(stderr, "registry value %ls missing (key %d)\n", name, key);
    assert(0);
    return 0;
}

NTSTATUS WdfDeviceOpenRegistryKey(WDFDEVICE d, ULONG t, ULONG a, WDF_OBJECT_ATTRIBUTES *o, WDFKEY *k)
{
    (void)d; (void)o;
    assert(t == PLUGPLAY_REGKEY_DEVICE && a == KEY_WRITE);
    *k = (WDFKEY)(uintptr_t)1;
    return STATUS_SUCCESS;
}
WDFDRIVER WdfGetDriver(void) { return (WDFDRIVER)(uintptr_t)7; }
NTSTATUS WdfDriverOpenParametersRegistryKey(WDFDRIVER d, ULONG a, WDF_OBJECT_ATTRIBUTES *o, WDFKEY *k)
{
    (void)d; (void)o;
    if (a != KEY_WRITE)
        return STATUS_UNSUCCESSFUL; /* AddDevice parameter reads: defaults */
    *k = (WDFKEY)(uintptr_t)2;
    return STATUS_SUCCESS;
}
NTSTATUS WdfRegistryAssignULong(WDFKEY k, PUNICODE_STRING n, ULONG v) { reg_put(k, n, REG_DWORD, v); return STATUS_SUCCESS; }
NTSTATUS WdfRegistryAssignValue(WDFKEY k, PUNICODE_STRING n, ULONG t, ULONG l, PVOID v)
{
    ULONGLONG q = 0;
    assert(t == REG_QWORD && l == sizeof(q));
    memcpy(&q, v, sizeof(q));
    reg_put(k, n, t, q);
    return STATUS_SUCCESS;
}
NTSTATUS WdfRegistryQueryULong(WDFKEY k, PUNICODE_STRING n, PULONG v) { (void)k; (void)n; (void)v; return STATUS_UNSUCCESSFUL; }
void WdfRegistryClose(WDFKEY k) { (void)k; }
void RtlInitUnicodeString(PUNICODE_STRING s, PCWSTR w)
{
    s->Buffer = (wchar_t *)w;
    s->Length = (USHORT)(wcslen(w) * sizeof(wchar_t));
    s->MaximumLength = s->Length;
}
void RtlZeroMemory(void *p, size_t n) { memset(p, 0, n); }
void RtlCopyMemory(void *d, const void *s, size_t n) { memcpy(d, s, n); }

/* ---------------- the rest of the driver, stubbed ---------------- */

static AI_DEVICE_CONTEXT g_ctx;
static int g_transport_stops;
AI_DEVICE_CONTEXT *AiGetDeviceContext(WDFOBJECT o) { (void)o; return &g_ctx; }
NTSTATUS AiTransportStart(PAI_DEVICE_CONTEXT c) { (void)c; return STATUS_SUCCESS; }
VOID AiTransportStop(PAI_DEVICE_CONTEXT c) { (void)c; g_transport_stops++; }
NTSTATUS AiDiagnosticsInitialize(WDFDEVICE d, PAI_DEVICE_CONTEXT c) { (void)d; (void)c; return STATUS_SUCCESS; }
BOOLEAN AiInputInterruptIsr(WDFINTERRUPT i, ULONG m) { (void)i; (void)m; return TRUE; }
VOID AiTransportWorker(WDFINTERRUPT i, WDFOBJECT o) { (void)i; (void)o; }
VOID AiTrackpadInitTimer(WDFTIMER t) { (void)t; }
VOID AiVhfFrontendStop(PAI_DEVICE_CONTEXT c) { (void)c; }
void KeInitializeSpinLock(KSPIN_LOCK *l) { *l = 0; }
void KeAcquireSpinLock(KSPIN_LOCK *l, KIRQL *i) { *l = 1; *i = 0; }
void KeReleaseSpinLock(KSPIN_LOCK *l, KIRQL i) { *l = 0; (void)i; }
void WDF_PNPPOWER_EVENT_CALLBACKS_INIT(WDF_PNPPOWER_EVENT_CALLBACKS *c) { memset(c, 0, sizeof(*c)); }
void WdfDeviceInitSetPnpPowerEventCallbacks(PWDFDEVICE_INIT i, WDF_PNPPOWER_EVENT_CALLBACKS *c) { (void)i; (void)c; }
void WDF_OBJECT_ATTRIBUTES_INIT(WDF_OBJECT_ATTRIBUTES *a) { memset(a, 0, sizeof(*a)); }
NTSTATUS WdfDeviceCreate(PWDFDEVICE_INIT *i, WDF_OBJECT_ATTRIBUTES *a, WDFDEVICE *d) { (void)i; (void)a; *d = (WDFDEVICE)(uintptr_t)1; return STATUS_SUCCESS; }
NTSTATUS WdfWaitLockCreate(WDF_OBJECT_ATTRIBUTES *a, WDFWAITLOCK *l) { (void)a; *l = (WDFWAITLOCK)(uintptr_t)1; return STATUS_SUCCESS; }
void WDF_TIMER_CONFIG_INIT(WDF_TIMER_CONFIG *c, EVT_WDF_TIMER *f) { (void)f; memset(c, 0, sizeof(*c)); }
NTSTATUS WdfTimerCreate(WDF_TIMER_CONFIG *c, WDF_OBJECT_ATTRIBUTES *a, WDFTIMER *t) { (void)c; (void)a; *t = (WDFTIMER)(uintptr_t)1; return STATUS_SUCCESS; }
void WDF_INTERRUPT_CONFIG_INIT(WDF_INTERRUPT_CONFIG *c, EVT_WDF_INTERRUPT_ISR *i, void *d) { (void)i; (void)d; memset(c, 0, sizeof(*c)); }
NTSTATUS WdfInterruptCreate(WDFDEVICE d, WDF_INTERRUPT_CONFIG *c, WDF_OBJECT_ATTRIBUTES *a, WDFINTERRUPT *i) { (void)d; (void)c; (void)a; *i = (WDFINTERRUPT)(uintptr_t)1; return STATUS_SUCCESS; }

/* ---------------- helpers ---------------- */

static NTSTATUS start(void)
{
    g_maps = g_unmaps = g_magic_reads = 0;
    g_reg_count = 0;
    g_mapped_at = 0;
    g_ctx.AvhdRegisters = NULL;
    return AppleInputEvtDevicePrepareHardware((WDFDEVICE)(uintptr_t)1,
        (WDFCMRESLIST)&g_raw, (WDFCMRESLIST)&g_trans);
}

static void expect_record(ULONG reason, NTSTATUS status)
{
    /* Same record in the devnode key (1) and the service Parameters key (2). */
    for (int key = 1; key <= 2; key++) {
        assert(reg_get(key, L"AvhdStartReason") == reason);
        assert((NTSTATUS)(ULONG)reg_get(key, L"AvhdStartStatus") == status);
        assert(reg_get(key, L"AvhdTranslatedCount") == g_trans.count);
        assert(reg_get(key, L"AvhdRawCount") == g_raw.count);
    }
}

static void stop(void)
{
    AppleInputEvtDeviceReleaseHardware((WDFDEVICE)(uintptr_t)1, (WDFCMRESLIST)&g_trans);
    assert(!g_ctx.AvhdRegisters && !g_ctx.ResourcesValidated);
}

int main(void)
{
    PWDFDEVICE_INIT init = NULL;
    NTSTATUS status;

    assert(AppleInputCreateDevice((WDFDRIVER)(uintptr_t)7, (PWDFDEVICE_INIT)&init) == STATUS_SUCCESS);

    /* 1. The DSDT shape: page at the IPA, one GIC interrupt. */
    dsdt_shape();
    assert(start() == STATUS_SUCCESS);
    assert(g_maps == 1 && g_mapped_at == IPA && g_magic_reads == 1);
    assert(g_ctx.ResourcesValidated && g_ctx.AvhdRegisters == g_page);
    assert(g_ctx.InterruptVector == 0x41 && g_ctx.AvhdStartFlags == 0);
    expect_record(AI_AVHD_START_OK, STATUS_SUCCESS);
    assert(reg_get(1, L"AvhdMagic") == AI_AVHD_MAGIC_VALUE);
    assert(reg_get(1, L"AvhdMappedAddress") == IPA);
    assert(reg_get(1, L"AvhdMemoryIndex") == 0 && reg_get(1, L"AvhdInterruptIndex") == 1);
    assert(reg_get(1, L"AvhdRaw0Start") == IPA && reg_get(1, L"AvhdRaw0Length") == AI_AVHD_SIZE);
    assert(reg_get(1, L"AvhdRaw0Type") == (CmResourceTypeMemory | (1u << 8)));
    assert(reg_get(1, L"AvhdRaw1Start") == 65 && reg_get(1, L"AvhdTrans1Start") == 0x41);
    assert((reg_get(1, L"AvhdTrans1Type") & 0xff) == CmResourceTypeInterrupt);
    assert(reg_get(1, L"AvhdTrans7Type") == 0); /* unused slots are written as zero */
    assert(reg_get(1, L"AvhdTransportStatus") == AI_AVHD_START_NONE);
    assert(AppleInputEvtDeviceD0EntryPostInterruptsEnabled((WDFDEVICE)(uintptr_t)1, 0) == STATUS_SUCCESS);
    assert(reg_get(1, L"AvhdTransportStatus") == STATUS_SUCCESS);
    stop();

    /* 2. CmResourceTypeMemoryLarge in both lists (old parser: memory == 0 -> 0xC0000182). */
    reset_lists();
    add(&g_raw, mem_large40(IPA, AI_AVHD_SIZE));
    add(&g_raw, irq(65));
    add(&g_trans, mem_large40(IPA, AI_AVHD_SIZE));
    add(&g_trans, irq(0x41));
    assert(start() == STATUS_SUCCESS && g_mapped_at == IPA);
    assert(g_ctx.AvhdStartFlags == AI_AVHD_START_FLAG_MEMORY_LARGE);
    assert(reg_get(1, L"AvhdTrans0Length") == AI_AVHD_SIZE);
    stop();

    /* 3. Raw Memory, translated MemoryLarge (old parser: type mismatch). */
    reset_lists();
    add(&g_raw, mem(IPA, AI_AVHD_SIZE));
    add(&g_raw, irq(65));
    add(&g_trans, mem_large40(IPA, AI_AVHD_SIZE));
    add(&g_trans, irq(0x41));
    assert(start() == STATUS_SUCCESS && g_mapped_at == IPA);
    assert(!(g_ctx.AvhdStartFlags & AI_AVHD_START_FLAG_TYPE_MISMATCH));
    stop();

    /* 4. Extra unrelated descriptors and a translated list one longer. */
    reset_lists();
    add(&g_raw, priv(0x1234));
    add(&g_raw, irq(65));
    add(&g_raw, mem(IPA, AI_AVHD_SIZE));
    add(&g_trans, priv(0x1234));
    add(&g_trans, irq(0x41));
    add(&g_trans, mem(IPA, AI_AVHD_SIZE));
    add(&g_trans, priv(0x5678));
    assert(start() == STATUS_SUCCESS && g_mapped_at == IPA);
    assert(g_ctx.AvhdStartFlags == (AI_AVHD_START_FLAG_COUNT_MISMATCH |
                                    AI_AVHD_START_FLAG_OTHER_DESCRIPTORS));
    assert(reg_get(1, L"AvhdMemoryIndex") == 2 && reg_get(1, L"AvhdTranslatedCount") == 4);
    stop();

    /* 5. Two interrupts: KMDF connects the first; recorded. */
    dsdt_shape();
    add(&g_raw, irq(66));
    add(&g_trans, irq(0x42));
    assert(start() == STATUS_SUCCESS && g_ctx.InterruptVector == 0x41);
    assert(g_ctx.AvhdStartFlags == AI_AVHD_START_FLAG_EXTRA_INTERRUPTS);
    stop();

    /* 6. No interrupt: start anyway, the transport polls. */
    reset_lists();
    add(&g_raw, mem(IPA, AI_AVHD_SIZE));
    add(&g_trans, mem(IPA, AI_AVHD_SIZE));
    assert(start() == STATUS_SUCCESS);
    assert(g_ctx.AvhdStartFlags == AI_AVHD_START_FLAG_NO_INTERRUPT);
    assert(reg_get(1, L"AvhdInterruptIndex") == AI_AVHD_START_NONE);
    stop();

    /* 7. Page inside a larger range, and a translated address that differs from raw. */
    reset_lists();
    add(&g_raw, mem(IPA - 0x1000, 0x3000));
    add(&g_raw, irq(65));
    add(&g_trans, mem(0x80001000ull, 0x3000));
    add(&g_trans, irq(0x41));
    assert(start() == STATUS_SUCCESS && g_mapped_at == 0x80002000ull);
    stop();

    /* 8. Only the translated range names the IPA. */
    reset_lists();
    add(&g_raw, mem(0x1000, AI_AVHD_SIZE));
    add(&g_raw, mem(0x9000, AI_AVHD_SIZE));
    add(&g_trans, mem(0x1000, AI_AVHD_SIZE));
    add(&g_trans, mem(IPA, AI_AVHD_SIZE));
    assert(start() == STATUS_SUCCESS && g_mapped_at == IPA);
    assert(g_ctx.AvhdStartFlags & AI_AVHD_START_FLAG_MATCH_TRANSLATED);
    assert(g_ctx.AvhdStartFlags & AI_AVHD_START_FLAG_EXTRA_MEMORY);
    stop();

    /* 9. One range at another address: mapped, MAGIC decides (here: m1n1's page). */
    reset_lists();
    add(&g_raw, mem(0x6000000000ull, AI_AVHD_SIZE));
    add(&g_raw, irq(65));
    add(&g_trans, mem(0x6000000000ull, AI_AVHD_SIZE));
    add(&g_trans, irq(0x41));
    assert(start() == STATUS_SUCCESS && g_mapped_at == 0x6000000000ull);
    assert(g_ctx.AvhdStartFlags & AI_AVHD_START_FLAG_MATCH_FALLBACK);
    stop();

    /* 10. ...and when the page is not m1n1's: refuse, distinct status, unmapped. */
    g_magic = 0xffffffffu;
    status = start();
    assert(status == STATUS_DEVICE_PROTOCOL_ERROR && g_magic_reads == 1);
    assert(g_unmaps == 1 && !g_ctx.AvhdRegisters && !g_ctx.ResourcesValidated);
    expect_record(AI_AVHD_START_BAD_MAGIC, STATUS_DEVICE_PROTOCOL_ERROR);
    assert(reg_get(2, L"AvhdMagic") == 0xffffffffu);
    g_magic = AI_AVHD_MAGIC_VALUE;
    g_version = 0;
    dsdt_shape();
    assert(start() == STATUS_DEVICE_PROTOCOL_ERROR);
    expect_record(AI_AVHD_START_BAD_VERSION, STATUS_DEVICE_PROTOCOL_ERROR);
    g_version = 1;

    /* 11. Shapes that must still fail before touching any page, each self-reported. */
    reset_lists();
    assert(start() == STATUS_DEVICE_CONFIGURATION_ERROR && g_maps == 0);
    expect_record(AI_AVHD_START_NO_RESOURCES, STATUS_DEVICE_CONFIGURATION_ERROR);

    reset_lists();
    add(&g_raw, irq(65));
    add(&g_trans, irq(0x41));
    assert(start() == STATUS_DEVICE_CONFIGURATION_ERROR && g_maps == 0);
    expect_record(AI_AVHD_START_NO_MEMORY, STATUS_DEVICE_CONFIGURATION_ERROR);
    assert(reg_get(1, L"AvhdInterruptCount") == 1);

    reset_lists();
    add(&g_raw, mem(0x1000, AI_AVHD_SIZE));
    add(&g_raw, mem(0x9000, AI_AVHD_SIZE));
    add(&g_trans, mem(0x1000, AI_AVHD_SIZE));
    add(&g_trans, mem(0x9000, AI_AVHD_SIZE));
    assert(start() == STATUS_DEVICE_CONFIGURATION_ERROR && g_maps == 0);
    expect_record(AI_AVHD_START_MEMORY_NOT_AVHD, STATUS_DEVICE_CONFIGURATION_ERROR);
    assert(reg_get(1, L"AvhdMemoryCount") == 2);
    assert(reg_get(1, L"AvhdTrans1Start") == 0x9000);

    reset_lists();
    add(&g_raw, mem(IPA, 0x800));
    add(&g_trans, mem(IPA, 0x800));
    assert(start() == STATUS_DEVICE_CONFIGURATION_ERROR && g_maps == 0);
    expect_record(AI_AVHD_START_MEMORY_TOO_SMALL, STATUS_DEVICE_CONFIGURATION_ERROR);

    reset_lists();
    add(&g_raw, mem(IPA, AI_AVHD_SIZE));       /* raw says the page... */
    add(&g_trans, mem(0x80000000ull, 0x800));  /* ...translated range too short */
    assert(start() == STATUS_DEVICE_CONFIGURATION_ERROR && g_maps == 0);
    expect_record(AI_AVHD_START_MEMORY_TOO_SMALL, STATUS_DEVICE_CONFIGURATION_ERROR);

    /* 12. MmMapIoSpaceEx failure is recorded too. */
    dsdt_shape();
    g_map_fail = 1;
    assert(start() == STATUS_INSUFFICIENT_RESOURCES && g_magic_reads == 0);
    expect_record(AI_AVHD_START_MAP_FAILED, STATUS_INSUFFICIENT_RESOURCES);
    g_map_fail = 0;

    /* 13. MemoryLarge length decoding (RtlCmDecodeMemIoResource rules). */
    {
        CM_PARTIAL_RESOURCE_DESCRIPTOR d = mem_large40(IPA, 0x100000000ull);
        ULONGLONG s, l;
        assert(AiAvhdDecodeMemory(&d, &s, &l) && s == IPA && l == 0x100000000ull);
        d.Flags = CM_RESOURCE_MEMORY_LARGE_48;
        d.u.Memory48.Length48 = 2;
        assert(AiAvhdDecodeMemory(&d, &s, &l) && l == 0x20000ull);
        d.Flags = CM_RESOURCE_MEMORY_LARGE_64;
        d.u.Memory64.Length64 = 1;
        assert(AiAvhdDecodeMemory(&d, &s, &l) && l == 0x100000000ull);
        d.Flags = 0;
        assert(!AiAvhdDecodeMemory(&d, &s, &l));
        d = irq(65);
        assert(!AiAvhdDecodeMemory(&d, &s, &l));
    }

    /* 14. More than 8 descriptors: parsed in full, the first 8 recorded. */
    reset_lists();
    for (ULONG i = 0; i < 9; i++) {
        add(&g_raw, priv(i));
        add(&g_trans, priv(i));
    }
    add(&g_raw, mem(IPA, AI_AVHD_SIZE));
    add(&g_trans, mem(IPA, AI_AVHD_SIZE));
    assert(start() == STATUS_SUCCESS && g_mapped_at == IPA);
    assert(g_ctx.AvhdStartFlags & AI_AVHD_START_FLAG_MORE_THAN_SLOTS);
    stop();

    printf("avhd_start: all tests passed\n");
    return 0;
}
