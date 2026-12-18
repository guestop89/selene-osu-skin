"""Package an explicit allowlist. Never include a user's skin export."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from hashlib import sha256
from selene import BASE, BASE_SHA, HERE

downloads = HERE.parents[1] / 'downloads'
kit = downloads / 'SELENE-V2.3-Kit.zip'
base = downloads / BASE
if sha256(base.read_bytes()).hexdigest() != BASE_SHA:
    raise ValueError('Base 2.2.1 incorrecte')
with ZipFile(kit, 'w') as archive:
    for source in [HERE / name for name in ('selene.py', 'empreintes.json', 'LISEZ-MOI.txt', 'Construire.cmd')] + [base]:
        info = ZipInfo('SELENE-2.3/' + source.name, (2026, 12, 18, 12, 0, 0))
        info.create_system = 3
        data = source.read_bytes()
        if source.suffix == '.cmd':
            data = data.replace(b'\r\n', b'\n').replace(b'\n', b'\r\n')
        archive.writestr(info, data, compress_type=ZIP_DEFLATED)
print(sha256(kit.read_bytes()).hexdigest(), kit.name)
