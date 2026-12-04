/* SPDX-License-Identifier: MIT */
#include "hv_j413_early_log.h"

#if defined(J413_EARLY_LOG_GUID) && defined(M1N1_NO_PROXY) && defined(M1N1_J413)
#include "hv_j413_early_log_disk.h"
#include "hv_j413_usb_link.h"
#include "hv_autonomous_target.h"
#include "adt.h"
#include "iodev.h"
#include "nvme.h"
#include "tinf/tinf.h"
#include "utils.h"
#include "xnuboot.h"

static uint8_t scratch[4 * J413_LOG_BLOCK] __attribute__((aligned(J413_LOG_BLOCK)));
static uint8_t record[J413_LOG_BLOCK] __attribute__((aligned(J413_LOG_BLOCK)));
static bool enabled;
static bool complete;

static bool read_block(uint64_t lba, void *data)
{
    return nvme_read(1, lba, data);
}

static bool save_record(enum j413_log_checkpoint point)
{
#ifdef M1N1_STAGE0
    const unsigned int role = 0;
#else
    const unsigned int role = 1;
#endif
    const uint8_t guid[16] = {J413_EARLY_LOG_GUID};
    struct j413_log_disk disk = {.read = read_block, .crc = tinf_crc32, .scratch = scratch};
    uint32_t block_size = 0;
    if (!nvme_get_namespace_info(1, &disk.blocks, &block_size) || block_size != J413_LOG_BLOCK ||
        disk.blocks < 6)
        return false;

    uint64_t slot = j413_log_slot(&disk, guid, role);
    if (!slot)
        return false;

    memset(record, 0, sizeof(record));
    memcpy(record, J413_LOG_MAGIC, 8);
    record[8] = role;
    record[9] = point;
    size_t size = iodev_console_snapshot(record + J413_LOG_HEADER,
                                         J413_LOG_CRC - J413_LOG_HEADER);
    record[10] = size & 0xff;
    record[11] = size >> 8;
    uint64_t ticks = mrs(CNTPCT_EL0);
    for (size_t i = 0; i < sizeof(ticks); i++)
        record[16 + i] = ticks >> (8 * i);
    uint32_t crc = disk.crc(record, J413_LOG_CRC);
    for (size_t i = 0; i < sizeof(crc); i++)
        record[J413_LOG_CRC + i] = crc >> (8 * i);

    return nvme_write(1, slot, record) && nvme_flush(1);
}

void j413_early_log(enum j413_log_checkpoint point)
{
    if (complete || (point != J413_LOG_INITIALIZED && !enabled))
        return;
    if (point == J413_LOG_INITIALIZED) {
        u32 target_size = 0;
        const char *target = adt_getprop(adt, 0, "target-type", &target_size);
        if (!hv_autonomous_target_matches(chip_id, target, target_size))
            return;
    }
#ifndef M1N1_STAGE0
    if (point != J413_LOG_INITIALIZED)
        j413_usb_link_report();
#endif
    printf("J413 early log: saving checkpoint %u to internal ESP\n", point);
    if (!nvme_init()) {
        printf("J413 early log: internal NVMe unavailable (checkpoint %u)\n", point);
        return;
    }

    bool saved = save_record(point);
    enabled = saved;
    complete = point != J413_LOG_INITIALIZED;
    if (!enabled || complete)
        nvme_shutdown();
    printf("J413 early log: %s (checkpoint %u)\n",
           saved ? "saved" : "slot unavailable or write failed", point);
}
#endif
