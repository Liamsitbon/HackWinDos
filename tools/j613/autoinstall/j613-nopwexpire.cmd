@echo off
rem J613: local passwords never expire. Windows asked for a new password at sign-in
rem ("password has expired or been changed"), which breaks the autologon of the
rem passwordless "User" account while there is no working keyboard in Windows.
rem Cause: the install set the password while the guest clock read 2024-04; the real
rem clock (build 47+) makes it ~2.5 years old, past Windows' 42-day default.
rem Runs ONCE at boot as SYSTEM from the j613-jobs mailbox. Startup scripts run in the
rem background next to the autologon by default, so in the boot that runs this job the
rem autologon may still fail: the NEXT boot gets in (or boot this one with `j613 clock off`).
rem It also turns on "Always wait for the network at computer startup and logon", so
rem later mailbox jobs finish before the autologon.
rem Output: <WINSRC>\j613-jobs\nopwexpire.txt
setlocal
set O=%~dp0nopwexpire.txt
echo ==== J613 nopwexpire %date% %time% > "%O%"
echo ---- signed-in sessions right now (empty = the job ran before the autologon) >> "%O%"
tasklist /fi "imagename eq explorer.exe" /nh >> "%O%" 2>&1
net accounts /maxpwage:unlimited >> "%O%" 2>&1
net user User /logonpasswordchg:no /expires:never >> "%O%" 2>&1
powershell -NoProfile -ExecutionPolicy Bypass -Command "Get-LocalUser | Where-Object Enabled | ForEach-Object { Set-LocalUser -Name $_.Name -PasswordNeverExpires $true; $_.Name + ': password never expires' }" >> "%O%" 2>&1
reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows NT\CurrentVersion\Winlogon" /v SyncForegroundPolicy /t REG_DWORD /d 1 /f >> "%O%" 2>&1
echo ---- check >> "%O%"
net accounts >> "%O%" 2>&1
net user User >> "%O%" 2>&1
reg query "HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon" /v AutoAdminLogon >> "%O%" 2>&1
reg query "HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon" /v DefaultUserName >> "%O%" 2>&1
reg query "HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon" /v AutoLogonCount >> "%O%" 2>&1
echo ==== done %date% %time% >> "%O%"
exit /b 0
