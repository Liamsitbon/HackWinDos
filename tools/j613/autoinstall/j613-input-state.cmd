@echo off
rem Called by j613-input-diag.cmd: append the J613 input state to %1, labelled %2,
rem WINSRC drive %3. Read-only.
setlocal
set O=%~1
set W=%~3
echo. >> "%O%"
echo ==================== %~2 %time% >> "%O%"
echo ---- APPL0613 device (driver, stack, problem) >> "%O%"
pnputil /enum-devices /deviceid "ACPI\APPL0613" /drivers /stack >> "%O%" 2>&1
pnputil /enum-devices /instanceid "ACPI\APPL0613\0" /drivers /stack >> "%O%" 2>&1
echo ---- AppleMtpInput start record (driver writes Avhd* at every start; see README-J613.md) >> "%O%"
echo AvhdStartReason: 0 ok, 1 no resources, 2 no memory range, 3 no range is the AVHD page, 4 range too small, 5 MmMapIoSpaceEx failed, 6 MAGIC is not m1n1's, 7 bad VERSION, 8 start did not finish >> "%O%"
echo AvhdStartFlags (hex bits): 1 count mismatch, 2 type mismatch, 4 MemoryLarge, 8 IPA only in translated, 10 other address, 20 no interrupt (polling), 40 extra interrupts, 80 extra memory, 100 MSI, 200 other descriptors, 400 over 8 descriptors >> "%O%"
echo Avhd{Raw,Trans}N: Type = type + share*0x100 + flags*0x10000 (3 memory, 7 memory large, 2 interrupt: Start = vector, Length = level) >> "%O%"
echo AvhdTransportStatus: NTSTATUS of the transport start in D0; 0xffffffff = never reached (interrupt connect / D0 failed) >> "%O%"
reg query "HKLM\SYSTEM\CurrentControlSet\Enum\ACPI\APPL0613" /s /f Avhd >> "%O%" 2>&1
reg query "HKLM\SYSTEM\CurrentControlSet\Services\AppleMtpInput\Parameters" /f Avhd >> "%O%" 2>&1
pnputil /enum-devices /deviceid "ACPI\APPL0613" /resources >> "%O%" 2>&1
echo ---- HID devices (VHF children: keyboard, touch pad) >> "%O%"
pnputil /enum-devices /class HIDClass >> "%O%" 2>&1
pnputil /enum-devices /class Keyboard >> "%O%" 2>&1
pnputil /enum-devices /class Mouse >> "%O%" 2>&1
echo ---- devices with problems >> "%O%"
pnputil /enum-devices /problem >> "%O%" 2>&1
echo ---- third-party driver packages >> "%O%"
pnputil /enum-drivers >> "%O%" 2>&1
echo ---- services >> "%O%"
sc query AppleMtpInput >> "%O%" 2>&1
sc qc AppleMtpInput >> "%O%" 2>&1
sc query vhf >> "%O%" 2>&1
echo ---- registry >> "%O%"
reg query "HKLM\SYSTEM\CurrentControlSet\Enum\ACPI\APPL0613" /s >> "%O%" 2>&1
reg query "HKLM\SYSTEM\CurrentControlSet\Services\AppleMtpInput" /s >> "%O%" 2>&1
echo ---- AppleInputDiag >> "%O%"
if exist "%W%\AppleInputDiag.exe" ("%W%\AppleInputDiag.exe" status >> "%O%" 2>&1) else (echo AppleInputDiag.exe not on WINSRC >> "%O%")
echo ---- setupapi.dev.log >> "%O%"
findstr /n /i /c:"APPL0613" /c:"applemtpinput" "%SystemRoot%\INF\setupapi.dev.log" >> "%O%" 2>&1
echo ---- Code Integrity events (newest first) >> "%O%"
wevtutil qe Microsoft-Windows-CodeIntegrity/Operational /c:15 /rd:true /f:text >> "%O%" 2>&1
echo ---- Kernel-PnP configuration events (newest first) >> "%O%"
wevtutil qe Microsoft-Windows-Kernel-PnP/Configuration /c:30 /rd:true /f:text >> "%O%" 2>&1
exit /b 0
