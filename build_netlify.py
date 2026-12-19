#!/usr/bin/env python3
import base64, io, pathlib, shutil, tarfile, zipfile
root=pathlib.Path(__file__).parent; dist=root/'dist'; site=root/'site'
if not site.exists() and (root/'site-text.zip').exists():
    with zipfile.ZipFile(root/'site-text.zip') as z:
        z.extractall(site)
if dist.exists(): shutil.rmtree(dist)
shutil.copytree(site, dist)
b64_file=root/'assets-bin/images.tar.gz.b64'
if b64_file.exists():
    raw=b64_file.read_bytes()
else:
    raw=b''.join(f.read_bytes() for f in sorted((root/'assets-bin/parts').glob('images.tar.gz.b64.part*')))
    if not raw: raw=b''.join(f.read_bytes() for f in sorted(root.glob('images.tar.gz.b64.part*')))
data=base64.b64decode(raw)
with tarfile.open(fileobj=io.BytesIO(data),mode='r:gz') as tar:
    tar.extractall(dist, filter='data')
print('built', dist, sum(1 for p in dist.rglob('*') if p.is_file()), 'files')
