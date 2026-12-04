# x86Support, Rosetta and Windows on Arm

Measured on Mac14,2, macOS build `26C5056a`. This record lists regular files
and symlinks, including hidden entries, from the named system roots below.
Symlink targets are listed without traversal. Build-specific cache contents
and personal app translations are outside the capture.

## macOS execution

1. A Mach-O may advertise an x86_64 CPU slice. On the measured Mac,
   `arch -x86_64 /usr/bin/uname -m` returned `x86_64`.
2. Apple documents that the kernel hands control to the Rosetta runtime on
   launch. The JIT path translates x86_64 instructions as the process runs.
   The AOT path can reuse a translated artifact prepared ahead of execution.
3. The AOT service stores signed results in a protected data vault and
   associates a translation with the original program. Path existence alone
   does not tell which path a particular process used.
4. Translated code still uses macOS system APIs, Mach-O loading, the macOS
   dynamic linker and Apple frameworks. `x86Support` contains compatibility
   framework metadata and resources. This listing cannot attribute every
   library implementation to an on-disk framework or a shared cache.
5. `/Library/Apple/usr/libexec/oah/runtime`, `debugserver` and `translate_tool`
   point into `/usr/libexec/rosetta`. The installed package receipt is
   `com.apple.pkg.RosettaUpdateAuto`. `/private/var/db/oah` exists and is owned
   by `_oahd`. Its cache contents were not collected. The local
   `RosettaLinux/rosetta` and `RosettaLinux/rosettad` binaries are ARM64 ELF.
   `libRosettaRuntime` was identified as ARM64 Mach-O.

[Apple's Rosetta architecture and signing model](https://support.apple.com/en-au/guide/security/secebb113be1/web)

## Windows adaptation

Windows 11 on Arm implements user-mode x86 and x64 emulation. Prism in Windows
11 24H2 translates Windows application code while the process uses Windows APIs.
Kernel drivers still need ARM64 builds and matching devices. GPU acceleration
still depends on the native WDDM driver. An Intel Windows installer or x64 EFI
loader requires its own compatible CPU and firmware environment.

Use `python tools/windows_pe_arch.py PROGRAM.exe DRIVER.sys` to distinguish
a user-mode emulation candidate, a DLL, an EFI image or a driver candidate.
A compatible PE header leaves dependencies, signing, installation and runtime
behavior to be verified. First hardware check after Windows reaches the desktop
is a native ARM64 app followed by known x86 and x64 console apps on that same
Windows installation.

[Microsoft Windows on Arm emulation](https://learn.microsoft.com/en-us/windows/arm/apps-on-arm-x86-emulation)
[Microsoft ARM64 driver requirements](https://learn.microsoft.com/en-us/windows/arm/faq)

## What a shared translation design would need

Rosetta's JIT is integrated with Mach-O activation and macOS process
initialization. Its AOT artifacts are tied to the original image, macOS
code identity, and the signing and cache services described by Apple.
Windows loads PE images, wires imports and exceptions into its own
user-mode environment, and exposes an emulated processor through its own
APIs. Shared x86 instructions give the two translators a common input
language. Each OS also needs its own loader, calling convention, exception
handling, thread-local storage and process lifecycle. There is no public
translator interface joining the two products.

Windows already provides one supported way to mix translated and native
code in the same program. Build source-owned CPU-heavy modules as ARM64EC
while x64 plugins continue running under Prism in the same process. ARM64X
can package views for both ARM64 and x64/ARM64EC processes. A native ARM64
process needs its dependencies to offer the ARM64 view. The equivalent
compatibility exercise for a macOS app is a separate Mach-O program with
its own macOS APIs.

A first Windows measurement for J413 should record the Windows build and
process architecture with `IsWow64Process2`, then run the same deterministic
CPU workload as ARM64, x86 and x64 and verify matching output. Test the
ARM64EC host and x64-plugin path separately, and distinguish first-run and
warm-cache timings. This measures Prism and the Windows ABI on J413 once
the system boots. EFI, kernel and WDDM remain separate ARM64 components.

[Apple's JIT and AOT pipelines](https://support.apple.com/en-ca/guide/security-pdf/secebb113be1/1/web/1) · [Prism and WOW64](https://learn.microsoft.com/en-us/windows/arm/apps-on-arm-x86-emulation) · [Arm64EC](https://learn.microsoft.com/en-us/windows/arm/arm64ec) · [Arm64X](https://learn.microsoft.com/en-us/windows/arm/arm64x-pe)

## Checked against the staged Windows ARM64 image

The PE inspector follows the file-backed load-configuration entry to
recognize hybrid images. It reports the raw COFF machine separately from the
detected ABI. This matters because a valid ARM64X image can report ARM64 in
the COFF header, and an ARM64EC image can report AMD64 there. The driver
packaging gate requires plain ARM64. The inspector is a static classification
and does not verify signatures, imported modules or runtime support.

The existing Windows setup media provided the following local samples,
read from the EFI file and split installation image without running them.

| Path | COFF machine | Inspector result |
| --- | --- | --- |
| `EFI/BOOT/BOOTAA64.EFI` | ARM64 | EFI application |
| `Windows/System32/drivers/stornvme.sys` | ARM64 | Native ARM64 driver header |
| `Windows/System32/ntdll.dll`, `KernelBase.dll` | ARM64 | ARM64X |
| `Windows/SysWOW64/ntdll.dll` | x86 | x86 |
| `Windows/SyChpe32/ntdll.dll` | x86 | CHPE x86 |

[Microsoft PE format](https://learn.microsoft.com/en-us/windows/win32/debug/pe-format) · [LLVM COFF load configuration](https://github.com/llvm/llvm-project/blob/main/llvm/include/llvm/Object/COFF.h) · [LLD PE writer](https://github.com/llvm/llvm-project/blob/main/lld/COFF/Writer.cpp)

## Captured file inventory

181 entries across the selected roots. File values are byte counts.

| Path | Kind | Bytes or destination |
| --- | --- | --- |
| `/Library/Apple/usr/libexec/oah/RosettaLinux/rosetta` | file | `1726424` |
| `/Library/Apple/usr/libexec/oah/RosettaLinux/rosettad` | file | `393224` |
| `/Library/Apple/usr/libexec/oah/debugserver` | symlink | `/usr/libexec/rosetta/debugserver` |
| `/Library/Apple/usr/libexec/oah/libRosettaRuntime` | file | `461648` |
| `/Library/Apple/usr/libexec/oah/runtime` | symlink | `/usr/libexec/rosetta/runtime` |
| `/Library/Apple/usr/libexec/oah/translate_tool` | symlink | `/usr/libexec/rosetta/translate_tool` |
| `/Library/Apple/usr/share/rosetta/rosetta` | file | `64` |
| `/System/x86Support/System/Library/Frameworks/AVKit.framework/AVKit` | symlink | `Versions/Current/AVKit` |
| `/System/x86Support/System/Library/Frameworks/AVKit.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/AVKit.framework/Versions/A/Resources/Info.plist` | file | `1401` |
| `/System/x86Support/System/Library/Frameworks/AVKit.framework/Versions/A/Resources/version.plist` | file | `459` |
| `/System/x86Support/System/Library/Frameworks/AVKit.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/AVKit.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/AdSupport.framework/AdSupport` | symlink | `Versions/Current/AdSupport` |
| `/System/x86Support/System/Library/Frameworks/AdSupport.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/AdSupport.framework/Versions/A/Resources/Info.plist` | file | `1413` |
| `/System/x86Support/System/Library/Frameworks/AdSupport.framework/Versions/A/Resources/version.plist` | file | `459` |
| `/System/x86Support/System/Library/Frameworks/AdSupport.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/AdSupport.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/AddressBook.framework/AddressBook` | symlink | `Versions/Current/AddressBook` |
| `/System/x86Support/System/Library/Frameworks/AddressBook.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/AddressBook.framework/Versions/A/Resources/Info.plist` | file | `1435` |
| `/System/x86Support/System/Library/Frameworks/AddressBook.framework/Versions/A/Resources/version.plist` | file | `465` |
| `/System/x86Support/System/Library/Frameworks/AddressBook.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/AddressBook.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/AuthenticationServices.framework/AuthenticationServices` | symlink | `Versions/Current/AuthenticationServices` |
| `/System/x86Support/System/Library/Frameworks/AuthenticationServices.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/AuthenticationServices.framework/Versions/A/Resources/Info.plist` | file | `1340` |
| `/System/x86Support/System/Library/Frameworks/AuthenticationServices.framework/Versions/A/Resources/version.plist` | file | `457` |
| `/System/x86Support/System/Library/Frameworks/AuthenticationServices.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/AuthenticationServices.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/AutomaticAssessmentConfiguration.framework/AutomaticAssessmentConfiguration` | symlink | `Versions/Current/AutomaticAssessmentConfiguration` |
| `/System/x86Support/System/Library/Frameworks/AutomaticAssessmentConfiguration.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/AutomaticAssessmentConfiguration.framework/Versions/A/Resources/Info.plist` | file | `1482` |
| `/System/x86Support/System/Library/Frameworks/AutomaticAssessmentConfiguration.framework/Versions/A/Resources/version.plist` | file | `459` |
| `/System/x86Support/System/Library/Frameworks/AutomaticAssessmentConfiguration.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/AutomaticAssessmentConfiguration.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/BackgroundAssets.framework/BackgroundAssets` | symlink | `Versions/Current/BackgroundAssets` |
| `/System/x86Support/System/Library/Frameworks/BackgroundAssets.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/BackgroundAssets.framework/Versions/A/Resources/Info.plist` | file | `1434` |
| `/System/x86Support/System/Library/Frameworks/BackgroundAssets.framework/Versions/A/Resources/version.plist` | file | `459` |
| `/System/x86Support/System/Library/Frameworks/BackgroundAssets.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/BackgroundAssets.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/CloudKit.framework/CloudKit` | symlink | `Versions/Current/CloudKit` |
| `/System/x86Support/System/Library/Frameworks/CloudKit.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/CloudKit.framework/Versions/A/Resources/Info.plist` | file | `1410` |
| `/System/x86Support/System/Library/Frameworks/CloudKit.framework/Versions/A/Resources/version.plist` | file | `459` |
| `/System/x86Support/System/Library/Frameworks/CloudKit.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/CloudKit.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/Collaboration.framework/Collaboration` | symlink | `Versions/Current/Collaboration` |
| `/System/x86Support/System/Library/Frameworks/Collaboration.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/Collaboration.framework/Versions/A/Resources/Info.plist` | file | `1425` |
| `/System/x86Support/System/Library/Frameworks/Collaboration.framework/Versions/A/Resources/version.plist` | file | `459` |
| `/System/x86Support/System/Library/Frameworks/Collaboration.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/Collaboration.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/Contacts.framework/Contacts` | symlink | `Versions/Current/Contacts` |
| `/System/x86Support/System/Library/Frameworks/Contacts.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/Contacts.framework/Versions/A/Resources/Info.plist` | file | `1410` |
| `/System/x86Support/System/Library/Frameworks/Contacts.framework/Versions/A/Resources/version.plist` | file | `459` |
| `/System/x86Support/System/Library/Frameworks/Contacts.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/Contacts.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/CoreLocation.framework/CoreLocation` | symlink | `Versions/Current/CoreLocation` |
| `/System/x86Support/System/Library/Frameworks/CoreLocation.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/CoreLocation.framework/Versions/A/Resources/Info.plist` | file | `1422` |
| `/System/x86Support/System/Library/Frameworks/CoreLocation.framework/Versions/A/Resources/version.plist` | file | `459` |
| `/System/x86Support/System/Library/Frameworks/CoreLocation.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/CoreLocation.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/CoreML.framework/CoreML` | symlink | `Versions/Current/CoreML` |
| `/System/x86Support/System/Library/Frameworks/CoreML.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/CoreML.framework/Versions/A/Resources/Info.plist` | file | `1404` |
| `/System/x86Support/System/Library/Frameworks/CoreML.framework/Versions/A/Resources/version.plist` | file | `459` |
| `/System/x86Support/System/Library/Frameworks/CoreML.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/CoreML.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/CoreWLAN.framework/CoreWLAN` | symlink | `Versions/Current/CoreWLAN` |
| `/System/x86Support/System/Library/Frameworks/CoreWLAN.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/CoreWLAN.framework/Versions/A/Resources/Info.plist` | file | `1410` |
| `/System/x86Support/System/Library/Frameworks/CoreWLAN.framework/Versions/A/Resources/version.plist` | file | `459` |
| `/System/x86Support/System/Library/Frameworks/CoreWLAN.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/CoreWLAN.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/DiscRecording.framework/DiscRecording` | symlink | `Versions/Current/DiscRecording` |
| `/System/x86Support/System/Library/Frameworks/DiscRecording.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/DiscRecording.framework/Versions/A/Resources/Info.plist` | file | `1437` |
| `/System/x86Support/System/Library/Frameworks/DiscRecording.framework/Versions/A/Resources/version.plist` | file | `461` |
| `/System/x86Support/System/Library/Frameworks/DiscRecording.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/DiscRecording.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/EventKit.framework/EventKit` | symlink | `Versions/Current/EventKit` |
| `/System/x86Support/System/Library/Frameworks/EventKit.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/EventKit.framework/Versions/A/Resources/Info.plist` | file | `1410` |
| `/System/x86Support/System/Library/Frameworks/EventKit.framework/Versions/A/Resources/version.plist` | file | `459` |
| `/System/x86Support/System/Library/Frameworks/EventKit.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/EventKit.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/ImageCaptureCore.framework/ImageCaptureCore` | symlink | `Versions/Current/ImageCaptureCore` |
| `/System/x86Support/System/Library/Frameworks/ImageCaptureCore.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/ImageCaptureCore.framework/Versions/A/Resources/Info.plist` | file | `1440` |
| `/System/x86Support/System/Library/Frameworks/ImageCaptureCore.framework/Versions/A/Resources/version.plist` | file | `465` |
| `/System/x86Support/System/Library/Frameworks/ImageCaptureCore.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/ImageCaptureCore.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/InputMethodKit.framework/InputMethodKit` | symlink | `Versions/Current/InputMethodKit` |
| `/System/x86Support/System/Library/Frameworks/InputMethodKit.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/InputMethodKit.framework/Versions/A/Resources/Info.plist` | file | `1438` |
| `/System/x86Support/System/Library/Frameworks/InputMethodKit.framework/Versions/A/Resources/version.plist` | file | `459` |
| `/System/x86Support/System/Library/Frameworks/InputMethodKit.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/InputMethodKit.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/MediaLibrary.framework/MediaLibrary` | symlink | `Versions/Current/MediaLibrary` |
| `/System/x86Support/System/Library/Frameworks/MediaLibrary.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/MediaLibrary.framework/Versions/A/Resources/Info.plist` | file | `1422` |
| `/System/x86Support/System/Library/Frameworks/MediaLibrary.framework/Versions/A/Resources/version.plist` | file | `459` |
| `/System/x86Support/System/Library/Frameworks/MediaLibrary.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/MediaLibrary.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/MediaPlayer.framework/MediaPlayer` | symlink | `Versions/Current/MediaPlayer` |
| `/System/x86Support/System/Library/Frameworks/MediaPlayer.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/MediaPlayer.framework/Versions/A/Resources/Info.plist` | file | `1429` |
| `/System/x86Support/System/Library/Frameworks/MediaPlayer.framework/Versions/A/Resources/version.plist` | file | `459` |
| `/System/x86Support/System/Library/Frameworks/MediaPlayer.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/MediaPlayer.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/NotificationCenter.framework/NotificationCenter` | symlink | `Versions/Current/NotificationCenter` |
| `/System/x86Support/System/Library/Frameworks/NotificationCenter.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/NotificationCenter.framework/Versions/A/Resources/Info.plist` | file | `1440` |
| `/System/x86Support/System/Library/Frameworks/NotificationCenter.framework/Versions/A/Resources/version.plist` | file | `459` |
| `/System/x86Support/System/Library/Frameworks/NotificationCenter.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/NotificationCenter.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/PDFKit.framework/PDFKit` | symlink | `Versions/Current/PDFKit` |
| `/System/x86Support/System/Library/Frameworks/PDFKit.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/PDFKit.framework/Versions/A/Resources/Info.plist` | file | `1404` |
| `/System/x86Support/System/Library/Frameworks/PDFKit.framework/Versions/A/Resources/version.plist` | file | `459` |
| `/System/x86Support/System/Library/Frameworks/PDFKit.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/PDFKit.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/Photos.framework/Photos` | symlink | `Versions/Current/Photos` |
| `/System/x86Support/System/Library/Frameworks/Photos.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/Photos.framework/Versions/A/Resources/Info.plist` | file | `1404` |
| `/System/x86Support/System/Library/Frameworks/Photos.framework/Versions/A/Resources/version.plist` | file | `459` |
| `/System/x86Support/System/Library/Frameworks/Photos.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/Photos.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/Quartz.framework/Versions/A/Frameworks/ImageKit.framework/ImageKit` | symlink | `Versions/Current/ImageKit` |
| `/System/x86Support/System/Library/Frameworks/Quartz.framework/Versions/A/Frameworks/ImageKit.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/Quartz.framework/Versions/A/Frameworks/ImageKit.framework/Versions/A/Resources/Info.plist` | file | `1410` |
| `/System/x86Support/System/Library/Frameworks/Quartz.framework/Versions/A/Frameworks/ImageKit.framework/Versions/A/Resources/version.plist` | file | `459` |
| `/System/x86Support/System/Library/Frameworks/Quartz.framework/Versions/A/Frameworks/ImageKit.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/Quartz.framework/Versions/A/Frameworks/ImageKit.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/QuickLook.framework/QuickLook` | symlink | `Versions/Current/QuickLook` |
| `/System/x86Support/System/Library/Frameworks/QuickLook.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/QuickLook.framework/Versions/A/Resources/Info.plist` | file | `1413` |
| `/System/x86Support/System/Library/Frameworks/QuickLook.framework/Versions/A/Resources/version.plist` | file | `459` |
| `/System/x86Support/System/Library/Frameworks/QuickLook.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/QuickLook.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/QuickLookUI.framework/QuickLookUI` | symlink | `Versions/Current/QuickLookUI` |
| `/System/x86Support/System/Library/Frameworks/QuickLookUI.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/QuickLookUI.framework/Versions/A/Resources/Info.plist` | file | `1428` |
| `/System/x86Support/System/Library/Frameworks/QuickLookUI.framework/Versions/A/Resources/version.plist` | file | `459` |
| `/System/x86Support/System/Library/Frameworks/QuickLookUI.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/QuickLookUI.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/SafariServices.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/SafariServices.framework/SafariServices` | symlink | `Versions/Current/SafariServices` |
| `/System/x86Support/System/Library/Frameworks/SafariServices.framework/Versions/A/Resources/Info.plist` | file | `1438` |
| `/System/x86Support/System/Library/Frameworks/SafariServices.framework/Versions/A/Resources/version.plist` | file | `459` |
| `/System/x86Support/System/Library/Frameworks/SafariServices.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/SafariServices.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/Social.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/Social.framework/Social` | symlink | `Versions/Current/Social` |
| `/System/x86Support/System/Library/Frameworks/Social.framework/Versions/A/Resources/Info.plist` | file | `1414` |
| `/System/x86Support/System/Library/Frameworks/Social.framework/Versions/A/Resources/version.plist` | file | `459` |
| `/System/x86Support/System/Library/Frameworks/Social.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/Social.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/SwiftUI.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/SwiftUI.framework/SwiftUI` | symlink | `Versions/Current/SwiftUI` |
| `/System/x86Support/System/Library/Frameworks/SwiftUI.framework/Versions/A/Resources/Info.plist` | file | `1407` |
| `/System/x86Support/System/Library/Frameworks/SwiftUI.framework/Versions/A/Resources/version.plist` | file | `459` |
| `/System/x86Support/System/Library/Frameworks/SwiftUI.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/SwiftUI.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/Vision.framework/Resources` | symlink | `Versions/Current/Resources` |
| `/System/x86Support/System/Library/Frameworks/Vision.framework/Versions/A/Resources/Info.plist` | file | `1402` |
| `/System/x86Support/System/Library/Frameworks/Vision.framework/Versions/A/Resources/version.plist` | file | `457` |
| `/System/x86Support/System/Library/Frameworks/Vision.framework/Versions/A/_CodeSignature/CodeResources` | file | `747` |
| `/System/x86Support/System/Library/Frameworks/Vision.framework/Versions/Current` | symlink | `A` |
| `/System/x86Support/System/Library/Frameworks/Vision.framework/Vision` | symlink | `Versions/Current/Vision` |
| `/usr/libexec/rosetta/debugserver` | file | `863328` |
| `/usr/libexec/rosetta/oahd` | file | `343152` |
| `/usr/libexec/rosetta/oahd-helper` | file | `142624` |
| `/usr/libexec/rosetta/oahd-root-helper` | file | `221200` |
| `/usr/libexec/rosetta/runtime` | file | `231808` |
| `/usr/libexec/rosetta/translate_tool` | file | `217472` |
