import contextlib
import io
import plistlib
from pathlib import Path
import shutil
import struct
import subprocess
import tempfile
import unittest
from unittest.mock import patch
from uuid import UUID
import zlib

from tools.j413_boot_log import BLOCK, SLOTS, decode_record, new_record, prepare
from tools.read_efi_log import FatLogReader

ROOT = Path(__file__).resolve().parents[1]
UUID_LE = UUID('4d1fd342-434b-4cc0-8dce-89ea9e9d2670').bytes_le
ESP_TYPE = UUID('c12a7328-f81f-11d2-ba4b-00a0c93ec93b').bytes_le
ESP_START = 8
RESERVED = 32
FAT_SECTORS = 66
DATA = ESP_START + RESERVED + 2 * FAT_SECTORS
TOTAL = RESERVED + 2 * FAT_SECTORS + 65525


def crc_record(record):
    struct.pack_into('<I', record, BLOCK - 4, zlib.crc32(record[:-4]))
    return record


def image_file(path):
    # The test image uses the measured J413 4 KiB geometry with a sparse payload.
    with path.open('wb') as f:
        f.truncate((ESP_START + TOTAL + 8) * BLOCK)

        def put(lba, block):
            f.seek(lba * BLOCK)
            f.write(block)

        table = bytearray(BLOCK)
        struct.pack_into('<16s16sQQ', table, 0, ESP_TYPE, UUID_LE, ESP_START,
                         ESP_START + TOTAL - 1)
        head = bytearray(BLOCK)
        struct.pack_into('<8sIIIIQQQQ16sQIII', head, 0, b'EFI PART', 0x10000, 92, 0, 0,
                         1, ESP_START + TOTAL + 7, ESP_START, ESP_START + TOTAL - 1,
                         UUID_LE, 2, 32, 128, zlib.crc32(table))
        struct.pack_into('<I', head, 16, zlib.crc32(head[:92]))
        put(1, head)
        put(2, table)

        boot = bytearray(BLOCK)
        struct.pack_into('<HBHB', boot, 11, BLOCK, 1, RESERVED, 2)
        struct.pack_into('<III', boot, 32, TOTAL, FAT_SECTORS, 0)
        struct.pack_into('<I', boot, 44, 2)
        boot[510:512] = b'\x55\xaa'
        put(ESP_START, boot)
        fat = struct.pack('<6I', 0x0ffffff8, *[0x0fffffff] * 5)
        put(ESP_START + RESERVED, fat)
        put(ESP_START + RESERVED + FAT_SECTORS, fat)

        def entry(name, directory, cluster, length):
            entry = bytearray(32)
            entry[:11] = name
            entry[11] = 16 if directory else 0
            struct.pack_into('<HI', entry, 26, cluster, length)
            return entry

        put(DATA, entry(b'M1N1       ', True, 3, 0))
        put(DATA + 1, entry(b'J413M0  LOG', False, 4, BLOCK) +
            entry(b'J413M1  LOG', False, 5, BLOCK))
        put(DATA + 2, new_record(0))
        put(DATA + 3, new_record(1))


class J413EarlyLogTests(unittest.TestCase):
    def test_reader_decodes_latest_record_without_terminal_control_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'disk.img'
            image_file(path)
            with path.open('r+b') as image:
                record = bytearray(new_record(0))
                payload = b'BOOTSTRAP_VALIDATE\n\x1b'
                struct.pack_into('<BH', record, 9, 2, len(payload))
                struct.pack_into('<Q', record, 16, 100)
                record[24:24 + len(payload)] = payload
                image.seek((DATA + 2) * BLOCK)
                image.write(crc_record(record))
                image.seek(ESP_START * BLOCK)
                partition = io.BytesIO(image.read((DATA + 4 - ESP_START) * BLOCK))
            output = FatLogReader(partition, alignment=BLOCK).report()
            self.assertIn(b'chainload prepared (counter 100)\nBOOTSTRAP_VALIDATE\n?', output)
            self.assertIn(b'Slot prepared, no m1n1 checkpoint saved.', output)
            self.assertIn(b'Unavailable (J413UEFILOG).', output)
            record[-1] ^= 1
            with self.assertRaisesRegex(ValueError, 'CRC mismatch'):
                decode_record(record, 0)

    def test_slot_preparation_checks_identity_and_preserves_existing_record(self):
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            mount = Path(tmp)
            directory = mount / 'm1n1'
            directory.mkdir()
            (directory / 'boot.bin').write_bytes(b'installed bootstrap')
            expected = UUID(bytes_le=UUID_LE)
            info = {'MountPoint': str(mount), 'Internal': True, 'Content': 'EFI',
                    'FilesystemType': 'msdos', 'DeviceBlockSize': BLOCK,
                    'DiskUUID': str(expected)}
            with patch('tools.j413_boot_log.subprocess.check_output',
                       return_value=plistlib.dumps(info)):
                with self.assertRaisesRegex(ValueError, 'partition UUID'):
                    prepare(mount, UUID(int=1))
                self.assertFalse((directory / SLOTS[0]).exists())
                prepare(mount, expected)
                path = directory / SLOTS[0]
                record = bytearray(path.read_bytes())
                record[9] = 2
                path.write_bytes(crc_record(record))
                prepare(mount, expected)
                self.assertEqual(path.read_bytes(), record)
                self.assertEqual((directory / SLOTS[1]).read_bytes(), new_record(1))

    def test_firmware_resolves_only_valid_preallocated_slot(self):
        cc = shutil.which('cc')
        if not cc:
            self.skipTest('C compiler unavailable')
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            path = directory / 'disk.img'
            image_file(path)
            source = directory / 'slot.c'
            source.write_text(r'''
#include <inttypes.h>
#include <stdio.h>
#include <stdlib.h>
#include "hv_j413_early_log_disk.h"
extern unsigned int tinf_crc32(const void *data, unsigned int length);
static FILE *image;
static bool read_block(uint64_t lba, void *out) {
    return fseeko(image, lba * J413_LOG_BLOCK, SEEK_SET) == 0 &&
           fread(out, 1, J413_LOG_BLOCK, image) == J413_LOG_BLOCK;
}
int main(int argc, char **argv) {
    if (argc != 4 || !(image = fopen(argv[1], "rb")))
        return 1;
    static uint8_t scratch[4 * J413_LOG_BLOCK];
    uint8_t guid[16] = {GUID_BYTES};
    guid[0] ^= (uint8_t)atoi(argv[3]);
    if (fseeko(image, 0, SEEK_END))
        return 1;
    struct j413_log_disk disk = {read_block, tinf_crc32, ftello(image) / J413_LOG_BLOCK, scratch};
    printf("%" PRIu64 "\n", j413_log_slot(&disk, guid, atoi(argv[2])));
    return fclose(image);
}
'''.replace('GUID_BYTES', ','.join(str(value) for value in UUID_LE)))
            exe = directory / 'slot'
            subprocess.run([
                cc, '-std=c11', '-D_POSIX_C_SOURCE=200809L', '-Wall', '-Wextra',
                '-Werror', '-fsanitize=address,undefined',
                '-I', str(ROOT / 'platforms/j413/m1n1'), str(source),
                str(ROOT / 'm1n1_windows/src/tinf/crc32.c'), '-o', str(exe),
            ], check=True)

            def slot(role, wrong=0):
                return int(subprocess.check_output([exe, path, str(role), str(wrong)]))

            def change(offset, data):
                with path.open('r+b') as f:
                    f.seek(offset)
                    f.write(data)

            self.assertEqual(slot(0), DATA + 2)
            self.assertEqual(slot(1), DATA + 3)
            self.assertEqual(slot(0, 1), 0)
            change((DATA + 2) * BLOCK, b'X')
            self.assertEqual(slot(0), 0)
            self.assertEqual(slot(1), DATA + 3)
            fat = (ESP_START + RESERVED) * BLOCK
            mirror = fat + FAT_SECTORS * BLOCK
            dirty = struct.pack('<I', 0x07ffffff)
            change(fat + 4, dirty)
            self.assertEqual(slot(1), 0)
            change(mirror + 4, dirty)
            self.assertEqual(slot(1), 0)
            change(fat + 4, struct.pack('<I', 0x0fffffff))
            change(mirror + 4, struct.pack('<I', 0x0fffffff))
            change(BLOCK + 16, b'\0' * 4)
            self.assertEqual(slot(1), 0)
