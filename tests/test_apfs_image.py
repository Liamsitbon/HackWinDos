from io import BytesIO
import struct
import unittest
import zlib

from tools.apfs_image import APFS_GPT_TYPE, check_superblock, gpt_partition


def disk_image(sector_size):
    disk = bytearray(100 * sector_size)
    entries = bytearray(128 * 4)
    entry = memoryview(entries)[128:256]
    entry[:16] = APFS_GPT_TYPE
    struct.pack_into("<QQ", entry, 32, 20, 38)
    disk[2 * sector_size:2 * sector_size + len(entries)] = entries
    header = bytearray(92)
    struct.pack_into("<8sIIII4Q", header, 0, b"EFI PART", 0x10000, 92, 0, 0, 1, 99, 10, 90)
    struct.pack_into("<QIII", header, 72, 2, 4, 128, zlib.crc32(entries))
    struct.pack_into("<I", header, 16, zlib.crc32(header))
    disk[sector_size:sector_size + len(header)] = header
    start = 20 * sector_size
    struct.pack_into("<4sIQ", disk, start + 32, b"NXSB", 4096, 2)
    disk[39 * sector_size] = 0xA5
    return disk


class GptImageTests(unittest.TestCase):
    def test_apfs_extent_is_bounded_on_512_byte_and_4k_disks(self):
        for sector_size in (512, 4096):
            with self.subTest(sector_size=sector_size):
                data = disk_image(sector_size)
                partition = gpt_partition(BytesIO(data), len(data), sector_size, 2)
                self.assertEqual(check_superblock(partition, partition.size), 4096)
                self.assertEqual(partition.seek(-1, 2), partition.size - 1)
                self.assertEqual(partition.read(2), b"\0")
                self.assertEqual(partition.read(1), b"")
                self.assertEqual(partition.seek(1, 1), partition.size + 1)
                self.assertEqual(partition.read(1), b"")

    def test_rejects_wrong_partition_number_and_integrity_failures(self):
        data = disk_image(512)
        for number in (0, 1, 5):
            with self.subTest(number=number), self.assertRaises(ValueError):
                gpt_partition(BytesIO(data), len(data), 512, number)
        for offset, expected in ((512 + 24, "header checksum"), (1024 + 128, "table checksum")):
            with self.subTest(offset=offset), self.assertRaisesRegex(ValueError, expected):
                modified = bytearray(data)
                modified[offset] ^= 1
                gpt_partition(BytesIO(modified), len(modified), 512, 2)
