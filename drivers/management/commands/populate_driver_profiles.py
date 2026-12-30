from datetime import date
from decimal import Decimal

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from drivers.data.driver_profiles_2025 import DRIVER_PROFILES_DATA, STATS_CUTOFF_DATE
from drivers.models import Driver, DriverProfile

PROFILE_FIELDS = (
    "date_of_birth",
    "birthplace",
    "height_cm",
    "f1_debut_year",
    "first_f1_team",
    "previous_teams",
    "world_championships",
    "gp_entries",
    "race_victories",
    "podium_finishes",
    "pole_positions",
    "career_points",
    "biography",
    "notable_achievements",
    "stats_as_of",
    "sources",
)


def validate_profile_record(record):
    """Validate a single driver profile dictionary before touching the database."""
    errors = []
    name = (record.get("name") or "").strip()
    if not name:
        return ["Record is missing a non-empty 'name'."]

    dob = record.get("date_of_birth")
    if dob is not None and not isinstance(dob, date):
        errors.append(f"{name}: date_of_birth must be a datetime.date or None.")

    cutoff = record.get("stats_as_of")
    if cutoff is not None and not isinstance(cutoff, date):
        errors.append(f"{name}: stats_as_of must be a datetime.date or None.")

    height = record.get("height_cm")
    if height is not None and (not isinstance(height, int) or not (140 <= height <= 215)):
        errors.append(f"{name}: height_cm out of expected range (140–215 cm): {height!r}.")

    debut = record.get("f1_debut_year")
    if debut is not None and (not isinstance(debut, int) or not (1950 <= debut <= 2030)):
        errors.append(f"{name}: invalid f1_debut_year: {debut!r}.")

    for key in ("world_championships", "gp_entries", "race_victories", "podium_finishes", "pole_positions"):
        val = record.get(key)
        if val is not None and (not isinstance(val, int) or val < 0):
            errors.append(f"{name}: {key} must be a non-negative integer or None.")

    pts = record.get("career_points")
    if pts is not None:
        if not isinstance(pts, (Decimal, int)) or pts < 0:
            errors.append(f"{name}: career_points must be a non-negative Decimal or None.")

    entries = record.get("gp_entries")
    wins = record.get("race_victories")
    podiums = record.get("podium_finishes")
    poles = record.get("pole_positions")
    if wins is not None and podiums is not None and wins > podiums:
        errors.append(f"{name}: race_victories ({wins}) exceeds podium_finishes ({podiums}).")
    if podiums is not None and entries is not None and podiums > entries:
        errors.append(f"{name}: podium_finishes ({podiums}) exceeds gp_entries ({entries}).")
    if poles is not None and entries is not None and poles > entries:
        errors.append(f"{name}: pole_positions ({poles}) exceeds gp_entries ({entries}).")

    sources = (record.get("sources") or "").strip()
    for line in sources.splitlines():
        clean = line.strip()
        if not clean:
            continue
        url = clean.split("|", 1)[1].strip() if "|" in clean else clean
        if not url.startswith(("https://", "http://")):
            errors.append(f"{name}: invalid source URL scheme: {url!r}.")

    return errors


class Command(BaseCommand):
    help = (
        "Validate and populate DriverProfile records for the 2025 opening lineup "
        f"(statistics cutoff: {STATS_CUTOFF_DATE.isoformat()})."
    )

    def add_arguments(self, parser):
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="Validate records and preview changes without writing to the database.",
        )
        parser.add_argument(
            "--overwrite",
            action="store_true",
            help="Update existing DriverProfile records instead of preserving them.",
        )
        parser.add_argument(
            "--strict",
            action="store_true",
            help="Exit with an error if any driver in the dataset is missing or duplicated in the database.",
        )

    def handle(self, *args, **options):
        dry_run = options["dry_run"]
        overwrite = options["overwrite"]
        strict = options["strict"]

        # 1. Validate every record in the dataset first
        validation_errors = []
        seen_names = set()
        for record in DRIVER_PROFILES_DATA:
            key = (record.get("name") or "").strip().casefold()
            if key in seen_names:
                validation_errors.append(f"Duplicate dataset entry for: {record.get('name')}")
            seen_names.add(key)
            validation_errors.extend(validate_profile_record(record))

        if validation_errors:
            for err in validation_errors:
                self.stderr.write(self.style.ERROR(f"VALIDATION ERROR: {err}"))
            raise CommandError(f"Aborted due to {len(validation_errors)} validation error(s).")

        self.stdout.write(
            f"Validated {len(DRIVER_PROFILES_DATA)} driver profile record(s) "
            f"(stats cutoff: {STATS_CUTOFF_DATE.isoformat()})."
        )

        # 2. Match against existing Driver rows (never create or delete Driver rows)
        by_name = {}
        for driver in Driver.objects.all().order_by("pk"):
            by_name.setdefault(driver.name.strip().casefold(), []).append(driver)

        existing_profiles = {
            p.driver_id: p for p in DriverProfile.objects.all()
        }

        to_create = []
        to_update = []
        preserved = []
        missing = []

        for record in DRIVER_PROFILES_DATA:
            name = record["name"]
            matches = by_name.get(name.strip().casefold(), [])
            if len(matches) != 1:
                reason = "missing" if len(matches) == 0 else f"duplicate ({len(matches)} rows)"
                missing.append((name, reason))
                continue

            driver = matches[0]
            defaults = {field: record[field] for field in PROFILE_FIELDS}
            if driver.pk not in existing_profiles:
                to_create.append((driver, defaults))
            elif overwrite:
                to_update.append((driver, defaults, existing_profiles[driver.pk]))
            else:
                preserved.append(driver)

        if dry_run:
            self.stdout.write(self.style.WARNING("DRY RUN — no database writes performed."))
            for driver, _ in to_create:
                self.stdout.write(f"  [CREATE]   {driver.name} (Driver ID {driver.pk})")
            for driver, _, _ in to_update:
                self.stdout.write(f"  [OVERWRITE] {driver.name} (Driver ID {driver.pk})")
            for driver in preserved:
                self.stdout.write(f"  [PRESERVE] {driver.name} (Driver ID {driver.pk} — already exists)")
            for name, reason in missing:
                self.stdout.write(self.style.WARNING(f"  [SKIP]     {name}: {reason}"))
        else:
            with transaction.atomic():
                for driver, defaults in to_create:
                    DriverProfile.objects.create(driver=driver, **defaults)
                for driver, defaults, profile in to_update:
                    for field, value in defaults.items():
                        setattr(profile, field, value)
                    profile.save()

        summary = (
            f"{'Would create' if dry_run else 'Created'}: {len(to_create)} | "
            f"{'Would overwrite' if dry_run else 'Overwritten'}: {len(to_update)} | "
            f"Preserved: {len(preserved)} | "
            f"Skipped: {len(missing)}"
        )
        self.stdout.write(self.style.SUCCESS(summary))

        if missing and strict:
            raise CommandError(
                f"Strict mode failed: {len(missing)} driver(s) could not be matched uniquely."
            )
