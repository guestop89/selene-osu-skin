"""Rebuild SELENE 2.3 from a local Mizuki skin export. Python 3.9+, standard library."""
import argparse
import hashlib
from io import BytesIO
import json
from pathlib import Path
import sys
from zipfile import BadZipFile, ZipFile, ZipInfo, ZIP_DEFLATED

HERE = Path(__file__).resolve().parent
BASE = 'SELENE-V2.2.1.osk'
NAME = 'SELENE-V2.3-Mizuki.osk'
BASE_SHA = '1a3e267e9e8f943c68217e94b56a7bd5108878c47a2cfdb61f945c00ac781453'
ARCHIVE_SHA = '267633e2543abbd247b36813e98de63f85d520f3c46b83dc23ca469369bbf738'
CONTENT_SHA = '8d4ead3bfa69be8043ac2d9d1a8ba353ccf29de0fdb617de8253927fd41e265d'
AUDIO = ('.wav', '.ogg', '.mp3')
LIMIT = 4 * 1024 * 1024


def sha(data):
    return hashlib.sha256(data).hexdigest()


def source_files(source, hashes):
    """Only read named inputs. Never extract archive paths or open the osu! database."""
    found = {}

    def add(name, data):
        if sha(data) == hashes[name]:
            found[name] = data

    if source.is_dir():
        # A plain skin folder or a user-selected lazer content store.
        children = {p.name.casefold(): p for p in source.iterdir()}
        for name, digest in hashes.items():
            path = children.get(name.casefold(), source / digest[0] / digest[:2] / digest)
            if path.is_file() and path.stat().st_size <= LIMIT:
                add(name, path.read_bytes())
    else:
        expected = {key.casefold(): key for key in hashes}
        with ZipFile(source) as archive:
            budget = 128 * 1024 * 1024
            for entry in archive.infolist():
                key = expected.get(entry.filename.replace('\\', '/').split('/')[-1].casefold())
                if not key or key in found or entry.file_size > LIMIT:
                    continue
                budget -= entry.file_size
                if budget < 0:
                    raise ValueError('Trop de fichiers en double dans la source.')
                add(key, archive.read(entry))
    missing = [k for k in hashes if k not in found]
    if missing:
        raise ValueError(f'Ressources absentes ou différentes ({len(missing)}), dont ' +
                         ', '.join(missing[:4]) + '. Vérifiez la version de mizuki akiyama! (Sleepy + Aristia + Various).')
    return {key: found[key] for key in hashes}


def assemble(base, additions):
    if sha(base) != BASE_SHA:
        raise ValueError('Base SELENE 2.2.1 incorrecte. Extrayez de nouveau le kit.')
    stems = {Path(n).stem.lower() for n in additions if n.endswith(AUDIO)}
    content = {}
    with ZipFile(BytesIO(base)) as z:
        for name in z.namelist():
            stem = Path(name).stem.lower()
            if name.lower().endswith(AUDIO) and stem in stems:
                continue
            if stem.split('@')[0] in ('cursor', 'cursortrail', 'cursormiddle'):
                continue
            content[name] = z.read(name)
    content.update(additions)
    content['skin.ini'] = content['skin.ini'].replace(
        b'SELENE V2.2.1', b'SELENE V2.3 - Mizuki').replace(b'2.2.1 / AzuRT', b'2.3 / AzuRT')
    release = json.loads(content['release.json'])
    release.update(version='2.3', name='SELENE V2.3 - Mizuki', cursor_px=128, trail_px=64,
                   revision='local', changes='Curseur, traînée et sons de mizuki akiyama! (Sleepy + Aristia + Various). '
                   'Barre de vie lavande, jugements :3 et HUD de SELENE 2.2.1.')
    content['release.json'] = json.dumps(release, ensure_ascii=False, indent=2).encode()
    credits = ('\nCurseur, traînée et 52 sons provenant de mizuki akiyama! par Sleepy + Aristia + Various. '
               'Les autres sons proviennent de SELENE.\n')
    content['LISEZ-MOI.txt'] = content['LISEZ-MOI.txt'].replace(
        b'V2.2.1', b'V2.3 - Mizuki') + credits.encode()
    buffer = BytesIO()
    with ZipFile(buffer, 'w') as archive:
        for i, (name, data) in enumerate(content.items()):
            # Reproduce the two DOS timestamps of the reference archive.
            info = ZipInfo(name, (2026, 12, 18, 11, 13, 2 if i < 164 else 4))
            info.create_system = 3
            archive.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=6)
    with ZipFile(buffer) as archive:
        digest = hashlib.sha256()
        for key in sorted(archive.namelist()):
            digest.update(key.encode() + b'\0' + hashlib.sha256(archive.read(key)).digest())
        if digest.hexdigest() != CONTENT_SHA:
            raise ValueError('Le contenu reconstruit ne correspond pas à SELENE 2.3.')
    return buffer.getvalue()


def pick_source():
    candidates = [p for p in HERE.iterdir() if p.suffix.lower() == '.osk'
                  and p.name.lower() not in (BASE.lower(), NAME.lower())]
    if len(candidates) == 1:
        return candidates[0]
    try:
        from tkinter import Tk, filedialog
        root = Tk()
        root.withdraw()
        selected = filedialog.askopenfilename(title='Sélectionnez le skin mizuki akiyama!',
                                             filetypes=[('Skin osu!', '*.osk *.zip'), ('Tous', '*')])
        root.destroy()
    except (ImportError, RuntimeError):
        selected = ''
    except Exception as exc:
        if exc.__class__.__name__ != 'TclError':
            raise
        selected = ''
    if not selected:
        raise ValueError('Placez un seul .osk Mizuki à côté de selene.py ou indiquez son chemin en argument.')
    return Path(selected)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path, nargs='?', help='Skin Mizuki (.osk, .zip, dossier ou dossier files de lazer)')
    parser.add_argument('-o', '--output', type=Path, default=HERE / NAME)
    args = parser.parse_args()
    base = HERE / BASE
    if not base.is_file():
        base = HERE.parent.parent / 'downloads' / BASE
    hashes = json.loads((HERE / 'empreintes.json').read_text(encoding='utf-8'))
    additions = source_files(args.source or pick_source(), hashes)
    result = assemble(base.read_bytes(), additions)
    if args.output.exists():
        if args.output.stat().st_size != len(result) or args.output.read_bytes() != result:
            raise ValueError('La destination existe déjà. Choisissez un autre nom avec -o.')
    else:
        with args.output.open('xb') as f:
            f.write(result)
    print('1 229 fichiers vérifiés. Ouvrez ce skin dans osu!\n' + str(args.output.resolve()))
    print('SHA-256', sha(result))
    if sha(result) != ARCHIVE_SHA:
        print('Compression différente de la référence. Tous les noms et contenus sont identiques.')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, BadZipFile, RuntimeError, EOFError) as error:
        print('Erreur —', error, file=sys.stderr)
        sys.exit(1)
