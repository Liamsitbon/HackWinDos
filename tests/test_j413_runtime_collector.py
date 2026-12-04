import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class RuntimeCollectorTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which("pwsh"), "PowerShell unavailable")
    def test_reports_topology_drivers_and_volumes_independently(self):
        with tempfile.TemporaryDirectory() as tmp:
            script = Path(tmp) / 'test.ps1'
            script.write_text(r'''
param([string]$Root)
$ErrorActionPreference = 'Stop'
$env:OS = 'Windows_NT'
function Get-CimInstance {
    param($ClassName, $Filter)
    switch ($ClassName) {
        'Win32_Processor' {
            [pscustomobject]@{ Architecture = 12; NumberOfCores = 8; NumberOfLogicalProcessors = 8 }
        }
        'Win32_PnPEntity' {
            if ($Filter -ne 'Present = TRUE') { throw 'expected current device inventory' }
            [pscustomobject]@{ PNPDeviceID = 'ACPI\PNP0D15\private-id'; Service = $null; ConfigManagerErrorCode = 28 }
            [pscustomobject]@{ PNPDeviceID = 'USB\ROOT_HUB30\private-id'; Service = 'USBHUB3'; ConfigManagerErrorCode = 0 }
            [pscustomobject]@{ PNPDeviceID = 'USB\VID_FAKE\private-id'; Service = 'UASPStor'; ConfigManagerErrorCode = 10 }
            [pscustomobject]@{ PNPDeviceID = 'USB\VID_FAKE\private-id'; Service = 'USBSTOR'; ConfigManagerErrorCode = 0 }
            [pscustomobject]@{ PNPDeviceID = 'PCI\private-id'; Service = 'irrelevant'; ConfigManagerErrorCode = 0 }
        }
        'Win32_PnPSignedDriver' {
            [pscustomobject]@{ DeviceName = 'Test'; DeviceClass = 'NET'; IsSigned = $true; DeviceID = 'private-id' }
            [pscustomobject]@{ DeviceName = 'Excluded'; DeviceClass = 'OTHER'; IsSigned = $false }
        }
    }
}
function Get-PnpDevice { param([switch]$PresentOnly) }
function Get-NetAdapter { }
function Get-Disk { }
function Get-WinEvent { param($FilterHashtable, $MaxEvents) }
function powercfg.exe { $global:LASTEXITCODE = 0; "$args" }
Remove-Item Env:J413_TEST_FAIL_VOLUME -ErrorAction SilentlyContinue
function Get-Volume {
    if ($env:J413_TEST_FAIL_VOLUME) { throw 'mock volume failure' }
    [pscustomobject]@{ FileSystem = 'NTFS'; DriveType = 'Fixed'; HealthStatus = 'Healthy'; UniqueId = 'private-id' }
}
$collector = Join-Path $Root 'scripts/collect-j413-runtime.ps1'
$outputPath = Join-Path $PSScriptRoot 'evidence.json'
& $collector -OutputPath $outputPath
$text = Get-Content -Raw $outputPath
$report = $text | ConvertFrom-Json
if ($report.Processors.Result[0].NumberOfLogicalProcessors -ne 8 -or
    $report.DeviceDrivers.Result.Count -ne 1 -or !$report.DeviceDrivers.Result[0].IsSigned -or
    $report.UsbBindings.Result.Count -ne 4 -or
    $report.UsbBindings.Result[0].Role -ne 'ACPI PNP0D15 controller' -or
    $report.UsbBindings.Result[0].ProblemCode -ne 28 -or
    $report.UsbBindings.Result[1].Role -ne 'USB hub' -or
    $report.UsbBindings.Result[2].Role -ne 'UASP storage' -or
    $report.UsbBindings.Result[2].ProblemCode -ne 10 -or
    $report.UsbBindings.Result[3].Role -ne 'Bulk-Only storage' -or
    $report.Volumes.Result[0].FileSystem -ne 'NTFS' -or $text -match 'private-id') {
    throw 'hardware evidence fields did not match the fixture'
}
$env:J413_TEST_FAIL_VOLUME = '1'
& $collector -OutputPath $outputPath
$report = Get-Content -Raw $outputPath | ConvertFrom-Json
if ($report.Volumes.Status -ne 'unavailable' -or $report.Volumes.Error -ne 'mock volume failure' -or
    $report.UsbBindings.Status -ne 'queried' -or $report.Processors.Status -ne 'queried' -or $report.DeviceDrivers.Status -ne 'queried') {
    throw 'an unavailable volume query suppressed independent evidence'
}
''')
            subprocess.run(
                ['pwsh', '-NoLogo', '-NoProfile', '-File', str(script), str(ROOT)],
                check=True, timeout=25,
            )
