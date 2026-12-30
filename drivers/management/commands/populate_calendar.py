"""Validate and populate the 2025 F1 circuits, Grands Prix, and podium results.

Never modifies existing `Driver`, `DriverProfile`, `Team`, `DriverStanding`, or
`ConstructorStanding` records. Safe to rerun: preserves existing records
unless `--overwrite` is supplied.
"""

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from drivers.data.calendar_2025 import CALENDAR_2025, SEASON, TEAM_META
from drivers.models import Circuit, Driver, DriverStanding, GrandPrix, RaceResult, Team


def _validate_calendar():
    errors = []
    rounds = [r["round"] for r in CALENDAR_2025]
    if rounds != list(range(1, 25)):
        errors.append(f"Expected contiguous rounds 1..24, got {rounds}")
    slugs = [r["slug"] for r in CALENDAR_2025]
    cslugs = [r["circuit_slug"] for r in CALENDAR_2025]
    if len(slugs) != len(set(slugs)):
        errors.append("Duplicate Grand Prix slug detected.")
    if len(cslugs) != len(set(cslugs)):
        errors.append("Duplicate circuit slug detected.")

    sprint_count = sum(1 for r in CALENDAR_2025 if r["is_sprint"])
    if sprint_count != 6:
        errors.append(f"Expected 6 Sprint weekends in 2025, got {sprint_count}")

    prev_date = None
    for row in CALENDAR_2025:
        if not (row["weekend_start"] <= row["race_date"] <= row["weekend_end"]):
            errors.append(f"Invalid weekend date span for R{row['round']} {row['name']}")
        if prev_date and row["race_date"] <= prev_date:
            errors.append(f"Chronological error at R{row['round']} {row['name']}")
        prev_date = row["race_date"]
        if len(row["podium"]) != 3:
            errors.append(f"Expected 3 verified podium finishers for R{row['round']}")
        if row["winning_constructor"] not in TEAM_META:
            errors.append(f"Unknown winning constructor {row['winning_constructor']!r} at R{row['round']}")
        elif row["podium"][0][1] != row["winning_constructor"]:
            errors.append(f"Winner team mismatch at R{row['round']}")
        for _, team_name in row["podium"]:
            if team_name not in TEAM_META:
                errors.append(f"Unknown podium team {team_name!r} at R{row['round']}")
        if not row["source_url"].startswith("https://"):
            errors.append(f"Invalid source URL at R{row['round']}")
    return errors


class Command(BaseCommand):
    help = (
        f"Validate and populate {SEASON} Formula 1 Circuit (24), GrandPrix (24), "
        "and verified podium RaceResult (72) records."
    )

    def add_arguments(self, parser):
        parser.add_argument("--dry-run", action="store_true", help="Preview changes without DB writes.")
        parser.add_argument("--overwrite", action="store_true", help="Overwrite existing rows.")
        parser.add_argument("--strict", action="store_true", help="Fail if expected Team/Driver links are missing.")

    def handle(self, *args, **options):
        dry_run = options["dry_run"]
        overwrite = options["overwrite"]
        strict = options["strict"]

        errors = _validate_calendar()
        if errors:
            for e in errors:
                self.stderr.write(self.style.ERROR(f"VALIDATION ERROR: {e}"))
            raise CommandError(f"Aborted due to {len(errors)} validation error(s).")

        drivers_by_name = {d.name: d for d in Driver.objects.all()}
        teams_by_slug = {t.slug: t for t in Team.objects.all()}
        standings_by_name = {s.driver_name: s for s in DriverStanding.objects.filter(season=SEASON)}

        missing_links = []
        for row in CALENDAR_2025:
            win_slug = TEAM_META[row["winning_constructor"]][0]
            if win_slug not in teams_by_slug:
                missing_links.append(f"Team slug '{win_slug}' missing for R{row['round']} winner")
            for drv_name, tm_name in row["podium"]:
                if drv_name not in drivers_by_name:
                    missing_links.append(f"Driver '{drv_name}' missing for R{row['round']}")
                if TEAM_META[tm_name][0] not in teams_by_slug:
                    missing_links.append(f"Team slug '{TEAM_META[tm_name][0]}' missing for R{row['round']}")

        if missing_links and strict:
            for msg in missing_links:
                self.stderr.write(self.style.ERROR(f"LINK ERROR: {msg}"))
            raise CommandError(f"Strict mode failed: {len(missing_links)} missing optional link(s).")

        existing_circuits = {c.slug: c for c in Circuit.objects.all()}
        existing_gps = {g.round_number: g for g in GrandPrix.objects.filter(season=SEASON)}
        existing_results = {
            (r.grand_prix.round_number, r.position): r
            for r in RaceResult.objects.filter(grand_prix__season=SEASON).select_related("grand_prix")
        }

        c_new = c_upd = c_pre = 0
        g_new = g_upd = g_pre = 0
        r_new = r_upd = r_pre = 0

        self.stdout.write(
            f"Validated {len(CALENDAR_2025)} Grands Prix (6 Sprint weekends, 72 podium results) for season {SEASON}."
        )

        if dry_run:
            self.stdout.write(self.style.WARNING("DRY RUN — no database writes performed."))
            for row in CALENDAR_2025:
                c_tag = "CREATE" if row["circuit_slug"] not in existing_circuits else ("OVERWRITE" if overwrite else "PRESERVE")
                g_tag = "CREATE" if row["round"] not in existing_gps else ("OVERWRITE" if overwrite else "PRESERVE")
                if c_tag == "CREATE":
                    c_new += 1
                elif c_tag == "OVERWRITE":
                    c_upd += 1
                else:
                    c_pre += 1
                if g_tag == "CREATE":
                    g_new += 1
                elif g_tag == "OVERWRITE":
                    g_upd += 1
                else:
                    g_pre += 1
                for pos in (1, 2, 3):
                    key = (row["round"], pos)
                    if key not in existing_results:
                        r_new += 1
                    elif overwrite:
                        r_upd += 1
                    else:
                        r_pre += 1
                sprint = " [SPRINT]" if row["is_sprint"] else ""
                self.stdout.write(
                    f"  R{row['round']:02d} {row['race_date']} | {row['name']}{sprint} | "
                    f"{row['circuit_name']} ({row['length_km']} km, {row['scheduled_laps']}L) | "
                    f"P1 {row['podium'][0][0]} ({row['winning_constructor']})"
                )
        else:
            with transaction.atomic():
                for row in CALENDAR_2025:
                    c_defaults = {
                        "name": row["circuit_name"],
                        "country": row["country"],
                        "city": row["city"],
                        "country_code": row["country_code"],
                        "circuit_type": row["circuit_type"],
                        "length_km": row["length_km"],
                        "corners": row["corners"],
                        "first_gp_year": row["first_gp_year"],
                        "history": row["history"],
                        "source_url": row["source_url"],
                    }
                    c_slug = row["circuit_slug"]
                    if c_slug not in existing_circuits:
                        circuit = Circuit.objects.create(slug=c_slug, **c_defaults)
                        existing_circuits[c_slug] = circuit
                        c_new += 1
                    elif overwrite:
                        circuit = existing_circuits[c_slug]
                        for k, v in c_defaults.items():
                            setattr(circuit, k, v)
                        circuit.save()
                        c_upd += 1
                    else:
                        circuit = existing_circuits[c_slug]
                        c_pre += 1

                    win_slug = TEAM_META[row["winning_constructor"]][0]
                    g_defaults = {
                        "name": row["name"],
                        "slug": row["slug"],
                        "circuit": circuit,
                        "weekend_start": row["weekend_start"],
                        "weekend_end": row["weekend_end"],
                        "race_date": row["race_date"],
                        "is_sprint": row["is_sprint"],
                        "scheduled_laps": row["scheduled_laps"],
                        "scheduled_distance_km": row["scheduled_distance_km"],
                        "winning_constructor_name": row["winning_constructor"],
                        "winning_team": teams_by_slug.get(win_slug),
                        "race_notes": row["race_notes"],
                        "source_url": row["source_url"],
                    }
                    rnd = row["round"]
                    if rnd not in existing_gps:
                        gp = GrandPrix.objects.create(season=SEASON, round_number=rnd, **g_defaults)
                        existing_gps[rnd] = gp
                        g_new += 1
                    elif overwrite:
                        gp = existing_gps[rnd]
                        for k, v in g_defaults.items():
                            setattr(gp, k, v)
                        gp.save()
                        g_upd += 1
                    else:
                        gp = existing_gps[rnd]
                        g_pre += 1

                    for pos, (drv_name, tm_name) in enumerate(row["podium"], start=1):
                        tm_slug, tm_col = TEAM_META[tm_name]
                        r_defaults = {
                            "driver_name": drv_name,
                            "team_name": tm_name,
                            "team_color": tm_col,
                            "driver": drivers_by_name.get(drv_name),
                            "driver_standing": standings_by_name.get(drv_name),
                            "team": teams_by_slug.get(tm_slug),
                        }
                        key = (rnd, pos)
                        if key not in existing_results:
                            RaceResult.objects.create(grand_prix=gp, position=pos, **r_defaults)
                            r_new += 1
                        elif overwrite:
                            res_obj = existing_results[key]
                            for k, v in r_defaults.items():
                                setattr(res_obj, k, v)
                            res_obj.save()
                            r_upd += 1
                        else:
                            r_pre += 1

        verb_c = "Would create" if dry_run else "Created"
        verb_u = "Would overwrite" if dry_run else "Overwritten"
        self.stdout.write(self.style.SUCCESS(f"Circuits — {verb_c}: {c_new} | {verb_u}: {c_upd} | Preserved: {c_pre}"))
        self.stdout.write(self.style.SUCCESS(f"Grands Prix — {verb_c}: {g_new} | {verb_u}: {g_upd} | Preserved: {g_pre}"))
        self.stdout.write(self.style.SUCCESS(f"Race Results (P1–P3) — {verb_c}: {r_new} | {verb_u}: {r_upd} | Preserved: {r_pre}"))
