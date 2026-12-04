/* SPDX-License-Identifier: MIT */
#ifndef HV_J413_EARLY_LOG_DISK_H
#define HV_J413_EARLY_LOG_DISK_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>
#include <string.h>

#define J413_LOG_BLOCK 4096u
#define J413_LOG_MAGIC "J413M1L1"
#define J413_LOG_HEADER 24u
#define J413_LOG_CRC (J413_LOG_BLOCK - 4u)

struct j413_log_disk {
    bool (*read)(uint64_t lba, void *block);
    unsigned int (*crc)(const void *data, unsigned int size);
    uint64_t blocks;
    uint8_t *scratch;
};

static inline uint32_t j413_le(const uint8_t *p, size_t bytes)
{
    uint32_t value = 0;
    for (size_t i = 0; i < bytes; i++)
        value |= (uint32_t)p[i] << (8 * i);
    return value;
}

static inline uint64_t j413_lba(const uint8_t *p)
{
    return j413_le(p, 4) | ((uint64_t)j413_le(p + 4, 4) << 32);
}

static inline bool j413_log_record_valid(const struct j413_log_disk *disk,
                                         const uint8_t *record, unsigned int role)
{
    return !memcmp(record, J413_LOG_MAGIC, 8) && record[8] == role && record[9] <= 3 &&
           j413_le(record + 10, 2) <= J413_LOG_CRC - J413_LOG_HEADER &&
           disk->crc(record, J413_LOG_CRC) == j413_le(record + J413_LOG_CRC, 4);
}

static inline uint64_t j413_log_esp(const struct j413_log_disk *disk, const uint8_t guid[16],
                                   uint64_t *end)
{
    const uint8_t esp_type[16] = {0x28, 0x73, 0x2a, 0xc1, 0x1f, 0xf8, 0xd2, 0x11,
                                  0xba, 0x4b, 0x00, 0xa0, 0xc9, 0x3e, 0xc9, 0x3b};
    uint8_t *b = disk->scratch;
    if (!disk->read(1, b) || memcmp(b, "EFI PART", 8) || j413_lba(b + 24) != 1)
        return 0;

    size_t header_size = j413_le(b + 12, 4);
    if (header_size < 92 || header_size > J413_LOG_BLOCK)
        return 0;
    uint32_t header_crc = j413_le(b + 16, 4);
    memset(b + 16, 0, 4);
    if (disk->crc(b, header_size) != header_crc)
        return 0;

    uint64_t first = j413_lba(b + 40), last = j413_lba(b + 48);
    uint64_t table = j413_lba(b + 72);
    uint32_t count = j413_le(b + 80, 4);
    uint32_t table_crc = j413_le(b + 88, 4);
    // The Apple GPT uses 128-byte entries. Bound both reads and validation.
    if (table < 2 || first > last || last >= disk->blocks ||
        count == 0 || count > 128 || j413_le(b + 84, 4) != 128)
        return 0;
    uint32_t table_blocks = (count + 31) / 32;
    if (table >= first || table_blocks > first - table)
        return 0;

    // scratch has space for the full bounded entry array, with DMA alignment.
    for (uint32_t i = 0; i < table_blocks; i++)
        if (!disk->read(table + i, b + i * J413_LOG_BLOCK))
            return 0;
    if (disk->crc(b, count * 128) != table_crc)
        return 0;

    uint64_t start = 0;
    for (uint32_t i = 0; i < count; i++) {
        const uint8_t *entry = b + 128 * i;
        if (memcmp(entry + 16, guid, 16))
            continue;
        uint64_t lo = j413_lba(entry + 32), hi = j413_lba(entry + 40);
        if (start || memcmp(entry, esp_type, 16) || lo < first || hi < lo || hi > last)
            return 0;
        start = lo;
        *end = hi;
    }
    return start;
}

struct j413_log_fat {
    uint64_t fat;
    uint64_t data;
    uint32_t fat_size;
    uint32_t clusters;
};

static inline bool j413_fat_next(const struct j413_log_disk *disk, struct j413_log_fat fat,
                                 uint32_t cluster, uint32_t *next)
{
    uint8_t *b = disk->scratch;
    uint32_t sector = cluster / (J413_LOG_BLOCK / 4);
    uint32_t off = (cluster * 4) % J413_LOG_BLOCK;
    if (sector >= fat.fat_size || !disk->read(fat.fat + sector, b))
        return false;
    *next = j413_le(b + off, 4) & 0x0fffffff;
    return disk->read(fat.fat + fat.fat_size + sector, b) &&
           (j413_le(b + off, 4) & 0x0fffffff) == *next;
}

static inline uint32_t j413_fat_find(const struct j413_log_disk *disk, struct j413_log_fat fat,
                                    uint32_t dir, const char name[11], bool directory)
{
    uint8_t *b = disk->scratch;
    for (unsigned int steps = 0; steps < 16; steps++) {
        if (dir < 2 || dir >= fat.clusters + 2 || !disk->read(fat.data + dir - 2, b))
            return 0;
        for (size_t off = 0; off < J413_LOG_BLOCK; off += 32) {
            const uint8_t *e = b + off;
            if (e[0] == 0)
                return 0;
            if (e[0] == 0xe5 || (e[11] & 0x08) || memcmp(e, name, 11))
                continue;
            if (!!(e[11] & 0x10) != directory ||
                (!directory && ((e[11] & 1) || j413_le(e + 28, 4) != J413_LOG_BLOCK)))
                return 0;
            return ((j413_le(e + 20, 2) << 16) | j413_le(e + 26, 2)) & 0x0fffffff;
        }
        if (!j413_fat_next(disk, fat, dir, &dir))
            return 0;
    }
    return 0;
}

static inline uint64_t j413_log_slot(const struct j413_log_disk *disk, const uint8_t guid[16],
                                    unsigned int role)
{
    uint8_t *b = disk->scratch;
    uint64_t end = 0;
    uint64_t start = j413_log_esp(disk, guid, &end);
    if (!start || !disk->read(start, b) || j413_le(b + 11, 2) != J413_LOG_BLOCK ||
        b[13] != 1 || b[16] != 2 || j413_le(b + 17, 2) || j413_le(b + 19, 2) ||
        j413_le(b + 22, 2) || j413_le(b + 40, 2) || j413_le(b + 42, 2) ||
        j413_le(b + 510, 2) != 0xaa55)
        return 0;

    uint32_t reserved = j413_le(b + 14, 2), fat_size = j413_le(b + 36, 4);
    uint32_t total = j413_le(b + 32, 4), root = j413_le(b + 44, 4);
    if (!reserved || !fat_size || total > end - start + 1 || total > 262144 ||
        (uint64_t)reserved + 2ull * fat_size >= total)
        return 0;

    struct j413_log_fat fat = {start + reserved, start + reserved + 2ull * fat_size,
                               fat_size, total - reserved - 2 * fat_size};
    if (fat.clusters < 65525 || fat.clusters + 2 > fat_size * (J413_LOG_BLOCK / 4))
        return 0;

    uint32_t next = 0;
    // FAT32 entry 1 must report clean shutdown and no recorded I/O error.
    if (!j413_fat_next(disk, fat, 1, &next) || (next & 0x0c000000) != 0x0c000000)
        return 0;

    uint32_t dir = j413_fat_find(disk, fat, root, "M1N1       ", true);
    const char *name = role == 0 ? "J413M0  LOG" : "J413M1  LOG";
    uint32_t slot = j413_fat_find(disk, fat, dir, name, false);
    if (slot < 2 || slot >= fat.clusters + 2 || slot == dir || slot == root ||
        !j413_fat_next(disk, fat, slot, &next) || next < 0x0ffffff8)
        return 0;

    uint64_t target = fat.data + slot - 2;
    if (!disk->read(target, b) || !j413_log_record_valid(disk, b, role))
        return 0;
    return target;
}

#endif
