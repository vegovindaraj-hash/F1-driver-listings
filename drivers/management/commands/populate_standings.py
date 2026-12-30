"""Validate and populate official final 2025 F1 championship standings.

Never modifies `Driver`, `DriverProfile`, or `Team` records. Matches existing
opening-lineup drivers and teams optionally (leaving Franco Colapinto's
`driver` FK null). Safe to rerun: preserves existing records unless
`--overwrite` is passed.
"""

from decimal import Decimal

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from drivers.data.standings_2025 import (
    CONSTRUCTOR_STANDINGS_2025,
    CONSTRUCTORS_SOURCE_URL,
    DRIVER_STANDINGS_2025,
    DRIVERS_SOURCE_URL,
    SEASON,
)
from drivers.models import ConstructorStanding, Driver, DriverStanding, Team


def _validate_seed_data():
    errors = []
    if not DRIVERS_SOURCE_URL.startswith("https://") or not CONSTRUCTORS_SOURCE_URL.startswith("https://"):
        errors.append("Source URLs must use HTTPS.")

    # Driver standings integrity
    d_positions = [r["position"] for r in DRIVER_STANDINGS_2025]
    if d_positions != list(range(1, len(DRIVER_STANDINGS_2025) + 1)):
        errors.append(f"Driver positions must be contiguous 1..{len(DRIVER_STANDINGS_2025)}: got {d_positions}")
    d_names = [r["driver_name"] for r in DRIVER_STANDINGS_2025]
    if len(d_names) != len(set(d_names)):
        errors.append("Duplicate driver_name in DRIVER_STANDINGS_2025.")
    prev_pts = None
    for row in DRIVER_STANDINGS_2025:
        pts = row["points"]
        if not isinstance(pts, Decimal) or pts < 0:
            errors.append(f"Invalid points for {row['driver_name']}: {pts!r}")
        if prev_pts is not None and pts > prev_pts:
            errors.append(f"Driver standings out of descending points order at P{row['position']}.")
        prev_pts = pts

    # Constructor standings integrity
    c_positions = [r["position"] for r in CONSTRUCTOR_STANDINGS_2025]
    if c_positions != list(range(1, len(CONSTRUCTOR_STANDINGS_2025) + 1)):
        errors.append(f"Constructor positions must be contiguous 1..{len(CONSTRUCTOR_STANDINGS_2025)}: got {c_positions}")
    c_names = [r["team_name"] for r in CONSTRUCTOR_STANDINGS_2025]
    if len(c_names) != len(set(c_names)):
        errors.append("Duplicate team_name in CONSTRUCTOR_STANDINGS_2025.")
    prev_cpts = None
    for row in CONSTRUCTOR_STANDINGS_2025:
        pts = row["points"]
        if not isinstance(pts, Decimal) or pts < 0:
            errors.append(f"Invalid points for {row['team_name']}: {pts!r}")
        if prev_cpts is not None and pts > prev_cpts:
            errors.append(f"Constructor standings out of descending points order at P{row['position']}.")
        prev_cpts = pts

    # Total points cross-check (exact conservation across all mid-season swaps!)
    d_sum = sum(r["points"] for r in DRIVER_STANDINGS_2025)
    c_sum = sum(r["points"] for r in CONSTRUCTOR_STANDINGS_2025)
    if d_sum != c_sum:
        errors.append(f"Points sum mismatch: drivers total {d_sum} != constructors total {c_sum}")

    return errors


class Command(BaseCommand):
    help = (
        f"Validate and populate official final {SEASON} Formula 1 DriverStanding (21 rows) "
        "and ConstructorStanding (10 rows) records."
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
            help="Update existing standing records instead of preserving them.",
        )
        parser.add_argument(
            "--strict",
            action="store_true",
            help="Fail if expected existing Driver or Team matches are missing.",
        )

    def handle(self, *args, **options):
        dry_run = options["dry_run"]
        overwrite = options["overwrite"]
        strict = options["strict"]

        errors = _validate_seed_data()
        if errors:
            for err in errors:
                self.stderr.write(self.style.ERROR(f"VALIDATION ERROR: {err}"))
            raise CommandError(f"Aborted due to {len(errors)} validation error(s).")

        drivers_by_name = {d.name: d for d in Driver.objects.all()}
        teams_by_slug = {t.slug: t for t in Team.objects.all()}

        missing_links = []
        d_plan = []
        for row in DRIVER_STANDINGS_2025:
            match_name = row["driver_match_name"]
            drv = drivers_by_name.get(match_name) if match_name else None
            if match_name and drv is None:
                missing_links.append(f"Driver '{match_name}' not found for P{row['position']} {row['driver_name']}")
            tm = teams_by_slug.get(row["team_slug"])
            if tm is None:
                missing_links.append(f"Team slug '{row['team_slug']}' not found for P{row['position']} {row['driver_name']}")
            d_plan.append((row, drv, tm))

        c_plan = []
        for row in CONSTRUCTOR_STANDINGS_2025:
            tm = teams_by_slug.get(row["team_slug"])
            if tm is None:
                missing_links.append(f"Team slug '{row['team_slug']}' not found for constructor P{row['position']} {row['team_name']}")
            c_plan.append((row, tm))

        if missing_links and strict:
            for msg in missing_links:
                self.stderr.write(self.style.ERROR(f"LINK ERROR: {msg}"))
            raise CommandError(f"Strict mode failed: {len(missing_links)} missing optional link(s).")

        existing_d = {s.position: s for s in DriverStanding.objects.filter(season=SEASON)}
        existing_c = {s.position: s for s in ConstructorStanding.objects.filter(season=SEASON)}

        d_create = d_update = d_preserve = 0
        c_create = c_update = c_preserve = 0

        self.stdout.write(
            f"Validated {len(DRIVER_STANDINGS_2025)} driver standing(s) and "
            f"{len(CONSTRUCTOR_STANDINGS_2025)} constructor standing(s) for season {SEASON} "
            f"(total points conserved: {sum(r['points'] for r in DRIVER_STANDINGS_2025)})."
        )

        if dry_run:
            self.stdout.write(self.style.WARNING("DRY RUN — no database writes performed."))
            self.stdout.write("Drivers' Championship:")
            for row, drv, tm in d_plan:
                pos = row["position"]
                dlink = f"Driver#{drv.pk}" if drv else "none (not in opening roster)"
                tlink = f"/{tm.slug}/" if tm else "unlinked"
                if pos not in existing_d:
                    d_create += 1
                    tag = "CREATE"
                elif overwrite:
                    d_update += 1
                    tag = "OVERWRITE"
                else:
                    d_preserve += 1
                    tag = "PRESERVE"
                self.stdout.write(
                    f"  [{tag:9}] P{pos:02d} {row['driver_name']} ({row['nationality_code']}) "
                    f"| {row['team_name']} | {row['points']} pts | driver={dlink} | team={tlink}"
                )
            self.stdout.write("Constructors' Championship:")
            for row, tm in c_plan:
                pos = row["position"]
                tlink = f"/{tm.slug}/" if tm else "unlinked"
                if pos not in existing_c:
                    c_create += 1
                    tag = "CREATE"
                elif overwrite:
                    c_update += 1
                    tag = "OVERWRITE"
                else:
                    c_preserve += 1
                    tag = "PRESERVE"
                self.stdout.write(
                    f"  [{tag:9}] P{pos:02d} {row['team_name']} | {row['points']} pts | team={tlink}"
                )
        else:
            with transaction.atomic():
                for row, drv, tm in d_plan:
                    pos = row["position"]
                    defaults = {
                        "driver_name": row["driver_name"],
                        "nationality_code": row["nationality_code"],
                        "team_name": row["team_name"],
                        "team_color": row["team_color"],
                        "points": row["points"],
                        "driver": drv,
                        "team": tm,
                        "source_url": DRIVERS_SOURCE_URL,
                        "notes": row["notes"],
                    }
                    if pos not in existing_d:
                        DriverStanding.objects.create(season=SEASON, position=pos, **defaults)
                        d_create += 1
                    elif overwrite:
                        obj = existing_d[pos]
                        for k, v in defaults.items():
                            setattr(obj, k, v)
                        obj.save()
                        d_update += 1
                    else:
                        d_preserve += 1

                for row, tm in c_plan:
                    pos = row["position"]
                    defaults = {
                        "team_name": row["team_name"],
                        "team_color": row["team_color"],
                        "points": row["points"],
                        "team": tm,
                        "source_url": CONSTRUCTORS_SOURCE_URL,
                        "notes": row["notes"],
                    }
                    if pos not in existing_c:
                        ConstructorStanding.objects.create(season=SEASON, position=pos, **defaults)
                        c_create += 1
                    elif overwrite:
                        obj = existing_c[pos]
                        for k, v in defaults.items():
                            setattr(obj, k, v)
                        obj.save()
                        c_update += 1
                    else:
                        c_preserve += 1

        verb_c = "Would create" if dry_run else "Created"
        verb_u = "Would overwrite" if dry_run else "Overwritten"
        self.stdout.write(
            self.style.SUCCESS(
                f"Drivers — {verb_c}: {d_create} | {verb_u}: {d_update} | Preserved: {d_preserve}"
            )
        )
        self.stdout.write(
            self.style.SUCCESS(
                f"Constructors — {verb_c}: {c_create} | {verb_u}: {c_update} | Preserved: {c_preserve}"
            )
        )
        if missing_links:
            self.stdout.write(self.style.WARNING(f"Missing optional links: {len(missing_links)}"))
