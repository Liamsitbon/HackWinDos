"""A package needs real ARM64 binaries; an INF-only tree must never look ready."""
from pathlib import Path
import json
import shutil
import struct
import subprocess
import tempfile
import unittest

from tools import package_j413_drivers as drivers

ROOT = Path(__file__).resolve().parents[1]


class DriverPackagingTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.inputs = self.root/'input'
        self.output = self.root/'output'

    def fixture(self, name='AppleDockChannel', machine=0xaa64, subsystem=1):
        path = self.inputs/name
        path.mkdir(parents=True)
        hardware = 'APPL0008' if name == 'AppleDockChannel' else 'APPL0002'
        (path/(name+'.inf')).write_text('[Manufacturer]\nVendor=Models,NTarm64\n[Models.NTarm64]\nDevice=Install,ACPI\\'+hardware+'\n')
        data = bytearray(256)
        data[:2] = b'MZ'; data[60] = 64; data[64:68] = b'PE\0\0'
        struct.pack_into('<H', data, 68, machine)
        struct.pack_into('<HH', data, 84, 112, 2)
        struct.pack_into('<H', data, 88, 0x20b)
        struct.pack_into('<H', data, 156, subsystem)
        (path/(name+'.sys')).write_bytes(data)
        (path/(name+'.cat')).write_bytes(b'test fixture, not a signed catalog')
        return path

    @unittest.skipUnless(shutil.which('wimlib-imagex'), 'wimlib-imagex unavailable')
    def test_setup_usb_audit_matches_real_wim_paths_headers_and_inf(self):
        fixture = self.fixture()
        source = self.root / 'setup'
        drivers_dir = source / 'Windows/System32/drivers'
        inf_dir = source / 'Windows/INF'
        drivers_dir.mkdir(parents=True)
        inf_dir.mkdir(parents=True)
        for name in drivers.USB_SETUP_DRIVERS:
            shutil.copyfile(fixture / 'AppleDockChannel.sys', drivers_dir / name.upper())
        (inf_dir / 'UsbXhci.inf').write_text(
            (fixture / 'AppleDockChannel.inf').read_text().replace('APPL0008', 'PNP0D15')
        )
        wim = self.root / 'boot.wim'
        subprocess.run(['wimlib-imagex', 'capture', str(source), str(wim), 'Test', '--compress=none'],
                       check=True, capture_output=True)
        original = drivers.sha(wim)
        report = drivers.audit_setup_usb(wim, 1)
        self.assertTrue(report['usb_stack_headers_verified'])
        self.assertTrue(report['xhci_inf_matches_acpi_pnp0d15'])
        self.assertEqual(drivers.sha(wim), original)
        (drivers_dir / 'USBSTOR.SYS').unlink()
        (drivers_dir / 'UASPSTOR.SYS').write_bytes(b'bad header')
        partial_wim = self.root / 'partial.wim'
        subprocess.run(['wimlib-imagex', 'capture', str(source), str(partial_wim), 'Test', '--compress=none'],
                       check=True, capture_output=True)
        partial = drivers.audit_setup_usb(partial_wim, 1)
        self.assertFalse(partial['usb_stack_headers_verified'])
        self.assertFalse(partial['files']['usbstor.sys']['present'])
        self.assertFalse(partial['files']['uaspstor.sys']['native_arm64_driver'])

    def test_inf_only_is_not_a_package_and_does_not_mutate_output(self):
        path = self.fixture()
        (path/'AppleDockChannel.sys').unlink()
        report = drivers.audit(self.inputs)
        self.assertFalse(report['packages']['AppleDockChannel']['complete_binary_package'])
        with self.assertRaisesRegex(ValueError, 'No complete ARM64'):
            drivers.package(self.inputs, self.output)
        self.assertFalse(self.output.exists())

    def test_wrong_architecture_or_efi_application_and_empty_catalog_are_rejected(self):
        path = self.fixture(machine=0x8664)
        self.assertFalse(drivers.audit(self.inputs)['packages']['AppleDockChannel']['complete_binary_package'])
        data = bytearray((path/'AppleDockChannel.sys').read_bytes())
        struct.pack_into('<H', data, 68, 0xaa64); struct.pack_into('<H', data, 156, 10)
        (path/'AppleDockChannel.sys').write_bytes(data)
        self.assertFalse(drivers.audit(self.inputs)['packages']['AppleDockChannel']['complete_binary_package'])
        struct.pack_into('<H', data, 156, 1); (path/'AppleDockChannel.sys').write_bytes(data)
        (path/'AppleDockChannel.cat').write_bytes(b'')
        self.assertFalse(drivers.audit(self.inputs)['packages']['AppleDockChannel']['complete_binary_package'])


    def test_arm64_model_matching_handles_utf16_and_exact_ids(self):
        path = self.fixture()
        inf = path / 'AppleDockChannel.inf'
        good = inf.read_text()
        for invalid in (
            good.replace('ACPI\\APPL0008', 'ACPI\\APPL00080'),
            good.replace('[Models.NTarm64]', '[Models.NTamd64]'),
            good.replace('Vendor=Models,NTarm64', 'Vendor=Other,NTarm64'),
            good.replace('Device=Install', '; Device=Install'),
        ):
            inf.write_text(invalid)
            self.assertFalse(drivers.audit(self.inputs)['packages']['AppleDockChannel']['complete_binary_package'])
        inf.write_bytes(good.replace('NTarm64','NTarm64.10.0...22000').encode('utf-16'))
        self.assertTrue(drivers.audit(self.inputs)['packages']['AppleDockChannel']['complete_binary_package'])

    def test_complete_bytes_preserved_and_never_claim_hardware_or_all_drivers(self):
        path = self.fixture()
        report = drivers.package(self.inputs, self.output)
        for file in path.iterdir():
            self.assertEqual(file.read_bytes(), (self.output/'AppleDockChannel'/file.name).read_bytes())
        saved = json.loads((self.output/'MANIFEST.json').read_text())
        self.assertFalse(saved['runtime_qualified'])
        self.assertFalse(saved['all_requested_drivers_complete'])
        self.assertIn('wifi', saved['missing_native_implementations'])
        self.assertIn('AppleInput', saved['excluded'])
        self.assertNotIn('AppleInput', saved['packages'])
        self.assertTrue((self.output/'install-drivers.ps1').is_file())
        with self.assertRaisesRegex(ValueError, 'Output already exists'):
            drivers.package(self.inputs, self.output)

    def test_actual_wrapper_cannot_publish_inf_only_sources_as_ready(self):
        # Keep both the legacy and corrected wrapper's derived ROOT isolated.
        (self.root/'scripts').mkdir(); (self.root/'tools').mkdir()
        for file in ['scripts/package-m2-drivers.sh', 'tools/package_j413_drivers.py', 'tools/windows_pe_arch.py']:
            shutil.copyfile(ROOT/file, self.root/file)
        for directory, name in [('apple-agx','AppleAgx'), ('apple-input','AppleInput'), ('apple-dockchannel','AppleDockChannel')]:
            path = self.root/'drivers'/directory/'windows'; path.mkdir(parents=True)
            (path/(name+'.inf')).write_text('INF metadata only')
        result = subprocess.run(['sh', str(self.root/'scripts/package-m2-drivers.sh')], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.root/'dist/m2-windows-drivers').exists())
        self.assertNotIn('Driver package ready', result.stdout)

    def test_powershell_installer_verifies_hashes_and_rejects_tampering_without_pnp(self):
        pwsh = shutil.which('pwsh')
        if not pwsh:
            self.skipTest('PowerShell is unavailable')
        self.fixture()
        drivers.package(self.inputs, self.output)
        command = [pwsh, '-NoProfile', '-File', str(self.output/'install-drivers.ps1'), '-VerifyOnly']
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('no PnP action', result.stdout)
        (self.output/'AppleDockChannel/AppleDockChannel.sys').write_bytes(b'tampered')
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Hash mismatch', result.stderr)

    def injection_command(self, *arguments):
        pwsh = shutil.which('pwsh')
        if not pwsh: self.skipTest('PowerShell is unavailable')
        return [pwsh, '-NoProfile', '-File', str(self.output/'inject-drivers.ps1'),
                '-Bundle', str(self.output), '-BootWim', str(self.root/'boot.wim'), *arguments]

    def test_automatic_injection_plan_blocks_incomplete_contract_without_wim_changes(self):
        self.fixture(); drivers.package(self.inputs, self.output)
        original = b'original boot image not a real WIM'; (self.root/'boot.wim').write_bytes(original)
        result = subprocess.run(self.injection_command('-PlanOnly'), capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        plan = json.loads(result.stdout)
        self.assertEqual(plan['selected'], [])
        self.assertIn('AppleDockChannel', [x['name'] for x in plan['blocked']])
        actual = subprocess.run(self.injection_command('-OutputDirectory', str(self.root/'serviced')),
                                capture_output=True, text=True)
        self.assertNotEqual(actual.returncode, 0)
        self.assertIn('No eligible driver', actual.stderr)
        self.assertEqual((self.root/'boot.wim').read_bytes(), original)
        self.assertFalse((self.root/'serviced').exists())

    def test_automatic_injection_plan_checks_complete_package_hashes(self):
        self.fixture(); drivers.package(self.inputs, self.output)
        (self.root/'boot.wim').write_bytes(b'original')
        (self.output/'AppleDockChannel/AppleDockChannel.sys').write_bytes(b'tampered')
        result = subprocess.run(self.injection_command('-PlanOnly'), capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Hash mismatch', result.stderr)

    def test_actual_servicing_function_commits_verified_indexes_and_discards_failed_add(self):
        self.fixture(); drivers.package(self.inputs, self.output)
        boot = self.root/'boot.wim'; boot.write_bytes(b'original')
        script = self.output/'inject-drivers.ps1'
        # Dot-source plan mode to exercise the actual servicing function on a
        # non-Windows host. Only DISM is mocked; no Windows servicing is claimed.
        harness = self.root/'transaction.ps1'
        harness.write_text(r'''
param($Script,$Bundle,$Boot)
. $Script -Bundle $Bundle -BootWim $Boot -PlanOnly > $null
$global:calls=@(); $global:failAdd=$false
function Invoke-J413Dism {
 param([string[]]$Arguments,[string]$Log)
 $global:calls += ($Arguments -join '|')
 if($Arguments -contains '/Get-WimInfo'){return 'Architecture : arm64'}
 if($Arguments -contains '/Add-Driver' -and $global:failAdd){throw 'simulated add failure'}
 if($Arguments -contains '/Get-Drivers'){return 'Original File Name : AppleDockChannel.inf'}
 return ''
}
$packages=@([pscustomobject]@{name='AppleDockChannel';inf='AppleDockChannel.inf'})
Invoke-J413ImageServicing $Boot @(1,2) $packages 'mount' 'log'
if(@($global:calls | Where-Object {$_ -match '/Commit'}).Count -ne 2){throw 'Indexes not committed'}
if(@($global:calls | Where-Object {$_ -match '/Discard'}).Count){throw 'Successful run discarded'}
$global:calls=@();$global:failAdd=$true
try {Invoke-J413ImageServicing $Boot @(2) $packages 'mount' 'log';throw 'Failure lost'}
catch {if($_.Exception.Message -ne 'simulated add failure'){throw}}
if(@($global:calls | Where-Object {$_ -match '/Discard'}).Count -ne 1){throw 'Failed mount not discarded'}
if(@($global:calls | Where-Object {$_ -match '/Commit'}).Count){throw 'Partial image committed'}
'Actual servicing function regression passed; DISM mocked.'
''')
        result = subprocess.run([shutil.which('pwsh'), '-NoProfile', '-File', str(harness),
                                 str(script), str(self.output), str(boot)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('regression passed', result.stdout)
        self.assertEqual(boot.read_bytes(), b'original')
