"""Discover, verify licence, fetch, and optimize Wikimedia Commons circuit maps.

Checks open licences strictly (CC0, Public Domain, CC BY, CC BY-SA) via the
Wikimedia Commons API (`iiurlwidth=1280` polite renditions, Retry-After
backoff). Saves approved WebP assets under `drivers/static/images/circuits/` and
records attribution metadata in `drivers/data/circuit_media_manifest.json`.

Performs NO database writes unless `--apply-db` is explicitly supplied.
"""

import hashlib
import html
import json
import os
import re
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from PIL import Image

from drivers.data.calendar_2025 import CALENDAR_2025
from drivers.models import Circuit

COMMONS_API_URL = "https://commons.wikimedia.org/w/api.php"
USER_AGENT = "F1DriversProject/3.4 (local Django fan catalog; CC/PD Wikimedia track maps)"
OUTPUT_DIR = Path(settings.BASE_DIR) / "drivers" / "static" / "images" / "circuits"
MANIFEST_PATH = Path(settings.BASE_DIR) / "drivers" / "data" / "circuit_media_manifest.json"

ALLOWED_LICENSE_SUBSTRINGS = (
    "cc by-sa",
    "cc-by-sa",
    "cc by ",
    "cc-by ",
    "cc0",
    "public domain",
    "pd-",
)

# Curated Wikimedia Commons map filenames / queries (preferring clean 2022–2025 layouts)
MAP_QUERIES = {
    "albert-park": ["2022 F1 CourseLayout Australia.svg", "Circuit Albert Park.svg"],
    "shanghai": ["Circuit Shanghai.svg"],
    "suzuka": ["Suzuka circuit map--2005.svg", "Suzuka Circuit 2013 001.svg"],
    "bahrain": ["Bahrain International Circuit--Grand Prix Layout.svg"],
    "jeddah": ["Jeddah Street Circuit 2021.svg"],
    "miami": ["2022 F1 CourseLayout Miami.svg", "Hard Rock Stadium Circuit 2022.svg"],
    "imola": ["Imola 2009.svg"],
    "monaco": ["Monte Carlo Formula 1 track map.svg"],
    "barcelona-catalunya": ["2023 F1 CourseLayout Spain.svg", "Catalunya.svg"],
    "gilles-villeneuve": ["Circuit Gilles Villeneuve.svg"],
    "red-bull-ring": ["Circuit Red Bull Ring.svg"],
    "silverstone": ["Circuit Silverstone 2011.svg"],
    "spa-francorchamps": ["Spa-Francorchamps of Belgium.svg"],
    "hungaroring": ["Hungaroring.svg"],
    "zandvoort": ["2022 F1 CourseLayout Netherlands.svg", "Zandvoort.svg"],
    "monza": ["Monza track map.svg"],
    "baku": ["Baku Formula One circuit map.svg"],
    "marina-bay": ["Marina Bay circuit 2023.svg"],
    "cota": ["Austin circuit.svg"],
    "hermanos-rodriguez": ["Autódromo Hermanos Rodríguez 2015.svg"],
    "interlagos": ["Circuit Interlagos.svg"],
    "las-vegas-strip": ["2023 Las Vegas street circuit.svg"],
    "lusail": ["Lusail International Circuit 2023.svg", "Losail.svg"],
    "yas-marina": ["2022 F1 CourseLayout Abu Dhabi.svg", "Circuit Yas-Island.svg"],
}


def _strip_html(val):
    text = re.sub(r"<[^>]+>", " ", val or "")
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def _http_get(url, timeout=30, retries=3):
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except urllib.error.HTTPError as exc:
            if exc.code == 429 and attempt < retries:
                ra = exc.headers.get("Retry-After")
                try:
                    delay = max(2.0, min(20.0, float(ra)))
                except (TypeError, ValueError):
                    delay = 3.0 * (attempt + 1)
                time.sleep(delay)
                continue
            raise


def _query_imageinfo(title):
    params = {
        "action": "query",
        "format": "json",
        "titles": f"File:{title}",
        "prop": "imageinfo",
        "iiprop": "url|size|mime|extmetadata",
        "iiurlwidth": "1280",
    }
    raw = _http_get(f"{COMMONS_API_URL}?{urllib.parse.urlencode(params)}")
    pages = json.loads(raw.decode("utf-8")).get("query", {}).get("pages", {})
    for page in pages.values():
        if "missing" in page or not page.get("imageinfo"):
            return None
        info = page["imageinfo"][0]
        ext = info.get("extmetadata") or {}
        lic = _strip_html((ext.get("LicenseShortName") or {}).get("value", ""))
        lic_url = _strip_html((ext.get("LicenseUrl") or {}).get("value", ""))
        artist = _strip_html((ext.get("Artist") or {}).get("value", "")) or "Wikimedia Commons contributor"
        if not any(tok in f"{lic} {lic_url}".lower() for tok in ALLOWED_LICENSE_SUBSTRINGS):
            return None
        thumb = info.get("thumburl") or info.get("url")
        if not thumb or not thumb.startswith("https://"):
            return None
        return {
            "commons_file": title,
            "source_url": info.get("descriptionurl", ""),
            "download_url": thumb,
            "width": int(info.get("thumbwidth") or info.get("width") or 0),
            "height": int(info.get("thumbheight") or info.get("height") or 0),
            "artist": artist,
            "license_short": lic or "Open licence",
            "license_url": lic_url or "https://commons.wikimedia.org/wiki/Commons:Licensing",
        }
    return None


def _atomic_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".tmp_", suffix=path.suffix, dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, path)
    except Exception:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def _load_manifest():
    if MANIFEST_PATH.exists():
        return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    return {}


class Command(BaseCommand):
    help = "Fetch licensed Wikimedia Commons circuit track maps (WebP) and optionally link Circuit.track_map_path."

    def add_arguments(self, parser):
        parser.add_argument("--dry-run", action="store_true", help="Resolve metadata without downloading files.")
        parser.add_argument("--force", action="store_true", help="Re-download existing validated files.")
        parser.add_argument("--apply-db", action="store_true", help="Update Circuit.track_map_path from manifest.")

    def handle(self, *args, **options):
        dry_run = options["dry_run"]
        force = options["force"]
        apply_db = options["apply_db"]
        manifest = _load_manifest()

        if apply_db:
            with transaction.atomic():
                updated = 0
                for row in CALENDAR_2025:
                    slug = row["circuit_slug"]
                    entry = manifest.get(slug)
                    if not entry:
                        continue
                    fp = OUTPUT_DIR / entry["filename"]
                    if not fp.exists() or hashlib.sha256(fp.read_bytes()).hexdigest() != entry["sha256"]:
                        continue
                    if not dry_run:
                        updated += Circuit.objects.filter(slug=slug).update(track_map_path=entry["static_path"])
                    else:
                        self.stdout.write(f"[DRY-RUN DB] {slug} -> {entry['static_path']}")
            self.stdout.write(self.style.SUCCESS(f"Updated Circuit.track_map_path for {updated} circuit(s)."))
            return

        ok = skipped = failed = 0
        for row in CALENDAR_2025:
            slug = row["circuit_slug"]
            out_name = f"{slug}-map.webp"
            out_path = OUTPUT_DIR / out_name
            static_path = f"/static/images/circuits/{out_name}"
            existing = manifest.get(slug)

            if (
                not force
                and not dry_run
                and existing
                and out_path.exists()
                and hashlib.sha256(out_path.read_bytes()).hexdigest() == existing.get("sha256")
            ):
                self.stdout.write(f"[SKIP] {slug} ({out_name}) — already verified")
                skipped += 1
                continue

            found = None
            try:
                for candidate in MAP_QUERIES.get(slug, []):
                    meta = _query_imageinfo(candidate)
                    if meta:
                        found = meta
                        break
                    time.sleep(0.2)
                if not found:
                    self.stderr.write(self.style.WARNING(f"[MISS] {slug}: no verified open-licence candidate matched"))
                    failed += 1
                    continue

                if dry_run:
                    self.stdout.write(
                        f"[DRY-RUN OK] {slug} | {found['commons_file']} | "
                        f"{found['width']}x{found['height']} | {found['license_short']} | {found['artist']}"
                    )
                    ok += 1
                    continue

                raw = _http_get(found["download_url"], timeout=45)
                with tempfile.NamedTemporaryFile(suffix=".img", delete=False) as tf:
                    tf.write(raw)
                    tf_path = Path(tf.name)
                try:
                    with Image.open(tf_path) as img:
                        rgba = img.convert("RGBA")
                        # Preserve transparency cleanly on a neutral transparent WebP
                        w, h = rgba.size
                        if w > 1280:
                            nh = round(h * (1280 / w))
                            rgba = rgba.resize((1280, nh), Image.Resampling.LANCZOS)
                        with tempfile.NamedTemporaryFile(suffix=".webp", delete=False) as of:
                            of_path = Path(of.name)
                        try:
                            rgba.save(of_path, format="WEBP", quality=88, method=6)
                            opt = of_path.read_bytes()
                            opt_w, opt_h = rgba.size
                        finally:
                            if of_path.exists():
                                of_path.unlink()
                finally:
                    if tf_path.exists():
                        tf_path.unlink()

                _atomic_write(out_path, opt)
                manifest[slug] = {
                    "slug": slug,
                    "circuit_name": row["circuit_name"],
                    "commons_file": found["commons_file"],
                    "source_url": found["source_url"],
                    "artist": found["artist"],
                    "license_short": found["license_short"],
                    "license_url": found["license_url"],
                    "filename": out_name,
                    "static_path": static_path,
                    "width": opt_w,
                    "height": opt_h,
                    "bytes": len(opt),
                    "sha256": hashlib.sha256(opt).hexdigest(),
                    "modifications": "Fetched Wikimedia 1280px PNG rendition; converted to optimized transparent WebP (no crop).",
                    "verified_at": datetime.now(timezone.utc).isoformat(),
                }
                _atomic_write(MANIFEST_PATH, (json.dumps(manifest, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8"))
                self.stdout.write(self.style.SUCCESS(f"[OK] {slug} -> {static_path} ({opt_w}x{opt_h}, {len(opt):,} B, {found['license_short']})"))
                ok += 1
                time.sleep(0.9)
            except (urllib.error.URLError, TimeoutError, OSError, ValueError, json.JSONDecodeError) as exc:
                self.stderr.write(self.style.ERROR(f"[FAIL] {slug}: {exc}"))
                failed += 1

        self.stdout.write(f"Summary — OK: {ok} | Skipped: {skipped} | Missing/Failed: {failed} (no DB writes)")
