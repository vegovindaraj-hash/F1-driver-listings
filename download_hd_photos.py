r"""F1Drivers: install verified high-resolution images for the 2025 opening lineup.

Run from your existing project's root with its venv Python:
    .\venv\Scripts\python.exe -m pip install Pillow
    .\venv\Scripts\python.exe download_hd_photos.py

Sources: https://github.com/TracingInsights/2025 (images/headshots)
Original photos belong to their respective rights holders.
Only use photos for which you have appropriate permissions.
"""
import hashlib
import io
import json
import os
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

from PIL import Image

BASE = Path(__file__).resolve().parent
PHOTO_FOLDER = BASE / "drivers" / "static" / "images" / "drivers"
RAW = "https://raw.githubusercontent.com/TracingInsights/2025/main/images/"
MIRRORS = [RAW, "https://cdn.jsdelivr.net/gh/TracingInsights/2025@main/images/"]
MIN_SIZE = 800
MAX_BYTES = 12 * 1024 * 1024

# (database name, archive file, verified pixel dimensions, SHA-256)
PHOTOS = [
    ('Lewis Hamilton', 'headshots/Ferrari/HAM.png', (840, 840), '98b4607f4ce3df73fcb154db3ec5082c425d5259b600f52f7f44e27de0078939'),
    ('Charles Leclerc', 'headshots/Ferrari/LEC.png', (840, 840), '7fc3aec4c7715f4aaa395d85107919e6f7e41da3b5396e91ada3f4defc00ddc0'),
    ('Max Verstappen', 'headshots/Red Bull Racing/VER.png', (840, 840), '0f18ca2f66aa971e62d828eac1842e1bb6476b686744a98de089c2484badd051'),
    ('Liam Lawson', 'headshots/Red Bull Racing/LAW.png', (840, 840), '676502053eca470610f8d27d615f7c208727092ca1ac0a40efc9784c5bd08259'),
    ('Lando Norris', 'headshots/McLaren/NOR.png', (840, 840), '11bde2ae6883fa0496817c5b3c543d077becb9105804d86154d21989d7627bdb'),
    ('Oscar Piastri', 'headshots/McLaren/PIA.png', (840, 840), 'f1af7c37b22bcd1a340c770f68b0d296fb53cdc85df8c2515912c5610e07fdf4'),
    ('George Russell', 'headshots/Mercedes/RUS.png', (840, 840), '3d772c5cae1a522f37e523f03fc256b8b6c9fd405afdb0f1ade1daa12829389e'),
    ('Kimi Antonelli', 'headshots/Mercedes/ANT.png', (840, 840), '3618c4a423e0636ba3b8f39dd54065e208c316a2a0577b78b553d9f4fb8d26d0'),
    ('Fernando Alonso', 'headshots/Aston Martin/ALO.png', (840, 840), '7b3a1bc9613ed0309ee5bf777aafcb366331f687a07f233fa0022fcdce162912'),
    ('Lance Stroll', 'headshots/Aston Martin/STR.png', (840, 840), 'd933d35bdbecdcc5243ed09e87179bf098537f45f554647c89408ba6e82bc935'),
    ('Pierre Gasly', 'headshots/Alpine/GAS.png', (840, 840), '1f58133dec2b97c308f97f6ffc57c225b5dc46817894eaa883d01a0a46c9e6e6'),
    ('Jack Doohan', 'headshots/Alpine/DOO.png', (840, 840), '236ed528571e3ac21967eff7c38f937251fd9a1318a3d121f629ab15ef9a64bb'),
    ('Carlos Sainz', 'headshots/Williams/SAI.png', (1336, 1336), '47aadb98aeeb046521a9fb84879fd561ee2db8710ce4ddbde7066a4fbaa0706d'),
    ('Alexander Albon', 'headshots/Williams/ALB.png', (840, 840), 'a4a687ece283a8db7729da866d9657eca6668f2e96df38c6127097f2c3f19185'),
    ('Esteban Ocon', 'headshots/Haas F1 Team/OCO.png', (840, 840), '6543622ea4face807b52ba2cb1cd84115df44454227d6d792346480c7d454cad'),
    ('Oliver Bearman', 'headshots/Haas F1 Team/BEA.png', (840, 840), '3e60400549be2052a9a0661e6a20f3d58459a2af046f082f9884898be38b1232'),
    ('Yuki Tsunoda', 'headshots/Racing Bulls/TSU.png', (840, 840), 'a8b5ca5ca3d604aa9bdd8c675173b316598f7fc9a3912fa76742f86b8ef57ca4'),
    ('Isack Hadjar', 'headshots/Racing Bulls/HAD.png', (840, 840), 'e4656067b28ddcccb852eb5e480acfe1ac44dc768b3a25aa1620193318dfa1d6'),
    ('Nico Hulkenberg', 'headshots/Kick Sauber/HUL.png', (840, 840), 'efde036646c4da1a51bb7628b6511c7866f5e6fe7d57b230b2fdbc11493f4247'),
    ('Gabriel Bortoleto', 'headshots/Kick Sauber/BOR.png', (840, 840), '557d27527803abdb1ea61b700377ef687899b9f74ced06382373a3252fede60e'),
]


def validate(data, expected_size, expected_hash):
    """Reject corrupt, substituted, or undersized files."""
    if len(data) > MAX_BYTES:
        raise ValueError("Photo exceeds download size limit.")
    with Image.open(io.BytesIO(data)) as image:
        if image.format != "PNG":
            raise ValueError("Expected a PNG photograph.")
        size = image.size
        if min(size) < MIN_SIZE or size != expected_size:
            raise ValueError(f"Unexpected resolution: {size}.")
        image.verify()
    # verify() checks the container; load() checks decoding.
    with Image.open(io.BytesIO(data)) as image:
        image.load()
    if hashlib.sha256(data).hexdigest() != expected_hash:
        raise ValueError("Photo differs from the previously verified file.")
    return size


def download(archive_file, expected_size, expected_hash):
    errors = []
    for base in MIRRORS:
        try:
            url = base + quote(archive_file)
            request = Request(url, headers={"User-Agent": "F1Drivers-PhotoSetup/1.0"})
            with urlopen(request, timeout=25) as response:
                if response.headers.get("x-cld-error"):
                    raise ValueError("Image provider returned a placeholder.")
                data = response.read(MAX_BYTES + 1)
            validate(data, expected_size, expected_hash)
            return data
        except Exception as error:
            errors.append(str(error))
    raise RuntimeError("; ".join(errors))


def write_atomic(path, data):
    """Publish only complete files; failed writes leave existing files alone."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
            temp = Path(f.name)
            f.write(data)
        os.replace(temp, path)
    finally:
        if temp is not None and temp.exists():
            temp.unlink()


def main():
    if not (BASE / "manage.py").is_file():
        print("Move this script into your F1Drivers folder, beside manage.py.")
        return 1

    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "f1project.settings")
    import django
    django.setup()

    from django.db import transaction
    from django.conf import settings
    from drivers.models import Driver

    # Match existing names, never create or delete driver records.
    rows = list(Driver.objects.filter(name__in=[row[0] for row in PHOTOS]))
    by_name = {}
    for row in rows:
        by_name.setdefault(row.name.casefold(), []).append(row)

    changes = []
    failed = []
    for name, archive, expected_size, expected_hash in PHOTOS:
        matches = by_name.get(name.casefold(), [])
        if len(matches) != 1:
            failed.append(name)
            print(f"SKIPPED {name}: missing or duplicate database row.")
            continue

        row = matches[0]
        code = Path(archive).stem.lower()
        # A hash-specific filename avoids overwriting existing pictures.
        filename = f"2025-{code}-{expected_hash[:12]}.png"
        dest = PHOTO_FOLDER / filename
        try:
            try:
                data = dest.read_bytes()
                validate(data, expected_size, expected_hash)
            except (OSError, ValueError, SyntaxError):
                data = download(archive, expected_size, expected_hash)
                write_atomic(dest, data)

            static_prefix = str(settings.STATIC_URL or "/static/")
            if not static_prefix.startswith(("/", "http://", "https://")):
                static_prefix = "/" + static_prefix
            image_url = static_prefix.rstrip("/") + "/images/drivers/" + filename
            changes.append((row.pk, row.name, row.image, image_url))
            print(f"VERIFIED {name}: {expected_size[0]} x {expected_size[1]}")
        except Exception as error:
            failed.append(name)
            print(f"SKIPPED {name}: {error}. Existing image kept.")

    if not changes:
        print("No database changes made.")
        return 1

    updated = 0
    unchanged = 0
    backup_file = None
    # Save prior values before database writes; all SQL updates are atomic.
    with transaction.atomic():
        locked = Driver.objects.select_for_update().filter(
            pk__in=[change[0] for change in changes]
        )
        current = {row.pk: row for row in locked}
        pending = []
        for pk, name, old, new in changes:
            row = current.get(pk)
            if row is None or row.name != name or row.image != old:
                failed.append(name)
                print(f"SKIPPED {name}: row changed during download.")
                continue
            if old == new:
                unchanged += 1
                continue
            pending.append((pk, name, old, new))

        if pending:
            stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S-%f")
            backup_file = BASE / f"driver_photo_backup_{stamp}.json"
            backup_data = [
                {"id": pk, "name": name, "old_image": old, "new_image": new}
                for pk, name, old, new in pending
            ]
            write_atomic(
                backup_file,
                json.dumps(backup_data, indent=2, ensure_ascii=False).encode("utf-8"),
            )
            for pk, name, old, new in pending:
                # QuerySet.update writes ONLY the image column.
                count = Driver.objects.filter(pk=pk).update(image=new)
                if count != 1:
                    raise RuntimeError(f"Unable to update {name}. Database rolled back.")
                updated += 1

    print(f"\nUpdated: {updated} | Already current: {unchanged} | Skipped: {len(failed)}")
    if backup_file:
        print("Previous image paths saved in:", backup_file.name)
    if failed:
        print("Skipped:", ", ".join(failed))
    print("No other driver fields or user accounts were modified.")
    return 1 if failed else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as error:
        print("Stopped:", error)
        print("Database changes in an unfinished transaction were rolled back.")
        sys.exit(1)
