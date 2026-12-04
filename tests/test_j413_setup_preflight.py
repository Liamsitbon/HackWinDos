from pathlib import Path
import hashlib, json, struct, tempfile, unittest
from tools.check_j413_setup import inspect, PATHS, verify_staged_payload
class SetupPreflightTests(unittest.TestCase):
 def media(self, root):
  pe=bytearray(512);pe[:2]=b'MZ';struct.pack_into('<I',pe,60,128);pe[128:132]=b'PE\0\0';struct.pack_into('<H',pe,132,0xaa64);struct.pack_into('<H',pe,152,0x20b);struct.pack_into('<H',pe,220,10)
  wim=bytearray(208);wim[:8]=b'MSWIM\0\0\0';struct.pack_into('<I',wim,8,208)
  for name,data in zip(PATHS,(pe,b'regf'+bytes(4092),wim,b'$SDI0001'+bytes(504))):
   p=root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
 def test_valid_headers_and_missing_empty_or_directory_files(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);self.media(root);self.assertFalse(inspect(root)['errors'])
   for name in PATHS:
    p=root/name;old=p.read_bytes();p.write_bytes(b'');self.assertTrue(inspect(root)['errors']);p.unlink();p.mkdir();self.assertTrue(inspect(root)['errors']);p.rmdir();p.write_bytes(old)
 def test_wrong_architecture_subsystem_and_pe_bounds(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);self.media(root);p=root/PATHS[0];original=p.read_bytes()
   for offset,fmt,value in ((132,'H',0x8664),(220,'H',11),(60,'I',0xffffffff),(60,'I',0)):
    data=bytearray(original);struct.pack_into('<'+fmt,data,offset,value);p.write_bytes(data);self.assertTrue(inspect(root)['errors'])
 def test_wim_header_length_cannot_exceed_file(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);self.media(root);p=root/PATHS[2];data=bytearray(p.read_bytes());struct.pack_into('<I',data,8,209);p.write_bytes(data);self.assertTrue(inspect(root)['errors'])

 def stage_manifest(self, root):
  self.media(root)
  def record(path):
   data = path.read_bytes()
   return {'size': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
  manifest = root / 'J413Setup' / 'MEDIA.json'
  manifest.parent.mkdir()
  parts = {}
  for name in ('install.swm', 'install2.swm'):
   path = root / 'sources' / name
   path.write_bytes(name.encode())
   parts[name] = record(path)
  report = {'platform': 'j413', 'format_version': 1,
            'files': {name: record(root/name) for name in PATHS}, 'split_install_images': parts}
  manifest.write_text(json.dumps(report))
  return manifest, report

 def test_payload_mutation_with_intact_headers_and_missing_split(self):
  with tempfile.TemporaryDirectory() as directory:
   root = Path(directory)
   self.stage_manifest(root)
   good = verify_staged_payload(root)
   self.assertFalse(good['errors'])
   self.assertEqual(len(good['verified_payload']), 6)
   path = root / 'boot/boot.sdi'
   payload = path.read_bytes()
   path.write_bytes(payload[:-1] + b'x')
   self.assertFalse(inspect(root)['errors'])
   self.assertTrue(any('SHA-256' in error for error in verify_staged_payload(root)['errors']))
   (root/'sources/install2.swm').unlink()
   self.assertTrue(any('split image set' in error for error in verify_staged_payload(root)['errors']))

 def test_invalid_manifest_names_and_escaped_split_fail(self):
  with tempfile.TemporaryDirectory() as directory:
   parent = Path(directory)
   root = parent / 'media'
   manifest, data = self.stage_manifest(root)
   first = root / 'sources/install.swm'
   original = first.read_bytes()
   external = parent / 'outside.swm'
   external.write_bytes(original)
   first.unlink()
   first.symlink_to(external)
   self.assertTrue(any('inside the Setup volume' in error for error in verify_staged_payload(root)['errors']))
   data['split_install_images']['../../install.swm'] = data['split_install_images']['install.swm']
   manifest.write_text(json.dumps(data))
   self.assertTrue(any('invalid split image filenames' in error for error in verify_staged_payload(root)['errors']))
