"""Run the actual J413 menu with synthetic console, discovery and timer events."""
import unittest
import test_j413_efi_discovery as discovery


class BootMenuTests(unittest.TestCase):
    run_c = discovery.EfiDiscoveryTests.run_c

    def test_menu_uses_30_second_deadline_and_accepts_usb_internal_and_late_media(self):
        header = (discovery.HEADER.parent / "J413BootMenu.h").read_text()
        self.run_c(discovery.PRELUDE.replace(
            "services={locate,protocol}", "files={locate,protocol}"
        ).replace("#define gBS (&services)", "#define gBS (&files)") +
            discovery.HEADER.read_text() + r'''
#undef gBS
#define EVT_TIMER 1
#define TPL_CALLBACK 8
#define TimerRelative 0
#define TimerPeriodic 1
#define EFI_DEVICE_ERROR 7
typedef void *EFI_EVENT;
typedef struct { CHAR16 UnicodeChar; } EFI_INPUT_KEY;
typedef struct INPUT EFI_SIMPLE_TEXT_INPUT_PROTOCOL;
struct INPUT {
  EFI_EVENT WaitForKey;
  EFI_STATUS (*ReadKeyStroke)(EFI_SIMPLE_TEXT_INPUT_PROTOCOL *, EFI_INPUT_KEY *);
};
static int created, closed, waits, clear_count, mode, timer_calls, choose_internal_ready;
static EFI_STATUS key(EFI_SIMPLE_TEXT_INPUT_PROTOCOL *self, EFI_INPUT_KEY *value)
{
  assert(self != NULL);
  value->UnicodeChar = (mode == 1 || mode == 7) ? L'2' : mode == 2 ? L'i' : (mode == 3 || mode == 5) ? L'r' : L'\r';
  if (mode == 8 && waits == 1) value->UnicodeChar = L'1';
  if ((mode == 3 || mode == 5) && waits == 2) value->UnicodeChar = L'\r';
  return 0;
}
static EFI_SIMPLE_TEXT_INPUT_PROTOCOL input = {(void *)3, key};
struct OUTPUT { void (*ClearScreen)(struct OUTPUT *); };
static void clear(struct OUTPUT *self) { assert(self); clear_count++; }
static struct OUTPUT output = {clear};
static struct { struct OUTPUT *ConOut; EFI_SIMPLE_TEXT_INPUT_PROTOCOL *ConIn; } table = {&output,&input};
#define gST (&table)
static EFI_STATUS create(int type,int tpl,void *cb,void *ctx,EFI_EVENT *event)
{
  assert(type==EVT_TIMER && tpl==TPL_CALLBACK && !cb && !ctx);
  *event = (void *)(uintptr_t)++created; return 0;
}
static EFI_STATUS timer(EFI_EVENT event,int type,UINT64 value)
{
  timer_calls++;
  if(event==(void *)1) assert(type==TimerRelative && value==300000000);
  else assert(event==(void *)2 && type==TimerPeriodic && value==10000000);
  return mode==6 ? EFI_DEVICE_ERROR : 0;
}
static EFI_STATUS wait_mock(UINTN count,EFI_EVENT *events,UINTN *selected)
{
  assert(count==(table.ConIn ? 3U : 2U) && events[0]==(void *)1 && events[1]==(void *)2);
  waits++;
  if (mode == 4 && waits == 1) { roots[1].children=first; roots[1].count=1; *selected=1; }
  else if (mode == 7 && waits == 1) { media=3; *selected=1; }
  else if (mode == 8 && waits == 1) { media=2; *selected=2; }
  else if (mode == 9 && waits <= 3) {
    if (waits==1) locate_error=EFI_DEVICE_ERROR;
    if (waits==2) { locate_error=0; assert(mEfiCount==2 && clear_count==1); }
    if (waits==3) { media=0; assert(mEfiCount==2 && clear_count==1); }
    *selected=1;
  }
  else if (mode == 9) { assert(mEfiCount==0 && clear_count==2); *selected=0; }
  else if (mode == 10) { locate_error=EFI_DEVICE_ERROR; *selected=0; }
  else if (mode == 0 || mode == 4) *selected=0;
  else if (mode == 5 && waits == 1) { roots[1].children=second; *selected=2; }
  else *selected=2;
  return 0;
}
static EFI_STATUS close_event(EFI_EVENT event) { assert(event==(void *)1 || event==(void *)2); closed++;return 0; }
static struct {
 EFI_STATUS (*CreateEvent)(int,int,void*,void*,EFI_EVENT*);
 EFI_STATUS (*SetTimer)(EFI_EVENT,int,UINT64);
 EFI_STATUS (*WaitForEvent)(UINTN,EFI_EVENT*,UINTN*);
 EFI_STATUS (*CloseEvent)(EFI_EVENT);
 EFI_STATUS (*HandleProtocol)(EFI_HANDLE,int*,VOID**);
} menu_services={create,timer,wait_mock,close_event,protocol};
#define gBS (&menu_services)
static int mJ413DirectSetupGuid;
static EFI_STATUS J413FindSetupPartition(const int *guid,EFI_HANDLE *handle)
{
  assert(guid==&mJ413DirectSetupGuid);
  if (!choose_internal_ready) return EFI_NOT_FOUND;
  *handle=(void *)1;return 0;
}
static EFI_DEVICE_PATH_PROTOCOL *DevicePathFromHandle(EFI_HANDLE handle) { assert(handle);return NULL; }
static CHAR16 *ConvertDevicePathToText(EFI_DEVICE_PATH_PROTOCOL *path,int display,int shortcuts)
{ assert(path&&!display&&!shortcuts);return NULL; }
''' + header + r'''
static void reset(int which)
{
  assert(!allocations && opens==closes);
  media=3;locate_error=0;
  mode=which;created=closed=waits=clear_count=timer_calls=choose_internal_ready=0;
  table.ConIn = mode==0 || mode==4 ? NULL : &input;
  roots[0].children=first;roots[0].count=1;
  roots[1].children=first;roots[1].count=1;
  mEfiScanned=FALSE;mEfiOfferedCount=mEfiCount=0;
}
static void drain(void)
{
  EFI_BOOT_MANAGER_LOAD_OPTION o;
  while (J413NextEfiOption(&o)==EFI_SUCCESS) {}
  assert(!allocations);
}
int main(void)
{
  EFI_BOOT_MANAGER_LOAD_OPTION o;
  reset(0);assert(!J413BootMenu() && waits==1 && closed==2 && timer_calls==2);drain();
  reset(1);assert(!J413BootMenu() && J413NextEfiOption(&o)==0 && o.Handle==(void*)2);drain();
  reset(2);choose_internal_ready=1;assert(J413BootMenu() && closed==2);drain();
  reset(3);assert(!J413BootMenu() && waits==2 && clear_count==2 && closed==2);drain();
  reset(4);roots[0].children=second;roots[1].children=second;
  assert(!J413BootMenu() && waits==2 && clear_count==2 && J413NextEfiOption(&o)==0 && o.Handle==(void*)2);drain();
  reset(5);assert(!J413BootMenu() && waits==2 && clear_count==2);
  assert(J413NextEfiOption(&o)==0 && o.Handle==(void*)1 && J413NextEfiOption(&o)==EFI_NOT_FOUND);drain();
  reset(6);assert(!J413BootMenu() && !waits && created==closed);drain();
  reset(7);media=1;
  int before=opens;
  assert(!J413BootMenu() && waits==2 && clear_count==2 && opens-before==4);
  assert(J413NextEfiOption(&o)==0 && o.Handle==(void*)2);drain();
  reset(8);
  assert(!J413BootMenu() && waits==2 && clear_count==2);
  assert(J413NextEfiOption(&o)==0 && o.Handle==(void*)2);drain();
  reset(9);
  assert(!J413BootMenu() && waits==4 && J413NextEfiOption(&o)==EFI_NOT_FOUND);drain();
  reset(10);
  assert(!J413BootMenu() && waits==1 && mEfiCount==2 && J413NextEfiOption(&o)==0);drain();
  return 0;
}
''')
