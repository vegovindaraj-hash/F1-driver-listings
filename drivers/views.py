import json
from pathlib import Path
from urllib.parse import urlencode, urlsplit

from .models import Circuit, ConstructorStanding, Driver, DriverStanding, GrandPrix, RaceResult, Team
from django.conf import settings
from django.core.exceptions import ObjectDoesNotExist
from django.db import OperationalError, ProgrammingError
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

VALID_SORTS = ("name-asc", "name-desc", "number-asc", "team-asc")


def _extract_filter_state(request):
    q = (request.GET.get("q") or "").strip()
    team = (request.GET.get("team") or "").strip()
    sort = (request.GET.get("sort") or "name-asc").strip()
    if sort not in VALID_SORTS:
        sort = "name-asc"

    params = {}
    if q:
        params["q"] = q
    if team:
        params["team"] = team
    if sort != "name-asc":
        params["sort"] = sort

    query_string = urlencode(params)
    return q, team, sort, query_string


def _ordered_drivers_for_state(q, team, sort):
    qs = Driver.objects.all()
    if team:
        qs = qs.filter(team=team)
    if q:
        numeric_q = q.lstrip("#")
        name_filter = (
            Q(name__icontains=q)
            | Q(team__icontains=q)
            | Q(nationality__icontains=q)
        )
        if numeric_q.isdigit():
            name_filter |= Q(number=int(numeric_q))
        qs = qs.filter(name_filter)

    if sort == "name-desc":
        return list(qs.order_by("-name", "pk"))
    if sort == "number-asc":
        return list(qs.order_by("number", "name", "pk"))
    if sort == "team-asc":
        return list(qs.order_by("team", "name", "pk"))
    return list(qs.order_by("name", "pk"))


def _get_safe_next_url(request):
    candidate = (request.POST.get("next") or request.GET.get("next") or "").strip()
    if not candidate:
        return None
    if not url_has_allowed_host_and_scheme(
        url=candidate,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        return None
    parsed_path = urlsplit(candidate).path
    if parsed_path in (reverse("login"), reverse("register"), reverse("logout")):
        return None
    return candidate


def register(request):
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = UserCreationForm()

    return render(request, "register.html", {"form": form})


def user_login(request):
    if request.user.is_authenticated:
        return redirect("home")

    next_url = _get_safe_next_url(request)

    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            login(request, form.get_user())
            return redirect(next_url or "home")
    else:
        form = AuthenticationForm()

    return render(request, "login.html", {"form": form, "next": next_url or ""})


@login_required(login_url="login")
def home(request):
    drivers = Driver.objects.all().order_by("name")

    teams = Driver.objects.values_list(
        "team", flat=True
    ).distinct().order_by("team")

    return render(request, "home.html", {
        "drivers": drivers,
        "teams": teams
    })


@login_required(login_url="login")
def driver_detail(request, driver_id):
    driver = get_object_or_404(
        Driver.objects.select_related("profile"),
        pk=driver_id,
    )

    try:
        profile = driver.profile
    except ObjectDoesNotExist:
        profile = None

    q, team, sort, query_string = _extract_filter_state(request)
    ordered = _ordered_drivers_for_state(q, team, sort)
    if not any(d.pk == driver.pk for d in ordered):
        ordered = list(Driver.objects.all().order_by("name", "pk"))

    prev_driver = None
    next_driver = None
    if len(ordered) > 1:
        idx = next(i for i, d in enumerate(ordered) if d.pk == driver.pk)
        prev_driver = ordered[(idx - 1) % len(ordered)]
        next_driver = ordered[(idx + 1) % len(ordered)]

    name_parts = driver.name.strip().split(" ", 1)
    first_name = name_parts[0] if len(name_parts) == 2 else ""
    surname = name_parts[1] if len(name_parts) == 2 else name_parts[0]

    suffix = f"?{query_string}" if query_string else ""
    back_url = reverse("home") + suffix
    prev_url = reverse("driver_detail", args=[prev_driver.pk]) + suffix if prev_driver else ""
    next_url = reverse("driver_detail", args=[next_driver.pk]) + suffix if next_driver else ""
    try:
        team_obj = Team.objects.filter(name=driver.team).only("slug", "chassis", "full_name").first()
    except (OperationalError, ProgrammingError) as exc:
        if "drivers_team" not in str(exc).lower():
            raise
        team_obj = None

    return render(request, "driver_detail.html", {
        "driver": driver,
        "profile": profile,
        "team_obj": team_obj,
        "first_name": first_name,
        "surname": surname,
        "back_url": back_url,
        "prev_driver": prev_driver,
        "next_driver": next_driver,
        "prev_url": prev_url,
        "next_url": next_url,
    })


def _load_team_photo_credits():
    manifest_path = Path(settings.BASE_DIR) / "drivers" / "data" / "team_photos_manifest.json"
    if not manifest_path.exists():
        return {}
    try:
        return json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


@login_required(login_url="login")
def teams_list(request):
    teams = list(Team.objects.all().order_by("name"))
    credits_map = _load_team_photo_credits()
    drivers_by_team = {}
    for driver in Driver.objects.all().order_by("number", "name", "pk"):
        drivers_by_team.setdefault(driver.team, []).append(driver)

    team_entries = []
    displayed_credits = []
    for team in teams:
        credit = credits_map.get(team.slug) if team.car_image else None
        team_entries.append({
            "team": team,
            "drivers": drivers_by_team.get(team.name, []),
            "photo_credit": credit,
        })
        if credit:
            displayed_credits.append(credit)

    return render(request, "teams.html", {
        "team_entries": team_entries,
        "photo_credits": displayed_credits,
        "total_teams": len(team_entries),
        "total_drivers": sum(len(entry["drivers"]) for entry in team_entries),
    })


@login_required(login_url="login")
def team_detail(request, team_slug):
    team = get_object_or_404(Team, slug=team_slug)
    credits_map = _load_team_photo_credits()
    photo_credit = credits_map.get(team.slug) if team.car_image else None
    team_drivers = list(
        Driver.objects.filter(team=team.name).select_related("profile").order_by("number", "name", "pk")
    )

    all_teams = list(Team.objects.all().order_by("name"))
    prev_team = None
    next_team = None
    if len(all_teams) > 1:
        idx = next(i for i, t in enumerate(all_teams) if t.pk == team.pk)
        prev_team = all_teams[(idx - 1) % len(all_teams)]
        next_team = all_teams[(idx + 1) % len(all_teams)]

    return render(request, "team_detail.html", {
        "team": team,
        "photo_credit": photo_credit,
        "team_drivers": team_drivers,
        "prev_team": prev_team,
        "next_team": next_team,
    })


@login_required(login_url="login")
def standings(request):
    season = 2025
    active_tab = "constructors" if request.GET.get("tab") == "constructors" else "drivers"
    credits_map = _load_team_photo_credits()

    driver_rows_raw = list(
        DriverStanding.objects.filter(season=season)
        .select_related("driver", "team")
        .order_by("position")
    )
    max_driver_pts = float(driver_rows_raw[0].points) if driver_rows_raw else 1.0
    if max_driver_pts <= 0:
        max_driver_pts = 1.0

    driver_rows = []
    for row in driver_rows_raw:
        pts = float(row.points)
        gap = max_driver_pts - pts
        gap_str = "Leader" if row.position == 1 else (
            f"-{int(gap)}" if gap.is_integer() else f"-{gap:.1f}"
        )
        bar_pct = round((pts / max_driver_pts) * 100.0, 2)
        initials = "".join(part[0] for part in row.driver_name.split()[:2]).upper()
        opening_team_differs = bool(row.driver and row.team and row.driver.team != row.team.name)
        driver_rows.append({
            "obj": row,
            "gap": gap_str,
            "bar_pct": bar_pct,
            "initials": initials,
            "opening_team": row.driver.team if opening_team_differs else "",
            "is_equal_prev": (
                len(driver_rows) > 0 and driver_rows[-1]["obj"].points == row.points
            ),
        })

    # Visual podium order for desktop: #2 left, #1 center (raised), #3 right
    podium_top3 = driver_rows[:3]
    podium_order = []
    if len(podium_top3) == 3:
        podium_order = [
            {"rank_class": "podium-card--silver", "medal": "2nd", "item": podium_top3[1]},
            {"rank_class": "podium-card--gold", "medal": "Champion", "item": podium_top3[0]},
            {"rank_class": "podium-card--bronze", "medal": "3rd", "item": podium_top3[2]},
        ]
    else:
        classes = ("podium-card--gold", "podium-card--silver", "podium-card--bronze")
        labels = ("Champion", "2nd", "3rd")
        podium_order = [
            {"rank_class": classes[i], "medal": labels[i], "item": item}
            for i, item in enumerate(podium_top3)
        ]

    constructor_rows_raw = list(
        ConstructorStanding.objects.filter(season=season)
        .select_related("team")
        .order_by("position")
    )
    max_team_pts = float(constructor_rows_raw[0].points) if constructor_rows_raw else 1.0
    if max_team_pts <= 0:
        max_team_pts = 1.0
    total_constructor_pts = sum(float(r.points) for r in constructor_rows_raw) or 1.0

    constructor_rows = []
    displayed_credits = []
    seen_credit_slugs = set()
    for row in constructor_rows_raw:
        pts = float(row.points)
        gap = max_team_pts - pts
        gap_str = "Leader" if row.position == 1 else (
            f"-{int(gap)}" if gap.is_integer() else f"-{gap:.1f}"
        )
        bar_pct = round((pts / max_team_pts) * 100.0, 2)
        share_pct = round((pts / total_constructor_pts) * 100.0, 1)
        credit = None
        if row.team and row.team.car_image:
            credit = credits_map.get(row.team.slug)
            if credit and row.team.slug not in seen_credit_slugs:
                displayed_credits.append(credit)
                seen_credit_slugs.add(row.team.slug)
        constructor_rows.append({
            "obj": row,
            "gap": gap_str,
            "bar_pct": bar_pct,
            "share_pct": share_pct,
            "photo_credit": credit,
        })

    champion_constructor = constructor_rows[0] if constructor_rows else None
    total_points_int = int(total_constructor_pts) if total_constructor_pts.is_integer() else total_constructor_pts

    return render(request, "standings.html", {
        "season": season,
        "active_tab": active_tab,
        "driver_rows": driver_rows,
        "podium_order": podium_order,
        "constructor_rows": constructor_rows,
        "champion_constructor": champion_constructor,
        "total_drivers": len(driver_rows),
        "total_constructors": len(constructor_rows),
        "total_points_label": f"{total_points_int:,}",
        "photo_credits": displayed_credits,
        "drivers_source_url": "https://www.formula1.com/en/results/2025/drivers",
        "constructors_source_url": "https://www.formula1.com/en/results/2025/team",
    })


def _load_circuit_media_credits():
    manifest_path = Path(settings.BASE_DIR) / "drivers" / "data" / "circuit_media_manifest.json"
    if not manifest_path.exists():
        return {}
    try:
        return json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


@login_required(login_url="login")
def calendar_list(request):
    season = 2025
    credits_map = _load_circuit_media_credits()
    gps = list(
        GrandPrix.objects.filter(season=season)
        .select_related("circuit", "winning_team")
        .prefetch_related("results__driver", "results__team")
        .order_by("round_number")
    )

    events = []
    months_seen = {}
    countries_seen = set()
    sprint_count = 0
    winner_names = set()
    displayed_credits = []

    for gp in gps:
        results = list(gp.results.all())
        winner = next((r for r in results if r.position == 1), None)
        if winner:
            winner_names.add(winner.driver_name)
        if gp.is_sprint:
            sprint_count += 1
        month_key = gp.race_date.strftime("%Y-%m")
        months_seen[month_key] = gp.race_date.strftime("%B %Y")
        countries_seen.add(gp.circuit.country)
        credit = credits_map.get(gp.circuit.slug) if gp.circuit.track_map_path else None
        if credit:
            displayed_credits.append(credit)
        events.append({
            "gp": gp,
            "circuit": gp.circuit,
            "winner": winner,
            "month_key": month_key,
            "month_label": gp.race_date.strftime("%B"),
            "same_month": gp.weekend_start.month == gp.weekend_end.month,
            "media_credit": credit,
        })

    months = [{"value": k, "label": v} for k, v in sorted(months_seen.items())]
    countries = sorted(countries_seen)

    return render(request, "calendar.html", {
        "season": season,
        "events": events,
        "months": months,
        "countries": countries,
        "total_races": len(events),
        "sprint_count": sprint_count,
        "winner_count": len(winner_names),
        "media_credits": displayed_credits,
    })


@login_required(login_url="login")
def circuit_detail(request, circuit_slug):
    season = 2025
    circuit = get_object_or_404(Circuit, slug=circuit_slug)
    credits_map = _load_circuit_media_credits()
    media_credit = credits_map.get(circuit.slug) if circuit.track_map_path else None

    gp = (
        GrandPrix.objects.filter(season=season, circuit=circuit)
        .select_related("winning_team")
        .first()
    )
    results = []
    podium = []
    if gp:
        results = list(
            RaceResult.objects.filter(grand_prix=gp)
            .select_related("driver", "driver_standing", "team")
            .order_by("position")
        )
        podium = [r for r in results if r.position in (1, 2, 3)]

    all_gps = list(
        GrandPrix.objects.filter(season=season)
        .select_related("circuit")
        .order_by("round_number")
    )
    prev_gp = None
    next_gp = None
    if gp and len(all_gps) > 1:
        idx = next(i for i, g in enumerate(all_gps) if g.pk == gp.pk)
        prev_gp = all_gps[(idx - 1) % len(all_gps)]
        next_gp = all_gps[(idx + 1) % len(all_gps)]

    return render(request, "circuit_detail.html", {
        "season": season,
        "circuit": circuit,
        "gp": gp,
        "results": results,
        "podium": podium,
        "has_full_grid": len(results) >= 18,
        "prev_gp": prev_gp,
        "next_gp": next_gp,
        "media_credit": media_credit,
    })

@require_POST
def user_logout(request):
    logout(request)
    return redirect("login")