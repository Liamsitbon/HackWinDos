# J613 USB hot-plug under Windows (`j613 usb hotplug`, experimental)

Off by default. Hardware not yet tested.

## What it does

1. m1n1 reads the guest port's PD chip (hpm1, TPS6598x family over SPMI) every
   100 ms from `hv_tick`. It only reads: STATUS 0x1a, plus DATA_STATUS 0x5f when
   STATUS moved or on every 5th poll. It never clears or masks anything. A cable
   event is a change of plug, connection state, data role or USB data that holds
   for 500 ms (Linux tipd uses the same 500 ms poll and cd321x debounce).
2. Each cable event leaves the eUSB2 repeater reset by the PD chip, so the port
   needs the Linux-ordered PHY + DWC3 bring-up (`dwc3-apple.c`). That bring-up
   also wipes the xHCI state Windows programmed, so Windows has to reset the
   controller itself. m1n1 asks for that:
   - It shows **USBSTS.HCE** (xHCI 1.2 §5.4.2: "requires software to reset
     and reinitialize the xHC"), together with EINT and IMAN0.IP, through the
     xHCI trap.
   - It sends the xHCI interrupt (vINTID 857).
   - After 2 s with no reset it also shows **USBSTS.HSE**. Microsoft documents
     both bits as conditions usbxhci recovers from with a controller reset:
     BUGCODE_USB3_DRIVER 0x1001/0x1002, a live dump that does not stop
     Windows.
   - After 10 s it takes the bits back and gives up.
3. Windows' HCRST is trapped as before. Hot-plug ON implies `j613 usb reset`,
   so the ordered sequence runs there. m1n1 then watches PORTSC for 5 s and
   logs a RESULT.

`j613 usb hotplug watch` only logs cable events. Windows' view is untouched.

## Run

The watcher must be running and the Air at proxy.

```
j613 usb hotplug watch     # first run: passive
j613 status                # shows "USB hotplug: watch (experimental)"
```

1. Boot Windows. Plug and unplug a stick in the Windows USB-C port, not the
   proxy cable's port.
2. Run `j613 input`.
3. If the events look right, run `j613 usb hotplug` (on), then repeat steps 1
   and 2.

## Log lines (`hv.log`, prefix `usbhp:`)

- `usbhp: hpm1 initial ...`, then `usbhp: event #n attach|detach|replug|change ...`:
  the PD chip is readable and the cable events are seen.
- `usbhp: hpm1 sample took N us`: SPMI cost. Above 50 ms the watch stops
  (`watch stopped for this run`).
- `usbhp: signal #n ...`, then `xHCI interrupt (vINTID 857) sent: HCE`.
- `usbhp: Windows reset the controller N ms after HCE`: Windows reacted.
- `usbhp: RESULT <event> OK ...` means success. `usbhp: RESULT FAIL ...` means
  failure, with the reason in the line.
- `j613 input` summarises all of this under "USB hot-plug".

## Back out

`j613 usb hotplug off`, or `j613 usb normal` (which also turns `usb reset` off).
Neither changes the disk or boot setup.

## Failure modes

- **Air reset during the ordered reset:** same risk as `j613 usb reset`.
- **Windows marks the controller failed** after repeated reset recovery (Device
  Manager Code 43, LiveKernelEvent 144). USB then stays off until the next
  boot. Back out as above.
