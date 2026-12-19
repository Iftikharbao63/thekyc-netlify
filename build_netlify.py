#!/usr/bin/env python3
import base64, io, pathlib, shutil, tarfile
root=pathlib.Path(__file__).parent; dist=root/'dist'
if dist.exists(): shutil.rmtree(dist)
shutil.copytree(root/'site', dist)
data=base64.b64decode((root/'assets-bin/images.tar.gz.b64').read_bytes())
with tarfile.open(fileobj=io.BytesIO(data),mode='r:gz') as tar:
    tar.extractall(dist, filter='data')
print('built', dist)
