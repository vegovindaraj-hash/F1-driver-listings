from decimal import Decimal

from django.db import models


class Driver(models.Model):
    name = models.CharField(max_length=100)
    team = models.CharField(max_length=100)
    number = models.PositiveIntegerField()
    nationality = models.CharField(max_length=100)
    image = models.URLField(max_length=500, blank=True)
    team_color = models.CharField(max_length=20, default="#e10600")

    def __str__(self):
        return self.name


class DriverProfile(models.Model):
    driver = models.OneToOneField(
        Driver,
        on_delete=models.CASCADE,
        related_name="profile",
    )
    date_of_birth = models.DateField(null=True, blank=True)
    birthplace = models.CharField(max_length=150, blank=True)
    height_cm = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        help_text="Height in centimetres (leave blank if unavailable).",
    )
    f1_debut_year = models.PositiveSmallIntegerField(null=True, blank=True)
    first_f1_team = models.CharField(max_length=120, blank=True)
    previous_teams = models.TextField(
        blank=True,
        help_text="Previous Formula 1 teams prior to the 2025 season (comma or line separated).",
    )
    world_championships = models.PositiveSmallIntegerField(null=True, blank=True)
    gp_entries = models.PositiveIntegerField(null=True, blank=True)
    race_victories = models.PositiveIntegerField(null=True, blank=True)
    podium_finishes = models.PositiveIntegerField(null=True, blank=True)
    pole_positions = models.PositiveIntegerField(null=True, blank=True)
    career_points = models.DecimalField(
        max_digits=7,
        decimal_places=1,
        null=True,
        blank=True,
        help_text="Cumulative World Championship points (supports half-points).",
    )
    biography = models.TextField(blank=True)
    notable_achievements = models.TextField(
        blank=True,
        help_text="One achievement per line.",
    )
    stats_as_of = models.DateField(
        null=True,
        blank=True,
        help_text="Cutoff date for career statistics (e.g., 2024-12-08).",
    )
    sources = models.TextField(
        blank=True,
        help_text="Reference URLs (optional 'Label | URL' format), one per line.",
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["driver__name"]
        verbose_name = "Driver profile"
        verbose_name_plural = "Driver profiles"

    def __str__(self):
        return f"{self.driver.name} profile"

    @property
    def previous_teams_list(self):
        if not self.previous_teams:
            return []
        normalized = self.previous_teams.replace("\r\n", "\n").replace("\n", ",")
        return [item.strip() for item in normalized.split(",") if item.strip()]

    @property
    def achievements_list(self):
        if not self.notable_achievements:
            return []
        return [
            line.strip().lstrip("-• ").strip()
            for line in self.notable_achievements.splitlines()
            if line.strip()
        ]

    @property
    def sources_list(self):
        if not self.sources:
            return []
        entries = []
        for line in self.sources.splitlines():
            clean = line.strip()
            if not clean:
                continue
            if "|" in clean:
                label, url = clean.split("|", 1)
                label, url = label.strip(), url.strip()
            else:
                label, url = clean, clean
            if url.startswith(("https://", "http://")):
                entries.append({"label": label or url, "url": url})
        return entries

    @property
    def formatted_points(self):
        if self.career_points is None:
            return None
        value = Decimal(self.career_points)
        if value == value.to_integral_value():
            return f"{int(value):,}"
        return f"{value:,.1f}"

    @property
    def formatted_height(self):
        if self.height_cm is None:
            return None
        meters = self.height_cm / 100
        total_inches = round(self.height_cm / 2.54)
        feet, inches = divmod(total_inches, 12)
        return f"{meters:.2f} m ({feet} ft {inches} in)"


class Team(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True,
        help_text="Matches Driver.team exactly (e.g., 'Ferrari', 'Red Bull Racing').",
    )
    slug = models.SlugField(max_length=100, unique=True)
    full_name = models.CharField(max_length=150)
    team_color = models.CharField(max_length=20, default="#e10600")
    country = models.CharField(
        max_length=100,
        help_text="Licensed racing nationality / country.",
    )
    headquarters = models.CharField(max_length=150)
    team_principal = models.CharField(
        max_length=120,
        blank=True,
        help_text="Team principal at the opening 2025 Australian Grand Prix.",
    )
    first_entry_year = models.PositiveSmallIntegerField(null=True, blank=True)
    chassis = models.CharField(max_length=80, blank=True)
    power_unit = models.CharField(max_length=80, blank=True)
    constructor_championships = models.PositiveSmallIntegerField(null=True, blank=True)
    race_victories = models.PositiveIntegerField(null=True, blank=True)
    pole_positions = models.PositiveIntegerField(null=True, blank=True)
    podium_finishes = models.PositiveIntegerField(null=True, blank=True)
    biography = models.TextField(blank=True)
    notable_achievements = models.TextField(
        blank=True,
        help_text="One achievement per line.",
    )
    car_image = models.CharField(
        max_length=500,
        blank=True,
        help_text="Optional local static path for an authorized 2025 car image (e.g., /static/images/teams/sf-25.jpg).",
    )
    stats_as_of = models.DateField(
        null=True,
        blank=True,
        help_text="Cutoff date for historical constructor statistics (e.g., 2024-12-08).",
    )
    sources = models.TextField(
        blank=True,
        help_text="Reference URLs (optional 'Label | URL' format), one per line.",
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Team"
        verbose_name_plural = "Teams"

    def __str__(self):
        return self.name

    @property
    def achievements_list(self):
        if not self.notable_achievements:
            return []
        return [
            line.strip().lstrip("-• ").strip()
            for line in self.notable_achievements.splitlines()
            if line.strip()
        ]

    @property
    def sources_list(self):
        if not self.sources:
            return []
        entries = []
        for line in self.sources.splitlines():
            clean = line.strip()
            if not clean:
                continue
            if "|" in clean:
                label, url = clean.split("|", 1)
                label, url = label.strip(), url.strip()
            else:
                label, url = clean, clean
            if url.startswith(("https://", "http://")):
                entries.append({"label": label or url, "url": url})
        return entries


def _format_standing_points(value):
    if value is None:
        return "Not available"
    dec = Decimal(value)
    if dec == dec.to_integral_value():
        return f"{int(dec):,}"
    return f"{dec:,.1f}"


class DriverStanding(models.Model):
    season = models.PositiveSmallIntegerField(default=2025, db_index=True)
    position = models.PositiveSmallIntegerField()
    driver_name = models.CharField(
        max_length=120,
        help_text="Official historical display name in the final championship table.",
    )
    nationality_code = models.CharField(
        max_length=10,
        help_text="Three-letter FIA/Formula 1 nationality code (e.g., GBR, NED, ARG).",
    )
    team_name = models.CharField(
        max_length=120,
        help_text="Official team listed in the final championship table (independent of opening roster).",
    )
    team_color = models.CharField(max_length=20, default="#e10600")
    points = models.DecimalField(
        max_digits=6,
        decimal_places=1,
        help_text="Official final season points (supports half-points).",
    )
    driver = models.ForeignKey(
        Driver,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="standings",
        help_text="Optional link to an opening-lineup Driver record (blank for mid-season entrants).",
    )
    team = models.ForeignKey(
        Team,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="driver_standings",
        help_text="Optional link to the corresponding Team record.",
    )
    source_url = models.URLField(max_length=500, blank=True)
    notes = models.CharField(
        max_length=255,
        blank=True,
        help_text="Optional historical note (e.g., mid-season seat change or not in opening roster).",
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["season", "position"]
        verbose_name = "Driver standing"
        verbose_name_plural = "Driver standings"
        constraints = [
            models.UniqueConstraint(
                fields=["season", "position"],
                name="uniq_driver_standing_season_pos",
            ),
            models.UniqueConstraint(
                fields=["season", "driver_name"],
                name="uniq_driver_standing_season_name",
            ),
        ]

    def __str__(self):
        return f"{self.season} P{self.position} — {self.driver_name} ({self.formatted_points} pts)"

    @property
    def formatted_points(self):
        return _format_standing_points(self.points)


class ConstructorStanding(models.Model):
    season = models.PositiveSmallIntegerField(default=2025, db_index=True)
    position = models.PositiveSmallIntegerField()
    team_name = models.CharField(
        max_length=120,
        help_text="Official constructor name listed in the final championship table.",
    )
    team_color = models.CharField(max_length=20, default="#e10600")
    points = models.DecimalField(
        max_digits=6,
        decimal_places=1,
        help_text="Official constructor points (stored directly; never summed from final driver rows).",
    )
    team = models.ForeignKey(
        Team,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="constructor_standings",
        help_text="Optional link to the corresponding Team record.",
    )
    source_url = models.URLField(max_length=500, blank=True)
    notes = models.CharField(max_length=255, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["season", "position"]
        verbose_name = "Constructor standing"
        verbose_name_plural = "Constructor standings"
        constraints = [
            models.UniqueConstraint(
                fields=["season", "position"],
                name="uniq_constructor_standing_season_pos",
            ),
            models.UniqueConstraint(
                fields=["season", "team_name"],
                name="uniq_constructor_standing_season_team",
            ),
        ]

    def __str__(self):
        return f"{self.season} P{self.position} — {self.team_name} ({self.formatted_points} pts)"

    @property
    def formatted_points(self):
        return _format_standing_points(self.points)


class Circuit(models.Model):
    slug = models.SlugField(max_length=100, unique=True)
    name = models.CharField(max_length=150, unique=True)
    country = models.CharField(max_length=100)
    city = models.CharField(max_length=120)
    country_code = models.CharField(
        max_length=10,
        help_text="Three-letter country code (e.g., AUS, GBR, ITA).",
    )
    length_km = models.DecimalField(
        max_digits=5,
        decimal_places=3,
        null=True,
        blank=True,
        help_text="Official circuit lap length in kilometres.",
    )
    corners = models.PositiveSmallIntegerField(null=True, blank=True)
    first_gp_year = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        help_text="First Formula 1 World Championship Grand Prix held at this venue.",
    )
    circuit_type = models.CharField(
        max_length=40,
        default="Permanent",
        help_text="Permanent, Street, or Temporary.",
    )
    history = models.TextField(blank=True)
    photo_path = models.CharField(
        max_length=500,
        blank=True,
        help_text="Optional local static path for an authorized circuit photograph.",
    )
    track_map_path = models.CharField(
        max_length=500,
        blank=True,
        help_text="Optional local static path for an authorized circuit layout map.",
    )
    source_url = models.URLField(max_length=500, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Circuit"
        verbose_name_plural = "Circuits"

    def __str__(self):
        return f"{self.name} ({self.country})"


class GrandPrix(models.Model):
    season = models.PositiveSmallIntegerField(default=2025, db_index=True)
    round_number = models.PositiveSmallIntegerField()
    name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=120)
    circuit = models.ForeignKey(
        Circuit,
        on_delete=models.PROTECT,
        related_name="grands_prix",
    )
    weekend_start = models.DateField(help_text="Scheduled opening track day.")
    weekend_end = models.DateField(help_text="Scheduled final race day.")
    race_date = models.DateField(help_text="Scheduled Grand Prix race date.")
    is_sprint = models.BooleanField(default=False)
    scheduled_laps = models.PositiveSmallIntegerField(null=True, blank=True)
    scheduled_distance_km = models.DecimalField(
        max_digits=6,
        decimal_places=3,
        null=True,
        blank=True,
        help_text="Scheduled Grand Prix race distance in kilometres.",
    )
    winning_constructor_name = models.CharField(
        max_length=120,
        blank=True,
        help_text="Actual winning constructor name for this Grand Prix.",
    )
    winning_team = models.ForeignKey(
        Team,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="grand_prix_wins",
    )
    race_notes = models.CharField(
        max_length=255,
        blank=True,
        help_text="Optional verified race note (e.g., post-race disqualification or maiden podium).",
    )
    source_url = models.URLField(max_length=500, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["season", "round_number"]
        verbose_name = "Grand Prix"
        verbose_name_plural = "Grands Prix"
        constraints = [
            models.UniqueConstraint(
                fields=["season", "round_number"],
                name="uniq_gp_season_round",
            ),
            models.UniqueConstraint(
                fields=["season", "slug"],
                name="uniq_gp_season_slug",
            ),
        ]

    def __str__(self):
        return f"{self.season} R{self.round_number:02d} — {self.name}"


class RaceResult(models.Model):
    grand_prix = models.ForeignKey(
        GrandPrix,
        on_delete=models.CASCADE,
        related_name="results",
    )
    position = models.PositiveSmallIntegerField()
    driver_name = models.CharField(max_length=120)
    team_name = models.CharField(
        max_length=120,
        help_text="Historical team affiliation at this Grand Prix (does not alter Driver.team).",
    )
    team_color = models.CharField(max_length=20, default="#e10600")
    driver = models.ForeignKey(
        Driver,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="race_results",
    )
    driver_standing = models.ForeignKey(
        DriverStanding,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="race_results",
    )
    team = models.ForeignKey(
        Team,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="race_results",
    )
    notes = models.CharField(max_length=255, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["grand_prix__season", "grand_prix__round_number", "position"]
        verbose_name = "Race result"
        verbose_name_plural = "Race results"
        constraints = [
            models.UniqueConstraint(
                fields=["grand_prix", "position"],
                name="uniq_race_result_gp_pos",
            ),
            models.UniqueConstraint(
                fields=["grand_prix", "driver_name"],
                name="uniq_race_result_gp_driver",
            ),
        ]

    def __str__(self):
        return f"{self.grand_prix} P{self.position} — {self.driver_name}"


