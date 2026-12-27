"""Run with Python 3.9+ from any directory. Standard library only."""
from pathlib import Path
import json,hashlib,struct
home=Path(__file__).resolve().parent
doc=json.loads((home/'manifest.json').read_text(encoding='utf8'))
present=set()
for row in (home/'SHA256SUMS.txt').read_text(encoding='utf8').splitlines():
 digest,name=row.split('  ',1);f=home/name
 assert not f.is_symlink() and home in f.resolve().parents and name not in present and f.is_file(),name
 assert hashlib.sha256(f.read_bytes()).hexdigest()==digest,name
 present.add(name)
for item in doc['assets']:
 assert item['path'] in present and (home/item['path']).stat().st_size==item['bytes']
assert len(doc['assets'])+1==len(present)
frames=doc['range'][1]
for i in range(frames):
 f=home/'04_render'/('SH%02d'%(1+i//(frames//doc['shots'])))/('f_%04d.png'%(i+1))
 with f.open('rb')as stream:
  assert struct.unpack('>IIBB',stream.read(26)[16:26])==(*doc['resolution'],16,2)
assert len(list((home/'04_render').glob('SH*/*.png')))==frames
print('VERIFIED',len(present),'CHECKSUMS',frames,'RGB16 PNG',doc['shots'],'SHOTS')
