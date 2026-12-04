import struct
import tempfile
from pathlib import Path
import unittest

from tools.package_j413_drivers import arm64_native_driver
from tools.windows_pe_arch import inspect


def image(machine, subsystem=3, *, hybrid=False, dll=False):
    data = bytearray(0x500)
    data[0:2] = b'MZ'
    struct.pack_into('<I', data, 60, 0x80)
    data[0x80:0x84] = b'PE\0\0'
    struct.pack_into('<HH', data, 0x84, machine, 1)
    struct.pack_into('<HH', data, 0x94, 240, 2 | (0x2000 if dll else 0))
    opt = 0x98
    struct.pack_into('<H', data, opt, 0x10b if machine == 0x14c else 0x20b)
    struct.pack_into('<H', data, opt + 68, subsystem)
    if hybrid:
        if machine == 0x14c:
            base, base_offset, directories, pointer_offset, pointer_format = 0x400000, 28, 96, 124, '<I'
        else:
            base, base_offset, directories, pointer_offset, pointer_format = 0x140000000, 24, 112, 200, '<Q'
        config_size = pointer_offset + struct.calcsize(pointer_format)
        struct.pack_into(pointer_format, data, opt + base_offset, base)
        struct.pack_into('<I', data, opt + directories - 4, 16)
        struct.pack_into('<II', data, opt + directories + 10 * 8, 0x1000, config_size)
        struct.pack_into('<IIII', data, opt + 240 + 8, 0x300, 0x1000, 0x300, 0x200)
        struct.pack_into('<I', data, 0x200, config_size)
        struct.pack_into(pointer_format, data, 0x200 + pointer_offset, base + 0x1120)
        struct.pack_into('<I', data, 0x320, 2)
    return data


class WindowsPETests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def get(self, data, filename='app.exe'):
        path = self.root / filename
        path.write_bytes(data)
        return inspect(path)

    def test_native_emulated_and_boot_roles(self):
        for machine, abi in [(0x8664, 'x64'), (0x14c, 'x86'), (0xaa64, 'ARM64')]:
            with self.subTest(abi=abi):
                report = self.get(image(machine))
                self.assertEqual(report['app_abi'], abi)
                self.assertEqual(report['role'], 'windows-app')
        self.assertEqual(self.get(image(0xaa64, 10), 'bootaa64.efi')['role'], 'efi')

    def test_chpe_metadata_changes_app_abi_without_changing_coff_machine(self):
        chpe32 = self.get(image(0x14c, hybrid=True, dll=True), 'ntdll.dll')
        self.assertEqual((chpe32['machine'], chpe32['app_abi']), ('x86', 'CHPE x86'))
        ec = self.get(image(0x8664, hybrid=True, dll=True), 'plugin.dll')
        self.assertEqual((ec['machine'], ec['app_abi'], ec['role']), ('x64', 'ARM64EC', 'dll'))
        arm64x = self.get(image(0xaa64, 1, hybrid=True), 'driver.sys')
        self.assertEqual(arm64x['app_abi'], 'ARM64X')
        self.assertNotEqual(arm64x['windows_arm64_expectation'], 'native ARM64 PE header')
        self.assertFalse(arm64_native_driver(self.root / 'driver.sys'))

    def test_invalid_hybrid_metadata_does_not_get_native_classification(self):
        data = image(0xaa64, hybrid=True)
        struct.pack_into('<Q', data, 0x200 + 200, 0x140001300)
        with self.assertRaisesRegex(ValueError, 'file-backed'):
            self.get(data)
        broken = image(0x14c)
        struct.pack_into('<H', broken, 0x98, 0x20b)
        with self.assertRaisesRegex(ValueError, 'disagree'):
            self.get(broken)
