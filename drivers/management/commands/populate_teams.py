from datetime import date

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from drivers.data.teams_2025 import STATS_CUTOFF_DATE, TEAMS_2025_DATA
from drivers.models import Driver, Team

TEAM_FIELDS = (
    "slug",
    "full_name",
    "team_color",
    "country",
    "headquarters",
    "team_principal",
    "first_entry_year",
    "chassis",
    "power_unit",
    "constructor_championships",
    "race_victories",
    "pole_positions",
    "podium_finishes",
    "biography",
    "notable_achievements",
    "car_image",
    "stats_as_of",
    "sources",
)


def validate_team_record(record):
    errors = []
    name = (record.get("name") or "").strip()
    slug = (record.get("slug") or "").strip()
    if not name or not slug:
        return ["Team record missing required 'name' or 'slug'."]

    if not record.get("full_name"):
        errors.append(f"{name}: missing full_name.")
    if not record.get("country") or not record.get("headquarters"):
        errors.append(f"{name}: missing country or headquarters.")

    year = record.get("first_entry_year")
    if year is not None and (not isinstance(year, int) or not (1950 <= year <= 2030)):
        errors.append(f"{name}: invalid first_entry_year: {year!r}.")

    for key in ("constructor_championships", "race_victories", "pole_positions", "podium_finishes"):
        val = record.get(key)
        if val is not None and (not isinstance(val, int) or val < 0):
            errors.append(f"{name}: {key} must be a non-negative integer or None.")

    cutoff = record.get("stats_as_of")
    if cutoff is not None and not isinstance(cutoff, date):
        errors.append(f"{name}: stats_as_of must be a datetime.date or None.")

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
        "Validate and populate the 10 Formula 1 Team records for the 2025 opening lineup "
        f"(constructor stats cutoff: {STATS_CUTOFF_DATE.isoformat()})."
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
            help="Update existing Team records instead of preserving them.",
        )
        parser.add_argument(
            "--strict",
            action="store_true",
            help="Exit with an error if any team does not match exactly 2 existing Driver rows.",
        )

    def handle(self, *args, **options):
        dry_run = options["dry_run"]
        overwrite = options["overwrite"]
        strict = options["strict"]

        validation_errors = []
        seen_names = set()
        seen_slugs = set()
        for record in TEAMS_2025_DATA:
            name_key = (record.get("name") or "").strip().casefold()
            slug_key = (record.get("slug") or "").strip().casefold()
            if name_key in seen_names:
                validation_errors.append(f"Duplicate team name: {record.get('name')}")
            if slug_key in seen_slugs:
                validation_errors.append(f"Duplicate team slug: {record.get('slug')}")
            seen_names.add(name_key)
            seen_slugs.add(slug_key)
            validation_errors.extend(validate_team_record(record))

        if validation_errors:
            for err in validation_errors:
                self.stderr.write(self.style.ERROR(f"VALIDATION ERROR: {err}"))
            raise CommandError(f"Aborted due to {len(validation_errors)} validation error(s).")

        # Validate exact mapping to existing Driver.team rows (never modifies Driver!)
        drivers_by_team = {}
        for driver in Driver.objects.all().order_by("name", "pk"):
            drivers_by_team.setdefault(driver.team, []).append(driver)

        driver_mismatches = []
        for record in TEAMS_2025_DATA:
            name = record["name"]
            matched = drivers_by_team.get(name, [])
            if len(matched) != 2:
                driver_mismatches.append((name, len(matched)))

        self.stdout.write(
            f"Validated {len(TEAMS_2025_DATA)} team record(s) "
            f"(stats cutoff: {STATS_CUTOFF_DATE.isoformat()})."
        )

        existing_teams = {t.name: t for t in Team.objects.all()}
        to_create = []
        to_update = []
        preserved = []

        for record in TEAMS_2025_DATA:
            name = record["name"]
            defaults = {field: record[field] for field in TEAM_FIELDS}
            if name not in existing_teams:
                to_create.append((name, defaults, drivers_by_team.get(name, [])))
            elif overwrite:
                to_update.append((existing_teams[name], defaults, drivers_by_team.get(name, [])))
            else:
                preserved.append(existing_teams[name])

        if dry_run:
            self.stdout.write(self.style.WARNING("DRY RUN — no database writes performed."))
            for name, defaults, drvs in to_create:
                dnames = ", ".join(d.name for d in drvs) or "none"
                self.stdout.write(
                    f"  [CREATE]    {name} (/{defaults['slug']}/, {defaults['chassis']}) — drivers: {dnames}"
                )
            for team, defaults, drvs in to_update:
                dnames = ", ".join(d.name for d in drvs) or "none"
                self.stdout.write(
                    f"  [OVERWRITE] {team.name} (/{defaults['slug']}/) — drivers: {dnames}"
                )
            for team in preserved:
                self.stdout.write(f"  [PRESERVE]  {team.name} (already exists)")
            for name, count in driver_mismatches:
                self.stdout.write(
                    self.style.WARNING(
                        f"  [CHECK]     {name}: matched {count} Driver row(s) (expected 2)"
                    )
                )
        else:
            with transaction.atomic():
                for name, defaults, _ in to_create:
                    Team.objects.create(name=name, **defaults)
                for team, defaults, _ in to_update:
                    for field, value in defaults.items():
                        setattr(team, field, value)
                    team.save()

        summary = (
            f"{'Would create' if dry_run else 'Created'}: {len(to_create)} | "
            f"{'Would overwrite' if dry_run else 'Overwritten'}: {len(to_update)} | "
            f"Preserved: {len(preserved)} | "
            f"Driver-count mismatches: {len(driver_mismatches)}"
        )
        self.stdout.write(self.style.SUCCESS(summary))

        if driver_mismatches and strict:
            raise CommandError(
                f"Strict mode failed: {len(driver_mismatches)} team(s) did not match exactly 2 drivers."
            )
