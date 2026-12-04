"""Execute USB boundary reporting without hardware access or extra binding."""
from pathlib import Path
import unittest
import test_j413_efi_discovery as discovery
ROOT = Path(__file__).resolve().parents[1]
class UsbInventoryTests(unittest.TestCase):
    run_c = discovery.EfiDiscoveryTests.run_c

    def test_actual_inventory_reports_status_paths_and_cleans_all_allocations(self):
        header=(ROOT/'platforms/j413/mu/Silicon/Apple/AppleSiliconPkg/Drivers/WindowsAutoBootDxe/J413UsbInventory.h').read_text()
        header='\n'.join(line for line in header.splitlines() if not line.startswith('#include'))
        self.run_c(r'''
#include <assert.h>
#include <stdlib.h>
#include <stdarg.h>
#include <string.h>
#include <wchar.h>
#define STATIC static
#define VOID void
#define CONST const
#define FALSE 0
#define ByProtocol 1
#define EFI_ERROR(s) ((s)!=0)
typedef int EFI_STATUS,EFI_GUID;typedef size_t UINTN;typedef char CHAR8;typedef wchar_t CHAR16;typedef void *EFI_HANDLE;
typedef struct {int unused;} EFI_DEVICE_PATH_PROTOCOL;
static EFI_GUID gEfiUsb2HcProtocolGuid=0,gEfiUsbIoProtocolGuid=1,gEfiBlockIoProtocolGuid=2,gEfiSimpleFileSystemProtocolGuid=3;
static int calls,allocations,lookups,paths,mode,usb_counts;
static EFI_DEVICE_PATH_PROTOCOL paths_by_handle[2];
static void FreePool(void *p){assert(p);allocations--;free(p);}
static EFI_STATUS locate(int type,EFI_GUID *guid,void *key,UINTN *count,EFI_HANDLE **out){
 assert(type==ByProtocol&&!key&&*guid==calls++);*out=NULL;*count=0;
 if(mode==1)return 14;
 *count=*guid>=2?2:1;
 *out=malloc(*count*sizeof(void*));allocations++;(*out)[0]=(void*)1;
 if(*count==2)(*out)[1]=(void*)2;
 return mode==2?7:0; // Even an error with an allocated buffer must free it.
}
static EFI_DEVICE_PATH_PROTOCOL *DevicePathFromHandle(EFI_HANDLE h){
 assert(h==(void*)1||h==(void*)2);return mode==3?NULL:&paths_by_handle[h==(void*)2];
}
static EFI_STATUS locate_device_path(int *guid,EFI_DEVICE_PATH_PROTOCOL **p,EFI_HANDLE *usb){
 assert(guid==&gEfiUsbIoProtocolGuid&&p&&*p&&usb);
 if(*p!=&paths_by_handle[0])return 14;
 *usb=(void*)3;return 0;
}
static void J413LogCount(const char *label,UINTN number){
 assert(!strcmp(label,usb_counts?"USB-backed Simple File System handles":"USB-backed Block I/O handles"));
 assert(number==(mode==3?0:1));usb_counts++;
}
static CHAR16 *ConvertDevicePathToText(EFI_DEVICE_PATH_PROTOCOL *p,int display,int shortcuts){
 assert((p==&paths_by_handle[0]||p==&paths_by_handle[1])&&!display&&!shortcuts);if(mode==4)return NULL;
 CHAR16 *s=calloc(4,sizeof(*s));allocations++;return s;
}
static void Print(const CHAR16 *s,...){
 if(wcsstr(s,L"lookup:"))lookups++;
 if(wcsstr(s,L"handle %p path"))paths++;
}
static struct {EFI_STATUS (*LocateHandleBuffer)(int,EFI_GUID*,void*,UINTN*,EFI_HANDLE**);
 EFI_STATUS (*LocateDevicePath)(EFI_GUID*,EFI_DEVICE_PATH_PROTOCOL**,EFI_HANDLE*);
} bs={locate,locate_device_path};
#define gBS (&bs)
''' + header + r'''
int main(void){for(mode=0;mode<5;mode++){
 calls=lookups=paths=usb_counts=0;J413UsbInventory();assert(calls==4&&lookups==4&&!allocations);
 assert(paths==((mode==1||mode==2)?0:6));
 assert(usb_counts==((mode==1||mode==2)?0:2));}return 0;}
''')
