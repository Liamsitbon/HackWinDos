# AppleANS portable storage logic

The SCSI command parser, scatter/gather-to-PRP conversion, request ordering and
their existing tests come from [paulsmir/windows-on-m1 at 6c65673](https://github.com/paulsmir/windows-on-m1/tree/6c656732118a7222249590b5073f6489445714d3/drivers/storage/appleans).
The imported files carry upstream's MIT license. The ABI header comes from the
same revision so its constants and types match the C files.

Run `drivers/storage/appleans/common/tests/run.sh` to test against synthetic
SCSI commands and DMA spans with ASan and UBSan. The helpers perform no device
I/O. The J413 firmware and Windows driver packaging do not load this library.
The M1 driver and its hardware-bound paths live in the upstream source
snapshot.
