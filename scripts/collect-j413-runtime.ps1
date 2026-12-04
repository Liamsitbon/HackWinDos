# Collect Windows hardware enumeration and power diagnostics without changing any devices.
# Run from the installed Windows desktop on J413.
[CmdletBinding()]
param(
    [Parameter(Mandatory)]
    [string]$OutputPath
)

$ErrorActionPreference = 'Stop'

function Get-EvidenceSection {
    param([scriptblock]$Query)
    try {
        $items = @(& $Query)
        [ordered]@{ Status = 'queried'; Result = $items }
    } catch {
        [ordered]@{ Status = 'unavailable'; Error = $_.Exception.Message }
    }
}

function Get-PowerReport {
    param([string[]]$Argument)
    $lines = @(& powercfg.exe @Argument)
    if ($LASTEXITCODE -ne 0) {
        throw "powercfg $Argument returned exit code $LASTEXITCODE"
    }
    $lines
}

function Get-UsbBindings {
    Get-CimInstance -ClassName Win32_PnPEntity -Filter 'Present = TRUE' | ForEach-Object {
        $role = switch -Regex ($_.Service) {
            '^USBXHCI$' { 'xHCI controller' }
            '^USBHUB3$' { 'USB hub' }
            '^USBSTOR$' { 'Bulk-Only storage' }
            '^UASPStor$' { 'UASP storage' }
        }
        $isAppleController = $_.PNPDeviceID -match '^ACPI\\PNP0D15\\' -or
            @($_.HardwareID) -contains 'ACPI\PNP0D15' -or
            @($_.HardwareID) -contains 'ACPI\VEN_PNP&DEV_0D15'
        if ($isAppleController) {
            $role = 'ACPI PNP0D15 controller'
        } elseif (!$role -and ($_.PNPClass -in @('USB', 'USBDevice') -or $_.PNPDeviceID -match '^USB\\')) {
            $role = 'USB device'
        }
        if ($role) {
            [pscustomobject]@{
                Role = $role
                Class = $_.PNPClass
                Service = $_.Service
                Status = $_.Status
                ProblemCode = $_.ConfigManagerErrorCode
            }
        }
    }
}

if ($env:OS -ne 'Windows_NT') {
    throw 'Run this evidence collector on the installed Windows system.'
}

$report = [ordered]@{
    CollectedUtc = [DateTime]::UtcNow.ToString('o')
    EvidenceScope = 'Enumeration and current configuration only. Perform the physical checks separately.'
    Windows = Get-EvidenceSection {
        Get-CimInstance -ClassName Win32_OperatingSystem |
            Select-Object Caption, Version, BuildNumber, OSArchitecture
    }
    Processors = Get-EvidenceSection {
        Get-CimInstance -ClassName Win32_Processor |
            Select-Object Architecture, NumberOfCores, NumberOfLogicalProcessors
    }
    DeviceDrivers = Get-EvidenceSection {
        Get-CimInstance -ClassName Win32_PnPSignedDriver | Where-Object {
            $_.DeviceClass -in @('DISPLAY', 'NET', 'BLUETOOTH', 'MEDIA', 'SYSTEM',
                'USB', 'DISKDRIVE', 'SCSIADAPTER', 'HIDCLASS', 'BATTERY', 'BIOMETRIC', 'CAMERA')
        } | Select-Object DeviceName, DeviceClass, DriverVersion, InfName, IsSigned
    }
    Devices = Get-EvidenceSection {
        Get-PnpDevice -PresentOnly | Where-Object {
            $_.Status -ne 'OK' -or $_.Class -in @(
                'Net', 'Bluetooth', 'MEDIA', 'AudioEndpoint', 'HIDClass',
                'Keyboard', 'Mouse', 'USB', 'USBDevice', 'DiskDrive',
                'SCSIAdapter', 'Battery', 'Camera', 'Image', 'Biometric',
                'Display', 'Monitor', 'System', 'Firmware', 'USBConnectorManager'
            )
        } | Select-Object Class, FriendlyName, Status, Problem
    }
    UsbBindings = Get-EvidenceSection { Get-UsbBindings }
    NetworkAdapters = Get-EvidenceSection {
        Get-NetAdapter | Select-Object InterfaceDescription, Status, LinkSpeed, HardwareInterface
    }
    SoundDevices = Get-EvidenceSection {
        Get-CimInstance -ClassName Win32_SoundDevice |
            Select-Object Name, Status, ConfigManagerErrorCode
    }
    Battery = Get-EvidenceSection {
        Get-CimInstance -ClassName Win32_Battery |
            Select-Object BatteryStatus, EstimatedChargeRemaining
    }
    Displays = Get-EvidenceSection {
        Get-CimInstance -ClassName Win32_VideoController |
            Select-Object Name, Status, DriverVersion, CurrentHorizontalResolution,
                CurrentVerticalResolution, CurrentRefreshRate
    }
    Disks = Get-EvidenceSection {
        Get-Disk | Select-Object BusType, PartitionStyle, OperationalStatus, HealthStatus,
            LogicalSectorSize, PhysicalSectorSize, IsBoot, IsSystem
    }
    Volumes = Get-EvidenceSection {
        Get-Volume | Select-Object FileSystem, DriveType, OperationalStatus, HealthStatus
    }
    PowerRequests = Get-EvidenceSection { Get-PowerReport '/requests' }
    WakeArmed = Get-EvidenceSection { Get-PowerReport @('/devicequery', 'wake_armed') }
    SleepStates = Get-EvidenceSection { Get-PowerReport '/a' }
    LastWake = Get-EvidenceSection { Get-PowerReport '/lastwake' }
    LastPowerEvents = Get-EvidenceSection {
        Get-WinEvent -FilterHashtable @{
            LogName = 'System'
            ProviderName = @('Microsoft-Windows-Kernel-Power', 'Microsoft-Windows-Power-Troubleshooter')
            Id = @(1, 42, 107, 506, 507)
            StartTime = (Get-Date).AddDays(-7)
        } -MaxEvents 20 | Select-Object Id, ProviderName, TimeCreated, LevelDisplayName
    }
}
$json = $report | ConvertTo-Json -Depth 7
$destination = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($OutputPath)
[System.IO.File]::WriteAllText($destination, $json + [Environment]::NewLine)
Write-Output $destination
