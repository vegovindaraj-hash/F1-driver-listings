"""Download, verify, optimize, and optionally register 2025 F1 car photos.

Default execution performs NO database writes: it downloads/optimizes verified
CC BY-SA 4.0 images from Wikimedia Commons into `drivers/static/images/teams/`
and records exact metadata in `drivers/data/team_photos_manifest.json`.

Pass `--apply-db` (after approval) to update ONLY `Team.car_image`, matched by
unique `Team.slug`. Pass `--dry-run` to preview API validation or DB updates
without writing any files or database rows.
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
from PIL import Image, ImageOps

from drivers.data.team_photos_2025 import (
    COMMONS_API_URL,
    COMMONS_FILE_BASE,
    EXPECTED_LICENSE,
    EXPECTED_LICENSE_URL,
    EXPECTED_PHOTOGRAPHER,
    MIN_HEIGHT,
    MIN_WIDTH,
    PHOTO_EVENT_LABEL,
    TEAM_PHOTO_SPECS,
)
from drivers.models import Team

USER_AGENT = "F1DriversProject/3.2 (local Django fan catalog; CC BY-SA 4.0 attribution)"
OUTPUT_DIR = Path(settings.BASE_DIR) / "drivers" / "static" / "images" / "teams"
MANIFEST_PATH = Path(settings.BASE_DIR) / "drivers" / "data" / "team_photos_manifest.json"
ALLOWED_SOURCE_FORMATS = {"JPEG", "PNG", "WEBP"}


def _strip_html(value):
    text = re.sub(r"<[^>]+>", " ", value or "")
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def _commons_page_url(commons_file):
    return COMMONS_FILE_BASE + urllib.parse.quote(commons_file.replace(" ", "_"), safe="_-.()~")


def _http_get_bytes(url, timeout=45, retries=3):
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read(), resp.headers.get("Content-Type", "")
        except urllib.error.HTTPError as exc:
            if exc.code == 429 and attempt < retries:
                retry_after = exc.headers.get("Retry-After")
                try:
                    delay = max(2.0, min(30.0, float(retry_after)))
                except (TypeError, ValueError):
                    delay = 4.0 * (attempt + 1)
                time.sleep(delay)
                continue
            raise


def _fetch_commons_metadata(commons_file, thumb_width=1920):
    params = {
        "action": "query",
        "format": "json",
        "titles": f"File:{commons_file}",
        "prop": "imageinfo",
        "iiprop": "url|size|mime|sha1|extmetadata",
        "iiurlwidth": str(thumb_width),
    }
    url = f"{COMMONS_API_URL}?{urllib.parse.urlencode(params)}"
    payload, _ = _http_get_bytes(url, timeout=30)
    data = json.loads(payload.decode("utf-8"))
    pages = data.get("query", {}).get("pages", {})
    for page in pages.values():
        if "missing" in page:
            raise ValueError(f"File not found on Wikimedia Commons: {commons_file}")
        info_list = page.get("imageinfo") or []
        if not info_list:
            raise ValueError(f"No imageinfo returned for: {commons_file}")
        info = info_list[0]
        ext = info.get("extmetadata") or {}
        artist_raw = (ext.get("Artist") or {}).get("value", "")
        license_short = _strip_html((ext.get("LicenseShortName") or {}).get("value", ""))
        license_url = _strip_html((ext.get("LicenseUrl") or {}).get("value", ""))
        date_time_orig = _strip_html((ext.get("DateTimeOriginal") or {}).get("value", ""))
        credit = _strip_html((ext.get("Credit") or {}).get("value", ""))
        object_name = _strip_html((ext.get("ObjectName") or {}).get("value", ""))
        return {
            "download_url": info.get("url", ""),
            "thumb_url": info.get("thumburl", ""),
            "thumb_width": int(info.get("thumbwidth") or 0),
            "thumb_height": int(info.get("thumbheight") or 0),
            "description_url": info.get("descriptionurl") or _commons_page_url(commons_file),
            "width": int(info.get("width") or 0),
            "height": int(info.get("height") or 0),
            "size": int(info.get("size") or 0),
            "mime": info.get("mime", ""),
            "sha1": info.get("sha1", ""),
            "artist": _strip_html(artist_raw),
            "license_short": license_short,
            "license_url": license_url,
            "date_time_original": date_time_orig,
            "credit": credit,
            "object_name": object_name,
        }
    raise ValueError(f"Unexpected Wikimedia Commons API response for: {commons_file}")


def _validate_metadata(meta):
    errors = []
    if EXPECTED_PHOTOGRAPHER.lower() not in meta["artist"].lower():
        errors.append(
            f"Photographer mismatch: expected '{EXPECTED_PHOTOGRAPHER}', got '{meta['artist']}'"
        )
    if EXPECTED_LICENSE.lower() not in meta["license_short"].lower():
        errors.append(
            f"Licence mismatch: expected '{EXPECTED_LICENSE}', got '{meta['license_short']}'"
        )
    if "creativecommons.org/licenses/by-sa/4.0" not in meta["license_url"].lower():
        errors.append(
            f"Licence URL mismatch: expected CC BY-SA 4.0 URL, got '{meta['license_url']}'"
        )
    if meta["width"] < MIN_WIDTH or meta["height"] < MIN_HEIGHT:
        errors.append(
            f"Dimensions below {MIN_WIDTH}x{MIN_HEIGHT}: got {meta['width']}x{meta['height']}"
        )
    if not meta["download_url"].startswith("https://"):
        errors.append("Missing or non-HTTPS download URL.")
    return errors


def _atomic_write_bytes(target_path, data):
    target_path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=".tmp_", suffix=target_path.suffix, dir=target_path.parent)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, target_path)
    except Exception:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise


def _load_manifest():
    if MANIFEST_PATH.exists():
        return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    return {}


def _save_manifest(manifest):
    encoded = (json.dumps(manifest, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")
    _atomic_write_bytes(MANIFEST_PATH, encoded)


class Command(BaseCommand):
    help = (
        "Fetch, validate (Lukas Raich, CC BY-SA 4.0, >=1920x1080), optimize, and "
        "optionally link 2025 Austrian GP Wikimedia Commons car photos to Team.car_image."
    )

    def add_arguments(self, parser):
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="Validate API metadata (or preview DB updates) without writing files or DB rows.",
        )
        parser.add_argument(
            "--team",
            type=str,
            help="Process only the specified team slug (e.g., ferrari).",
        )
        parser.add_argument(
            "--force",
            action="store_true",
            help="Re-download and re-optimize even when a validated local image already exists.",
        )
        parser.add_argument(
            "--format",
            choices=("webp", "jpeg"),
            default="webp",
            help="Optimized output format (default: webp).",
        )
        parser.add_argument(
            "--max-width",
            type=int,
            default=1920,
            help="Maximum output width in pixels preserving aspect ratio (default: 1920).",
        )
        parser.add_argument(
            "--quality",
            type=int,
            default=84,
            help="Encoder quality (default: 84).",
        )
        parser.add_argument(
            "--apply-db",
            action="store_true",
            help="Update ONLY Team.car_image from validated local manifest entries.",
        )

    def handle(self, *args, **options):
        dry_run = options["dry_run"]
        team_filter = (options["team"] or "").strip().lower()
        force = options["force"]
        fmt = options["format"]
        max_width = options["max_width"]
        quality = options["quality"]
        apply_db = options["apply_db"]

        if max_width < MIN_WIDTH:
            raise CommandError(f"--max-width must be at least {MIN_WIDTH} to keep full HD resolution.")
        if not (50 <= quality <= 95):
            raise CommandError("--quality must be between 50 and 95.")

        specs = [s for s in TEAM_PHOTO_SPECS if not team_filter or s["slug"] == team_filter]
        if not specs:
            raise CommandError(f"Unknown team slug: {team_filter}")

        if apply_db:
            self._apply_db_updates(specs, dry_run=dry_run)
            return

        ext = "jpg" if fmt == "jpeg" else "webp"
        manifest = _load_manifest()
        ok_count = 0
        skip_count = 0
        fail_count = 0

        for spec in specs:
            slug = spec["slug"]
            out_name = f"{spec['output_stem']}.{ext}"
            out_path = OUTPUT_DIR / out_name
            static_path = f"/static/images/teams/{out_name}"

            existing = manifest.get(slug)
            if (
                not force
                and not dry_run
                and existing
                and existing.get("optimized_filename") == out_name
                and out_path.exists()
                and hashlib.sha256(out_path.read_bytes()).hexdigest() == existing.get("sha256_optimized")
            ):
                self.stdout.write(
                    f"[SKIP] {spec['team_name']} ({out_name}) — already validated "
                    f"({existing['optimized_width']}x{existing['optimized_height']}, {existing['optimized_bytes']} B)"
                )
                skip_count += 1
                continue

            try:
                meta = _fetch_commons_metadata(spec["commons_file"], thumb_width=max_width)
                errors = _validate_metadata(meta)
                if errors:
                    raise ValueError("; ".join(errors))

                if dry_run:
                    self.stdout.write(
                        self.style.SUCCESS(
                            f"[DRY-RUN OK] {spec['team_name']} | {spec['commons_file']} | "
                            f"{meta['width']}x{meta['height']} ({meta['size']:,} B) | "
                            f"{meta['artist']} | {meta['license_short']} -> {static_path}"
                        )
                    )
                    ok_count += 1
                    continue

                source_rendition = "original"
                try:
                    raw_bytes, _ = _http_get_bytes(meta["download_url"], timeout=60, retries=1)
                    if meta["size"] and len(raw_bytes) != meta["size"]:
                        raise ValueError(
                            f"Download byte mismatch: expected {meta['size']}, got {len(raw_bytes)}"
                        )
                    if meta["sha1"]:
                        got_sha1 = hashlib.sha1(raw_bytes).hexdigest()
                        if got_sha1.lower() != meta["sha1"].lower():
                            raise ValueError(
                                f"SHA-1 mismatch: expected {meta['sha1']}, got {got_sha1}"
                            )
                except urllib.error.HTTPError as exc:
                    if (
                        exc.code == 429
                        and meta.get("thumb_url")
                        and meta.get("thumb_width", 0) >= MIN_WIDTH
                        and meta.get("thumb_height", 0) >= MIN_HEIGHT
                    ):
                        self.stdout.write(
                            self.style.WARNING(
                                f"[FALLBACK] {spec['team_name']}: original returned HTTP 429; "
                                f"fetching official Wikimedia {meta['thumb_width']}x{meta['thumb_height']} rendition."
                            )
                        )
                        raw_bytes, _ = _http_get_bytes(meta["thumb_url"], timeout=60, retries=2)
                        source_rendition = f"wikimedia_thumb_{meta['thumb_width']}x{meta['thumb_height']}"
                    else:
                        raise

                # Verify integrity and optimize in temp files before atomic write
                with tempfile.NamedTemporaryFile(suffix=".src", delete=False) as src_tmp:
                    src_tmp.write(raw_bytes)
                    src_tmp_path = Path(src_tmp.name)

                try:
                    with Image.open(src_tmp_path) as probe:
                        probe.verify()

                    with Image.open(src_tmp_path) as img:
                        if img.format not in ALLOWED_SOURCE_FORMATS:
                            raise ValueError(f"Unsupported image format: {img.format}")
                        orig_w, orig_h = img.size
                        if orig_w < MIN_WIDTH or orig_h < MIN_HEIGHT:
                            raise ValueError(
                                f"Decoded image below {MIN_WIDTH}x{MIN_HEIGHT}: {orig_w}x{orig_h}"
                            )
                        img = ImageOps.exif_transpose(img).convert("RGB")
                        trans_w, trans_h = img.size
                        resized = False
                        if trans_w > max_width:
                            new_h = round(trans_h * (max_width / trans_w))
                            img = img.resize((max_width, new_h), Image.Resampling.LANCZOS)
                            resized = True
                        opt_w, opt_h = img.size

                        with tempfile.NamedTemporaryFile(suffix=f".{ext}", delete=False) as out_tmp:
                            out_tmp_path = Path(out_tmp.name)
                        try:
                            if fmt == "webp":
                                img.save(out_tmp_path, format="WEBP", quality=quality, method=6)
                            else:
                                img.save(
                                    out_tmp_path,
                                    format="JPEG",
                                    quality=quality,
                                    optimize=True,
                                    progressive=True,
                                )
                            opt_bytes = out_tmp_path.read_bytes()
                        finally:
                            if out_tmp_path.exists():
                                out_tmp_path.unlink()
                finally:
                    if src_tmp_path.exists():
                        src_tmp_path.unlink()

                _atomic_write_bytes(out_path, opt_bytes)
                mod_steps = ["EXIF orientation normalized", "converted to sRGB/RGB"]
                if source_rendition != "original":
                    mod_steps.insert(0, f"fetched official Wikimedia {meta['thumb_width']}x{meta['thumb_height']} rendition after HTTP 429 on full original")
                if resized:
                    mod_steps.append(
                        f"proportionally resized from {trans_w}x{trans_h} to {opt_w}x{opt_h} (no crop)"
                    )
                mod_steps.append(f"re-encoded to optimized {fmt.upper()} (quality={quality})")

                manifest[slug] = {
                    "slug": slug,
                    "team_name": spec["team_name"],
                    "chassis": spec["chassis"],
                    "driver_subject": spec["driver_subject"],
                    "commons_file": spec["commons_file"],
                    "source_url": meta["description_url"],
                    "source_rendition": source_rendition,
                    "photographer": meta["artist"],
                    "event": PHOTO_EVENT_LABEL,
                    "date_time_original": meta["date_time_original"],
                    "license_short": meta["license_short"],
                    "license_url": meta["license_url"] or EXPECTED_LICENSE_URL,
                    "original_width": meta["width"],
                    "original_height": meta["height"],
                    "original_bytes": meta["size"],
                    "sha1_original": meta["sha1"],
                    "optimized_filename": out_name,
                    "static_path": static_path,
                    "optimized_format": fmt.upper(),
                    "optimized_width": opt_w,
                    "optimized_height": opt_h,
                    "optimized_bytes": len(opt_bytes),
                    "sha256_optimized": hashlib.sha256(opt_bytes).hexdigest(),
                    "modified": True,
                    "modifications": "; ".join(mod_steps),
                    "verified_at": datetime.now(timezone.utc).isoformat(),
                }
                _save_manifest(manifest)

                pct = (1.0 - (len(opt_bytes) / len(raw_bytes))) * 100
                self.stdout.write(
                    self.style.SUCCESS(
                        f"[OK] {spec['team_name']} -> {static_path} | "
                        f"orig {orig_w}x{orig_h} ({len(raw_bytes):,} B) -> "
                        f"opt {opt_w}x{opt_h} ({len(opt_bytes):,} B, -{pct:.1f}%)"
                    )
                )
                ok_count += 1

            except (urllib.error.URLError, TimeoutError, OSError, ValueError, json.JSONDecodeError) as exc:
                self.stderr.write(self.style.ERROR(f"[FAIL] {spec['team_name']} ({spec['commons_file']}): {exc}"))
                fail_count += 1

        self.stdout.write(
            f"Summary — OK: {ok_count} | Skipped: {skip_count} | Failed: {fail_count} "
            f"(no database writes performed)"
        )
        if fail_count:
            raise CommandError(f"{fail_count} team photograph(s) failed validation or download.")

    def _apply_db_updates(self, specs, dry_run=False):
        manifest = _load_manifest()
        updates = []
        missing = []

        for spec in specs:
            slug = spec["slug"]
            entry = manifest.get(slug)
            if not entry:
                missing.append(f"{slug}: missing manifest entry")
                continue
            file_path = OUTPUT_DIR / entry["optimized_filename"]
            if not file_path.exists():
                missing.append(f"{slug}: file not found at {file_path}")
                continue
            digest = hashlib.sha256(file_path.read_bytes()).hexdigest()
            if digest != entry.get("sha256_optimized"):
                missing.append(f"{slug}: SHA-256 mismatch for {file_path}")
                continue
            team = Team.objects.filter(slug=slug).first()
            if team is None:
                missing.append(f"{slug}: Team row not found in database")
                continue
            updates.append((team, entry["static_path"]))

        if missing:
            for item in missing:
                self.stderr.write(self.style.ERROR(f"DB CHECK ERROR: {item}"))
            raise CommandError(f"Aborted DB update due to {len(missing)} error(s).")

        if dry_run:
            self.stdout.write(self.style.WARNING("DRY RUN — no database writes performed."))
            for team, new_path in updates:
                state = "UNCHANGED" if team.car_image == new_path else "UPDATE"
                self.stdout.write(f"  [{state:9}] {team.name} ({team.slug}): {team.car_image!r} -> {new_path!r}")
            return

        changed = 0
        with transaction.atomic():
            for team, new_path in updates:
                if team.car_image != new_path:
                    Team.objects.filter(pk=team.pk).update(car_image=new_path)
                    changed += 1
        self.stdout.write(
            self.style.SUCCESS(f"Updated Team.car_image for {changed} of {len(updates)} team(s).")
        )
