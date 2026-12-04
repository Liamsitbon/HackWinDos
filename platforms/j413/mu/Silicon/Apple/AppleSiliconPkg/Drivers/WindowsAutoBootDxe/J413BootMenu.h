/** @file J413 preboot console selection with a bounded USB discovery window.
    SPDX-License-Identifier: BSD-2-Clause-Patent **/
#ifndef J413_BOOT_MENU_H
#define J413_BOOT_MENU_H
#define J413_MENU_SECONDS 30
#define J413_MENU_USB_ROWS 9
#define J413_SECOND_100NS 10000000ULL

STATIC VOID J413DrawBootMenu(BOOLEAN InternalSeen)
{
  J413_EFI_CANDIDATE *Item = mEfiHead;
  gST->ConOut->ClearScreen(gST->ConOut);
  Print(L"UEFI BOOT\r\n\r\n");
  for (UINTN Number = 1; Item != NULL && Number <= J413_MENU_USB_ROWS; Number++, Item = Item->Next) {
    EFI_DEVICE_PATH_PROTOCOL *Path = DevicePathFromHandle(Item->Handle);
    CHAR16 *Text = Path == NULL ? NULL : ConvertDevicePathToText(Path, FALSE, FALSE);
    Print(L"  %u  USB   %s\r\n", Number, Item->Path);
    if (Text != NULL) {
      Print(L"     %.54s\r\n", Text);
      FreePool(Text);
    }
  }
  if (mEfiHead == NULL) Print(L"  USB   No ARM64 loader detected yet\r\n");
  if (Item != NULL) Print(L"  Additional USB loaders are tried automatically if needed.\r\n");
  Print(L"  I  Internal storage   %s\r\n",
        InternalSeen ? L"EFI loader detected" : L"probe configured Windows Setup partition");
  Print(L"\r\nNumber or I to select | Enter for Auto | R to rescan\r\n");
  Print(L"Auto in %u seconds from first display: USB first, then internal storage.\r\n",
        J413_MENU_SECONDS);
}

STATIC BOOLEAN J413MenuInternalReady(VOID)
{
  EFI_HANDLE Selected;
  EFI_SIMPLE_FILE_SYSTEM_PROTOCOL *Fs = NULL;
  EFI_FILE_PROTOCOL *Root = NULL;
  CHAR16 Path[J413_EFI_MAX_PATH] = L"\\EFI\\BOOT\\BOOTAA64.EFI";
  if (EFI_ERROR(J413FindSetupPartition(&mJ413DirectSetupGuid, &Selected)) ||
      EFI_ERROR(gBS->HandleProtocol(Selected, &gEfiSimpleFileSystemProtocolGuid, (VOID **)&Fs)) ||
      Fs == NULL || EFI_ERROR(Fs->OpenVolume(Fs, &Root)) || Root == NULL) return FALSE;
  BOOLEAN Ready = J413EfiApplication(Root, Path);
  Root->Close(Root);
  return Ready;
}

STATIC VOID J413RefreshBootMenuUsb(VOID)
{
  BOOLEAN Changed;
  (VOID)J413DiscoverEfiOptions(TRUE, &Changed);
}

// Return TRUE for an explicit internal choice. USB choices reorder the
// ephemeral queue. The original BDS path still validates and boots the image.
STATIC BOOLEAN J413BootMenu(VOID)
{
  EFI_EVENT Events[3] = {NULL, NULL, NULL};
  EFI_SIMPLE_TEXT_INPUT_PROTOCOL *Input = gST->ConIn;
  BOOLEAN Internal = FALSE;
  BOOLEAN SelectedUsb = FALSE;
  BOOLEAN InternalSeen = J413MenuInternalReady();
  EFI_STATUS Status;
  (VOID)J413ScanEfiOptions();
  J413DrawBootMenu(InternalSeen);

  Status = gBS->CreateEvent(EVT_TIMER, TPL_CALLBACK, NULL, NULL, &Events[0]);
  if (EFI_ERROR(Status)) return FALSE;
  Status = gBS->SetTimer(Events[0], TimerRelative, J413_MENU_SECONDS * J413_SECOND_100NS);
  if (EFI_ERROR(Status)) goto Done;
  Status = gBS->CreateEvent(EVT_TIMER, TPL_CALLBACK, NULL, NULL, &Events[1]);
  if (EFI_ERROR(Status)) goto Done;
  Status = gBS->SetTimer(Events[1], TimerPeriodic, J413_SECOND_100NS);
  if (EFI_ERROR(Status)) goto Done;
  if (Input != NULL && Input->ReadKeyStroke != NULL) Events[2] = Input->WaitForKey;

  for (;;) {
    UINTN Event;
    Status = gBS->WaitForEvent(Events[2] == NULL ? 2 : 3, Events, &Event);
    if (EFI_ERROR(Status) || Event == 0) break;
    if (Event == 1) {
      BOOLEAN Changed;
      (VOID)J413DiscoverEfiOptions(FALSE, &Changed);
      if (Changed) J413DrawBootMenu(InternalSeen);
      continue;
    }
    EFI_INPUT_KEY Key;
    if (EFI_ERROR(Input->ReadKeyStroke(Input, &Key))) continue;
    if (Key.UnicodeChar == L'\r') break;
    if (Key.UnicodeChar == L'i' || Key.UnicodeChar == L'I') {
      Internal = TRUE;
      break;
    }
    if (Key.UnicodeChar == L'r' || Key.UnicodeChar == L'R') {
      J413RefreshBootMenuUsb();
      InternalSeen = J413MenuInternalReady();
      J413DrawBootMenu(InternalSeen);
      continue;
    }
    if (Key.UnicodeChar >= L'1' && Key.UnicodeChar <= L'0' + J413_MENU_USB_ROWS &&
        (UINTN)(Key.UnicodeChar - L'0') <= mEfiCount) {
      UINTN Index = (UINTN)(Key.UnicodeChar - L'1');
      J413_EFI_CANDIDATE *Item = mEfiHead;
      for (UINTN Row = 0; Row < Index; Row++) Item = Item->Next;
      EFI_HANDLE Chosen = Item->Handle;
      BOOLEAN Changed;
      Status = J413DiscoverEfiOptions(FALSE, &Changed);
      if (Changed) J413DrawBootMenu(InternalSeen);
      if (EFI_ERROR(Status)) continue;
      // Resolve against the handle the user saw, even if earlier rows moved.
      Index = 0;
      for (Item = mEfiHead; Item != NULL && Item->Handle != Chosen; Item = Item->Next) Index++;
      if (Item == NULL) continue;
      J413PreferEfiOption(Index);
      SelectedUsb = TRUE;
      break;
    }
  }

Done:
  if (Events[1] != NULL) gBS->CloseEvent(Events[1]);
  gBS->CloseEvent(Events[0]);
  // Auto rechecks media that changed while the menu was open.
  if (!Internal && !SelectedUsb) J413RefreshBootMenuUsb();
  return Internal;
}
#endif
