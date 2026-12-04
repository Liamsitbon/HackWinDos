#!/usr/bin/env python3
"""Extract bounded J413 boot logs from FAT32 using read-only access."""
import argparse
from pathlib import Path
import struct

if __package__:
    from .j413_boot_log import BLOCK, decode_record
else:
    from j413_boot_log import BLOCK, decode_record

STAGES = {'bootstrap': b'J413M0  LOG', 'loader': b'J413M1  LOG', 'efi': b'J413UEFILOG'}


class FatLogReader:
    def __init__(self, source, alignment=1):
        self.source = source
        self.alignment = alignment
        b = self.read(0, 512)
        u16=lambda n: struct.unpack_from('<H',b,n)[0]
        u32=lambda n: struct.unpack_from('<I',b,n)[0]
        self.bps=u16(11);spc=b[13];reserved=u16(14);nf=b[16];fat_size=u32(36);total=u32(32);self.root=u32(44)
        if b[510:512]!=b'\x55\xaa' or u16(17) or u16(22): raise ValueError('expected FAT32 partition, not whole disk')
        if self.bps not in (512,1024,2048,4096) or not spc or spc & (spc-1) or not reserved or nf not in (1,2) or not fat_size: raise ValueError('invalid FAT32 geometry')
        if total*self.bps > 1024**3: raise ValueError('unexpected ESP size (maximum 1 GiB)')
        self.clusters=(total-reserved-nf*fat_size)//spc
        if self.clusters<65525 or (self.clusters+2)*4>fat_size*self.bps: raise ValueError('invalid FAT32 cluster capacity')
        flags=u16(40);active=(flags&15) if flags&128 else 0
        if active>=nf or not 2<=self.root<self.clusters+2: raise ValueError('invalid active FAT/root')
        self.fat=(reserved+active*fat_size)*self.bps
        self.data=(reserved+nf*fat_size)*self.bps;self.cs=spc*self.bps

    def read(self, offset, length):
        prefix = offset % self.alignment
        start = offset - prefix
        end = (offset + length + self.alignment - 1) // self.alignment * self.alignment
        self.source.seek(start)
        data = self.source.read(end - start)
        if len(data) < prefix + length:
            raise ValueError('short read from FAT source')
        return data[prefix:prefix + length]

    def chain(self, cluster, maximum):
        seen=set()
        while cluster<0x0ffffff8:
            if not 2<=cluster<self.clusters+2 or cluster in seen or len(seen)>=maximum: raise ValueError('invalid/cyclic/overlong FAT chain')
            seen.add(cluster);yield cluster
            cluster=struct.unpack('<I',self.read(self.fat+cluster*4,4))[0]&0x0fffffff

    def entry(self, directory, name):
        for cluster in self.chain(directory,128):
            data=self.read(self.data+(cluster-2)*self.cs,self.cs)
            for offset in range(0,len(data),32):
                e=data[offset:offset+32]
                if e[0]==0: raise FileNotFoundError(name.decode())
                if e[0]==0xe5 or e[11]&8 or e[11]==15:continue
                if e[:11]==name:
                    c=((struct.unpack_from('<H',e,20)[0]<<16)|struct.unpack_from('<H',e,26)[0])&0x0fffffff
                    return c,struct.unpack_from('<I',e,28)[0],e[11]
        raise FileNotFoundError(name.decode())

    def log(self, stage='efi'):
        directory,_,attr=self.entry(self.root,b'M1N1       ')
        if not attr&16: raise ValueError('m1n1 is not a directory')
        cluster,size,attr=self.entry(directory,STAGES[stage])
        if stage != 'efi' and size != BLOCK:
            raise ValueError('unexpected m1n1 log size')
        if attr&16 or not 0<size<=16384: raise ValueError('unexpected log file type/size')
        chunks=[]
        for c in self.chain(cluster,(16384+self.cs-1)//self.cs):
            chunks.append(self.read(self.data+(c-2)*self.cs,self.cs))
        data=b''.join(chunks)
        if len(data)<size: raise ValueError('log chain shorter than file size')
        if stage == 'efi':
            return data[:size].split(b'\0',1)[0]
        return decode_record(data[:size], 0 if stage == 'bootstrap' else 1)

    def report(self):
        sections = []
        for stage in STAGES:
            try:
                payload = self.log(stage) or b'Empty.\n'
            except (OSError, ValueError) as error:
                payload = f'Unavailable ({error}).\n'.encode()
            sections.append(f'--- {stage} ---\n'.encode() + payload.rstrip() + b'\n')
        return b'\n'.join(sections)

def summarize_report(report):
    """Return checkpoints and USB evidence without inferring a failure from a missing log."""
    stage = None
    stages = {f'--- {name} ---' for name in STAGES}
    markers = (
        'BOOTSTRAP_VALIDATE ', 'Standalone: image valid ',
        'USB1 Type-C ', 'USB1 PIPE selection:', 'USB1: preboot host PHY',
        'USB link summary:', 'USB root ports connected', 'USB-backed Block I/O handles',
        'USB-backed Simple File System handles', 'USB ARM64 selection result',
        'Fixed-volume ARM64 selection result', 'tps6598x:', 'usb: tps6598x_powerup failed',
    )
    lines = []
    for line in report.splitlines():
        if line in stages:
            stage = line
            lines.append(line)
            continue
        if stage is not None and line:
            lines.append(line)
            stage = None
            continue
        if line.startswith(markers):
            lines.append(line)
    return '\n'.join(lines) + '\n'



if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--summary', action='store_true',
                        help='print saved checkpoints and USB evidence; --output keeps the full report')
    parser.add_argument('--from-report', action='store_true',
                        help='read a previously collected text report in summary mode')
    parser.add_argument('--stage', choices=(*STAGES, 'all'), default='efi')
    args = parser.parse_args()
    if args.summary and args.stage != 'all' and not args.from_report:
        parser.error('--summary requires --stage all')
    if args.from_report and not args.summary:
        parser.error('--from-report requires --summary')
    try:
        if args.from_report:
            with args.source.open('rb') as source:
                data = source.read(128 * 1024 + 1)
            if len(data) > 128 * 1024:
                raise ValueError('saved report exceeds 128 KiB')
        else:
            raw_device = args.source.parent == Path('/dev') and args.source.name.startswith('rdisk')
            with args.source.open('rb', buffering=0) as source:
                reader = FatLogReader(source, alignment=BLOCK if raw_device else 1)
                data = reader.report() if args.stage == 'all' else reader.log(args.stage)
    except (OSError, ValueError) as error:
        parser.exit(2, f'Boot log unavailable: {error}\n')
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_bytes(data)
    report = data.decode('ascii', errors='replace')
    print(summarize_report(report) if args.summary else report, end='')
