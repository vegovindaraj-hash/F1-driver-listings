from django.contrib import admin
from .models import Circuit, ConstructorStanding, Driver, DriverProfile, DriverStanding, GrandPrix, RaceResult, Team


class DriverProfileInline(admin.StackedInline):
    model = DriverProfile
    can_delete = False
    extra = 0
    readonly_fields = ("updated_at",)


@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ("name", "team", "number", "nationality")
    search_fields = ("name", "team")
    list_filter = ("team",)
    inlines = (DriverProfileInline,)


@admin.register(DriverProfile)
class DriverProfileAdmin(admin.ModelAdmin):
    list_display = (
        "driver",
        "f1_debut_year",
        "world_championships",
        "gp_entries",
        "race_victories",
        "podium_finishes",
        "pole_positions",
        "career_points",
        "stats_as_of",
    )
    search_fields = ("driver__name", "driver__team", "birthplace", "first_f1_team")
    list_filter = ("stats_as_of", "f1_debut_year")
    readonly_fields = ("updated_at",)


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "slug",
        "chassis",
        "power_unit",
        "team_principal",
        "country",
        "constructor_championships",
        "stats_as_of",
    )
    search_fields = ("name", "full_name", "chassis", "power_unit", "team_principal", "headquarters")
    list_filter = ("power_unit", "country", "stats_as_of")
    prepopulated_fields = {"slug": ("name",)}
    readonly_fields = ("updated_at",)


@admin.register(DriverStanding)
class DriverStandingAdmin(admin.ModelAdmin):
    list_display = ("season", "position", "driver_name", "nationality_code", "team_name", "points", "driver", "team")
    list_filter = ("season", "team_name")
    search_fields = ("driver_name", "team_name", "nationality_code")
    readonly_fields = ("updated_at",)


@admin.register(ConstructorStanding)
class ConstructorStandingAdmin(admin.ModelAdmin):
    list_display = ("season", "position", "team_name", "points", "team")
    list_filter = ("season",)
    search_fields = ("team_name",)
    readonly_fields = ("updated_at",)


class RaceResultInline(admin.TabularInline):
    model = RaceResult
    extra = 0
    readonly_fields = ("updated_at",)


@admin.register(Circuit)
class CircuitAdmin(admin.ModelAdmin):
    list_display = ("name", "country", "city", "circuit_type", "length_km", "corners", "first_gp_year")
    list_filter = ("circuit_type", "country")
    search_fields = ("name", "country", "city")
    prepopulated_fields = {"slug": ("name",)}
    readonly_fields = ("updated_at",)


@admin.register(GrandPrix)
class GrandPrixAdmin(admin.ModelAdmin):
    list_display = ("season", "round_number", "name", "circuit", "race_date", "is_sprint", "winning_constructor_name")
    list_filter = ("season", "is_sprint", "circuit__country")
    search_fields = ("name", "circuit__name", "circuit__country", "winning_constructor_name")
    readonly_fields = ("updated_at",)
    inlines = (RaceResultInline,)


@admin.register(RaceResult)
class RaceResultAdmin(admin.ModelAdmin):
    list_display = ("grand_prix", "position", "driver_name", "team_name", "driver", "team")
    list_filter = ("grand_prix__season", "position", "team_name")
    search_fields = ("driver_name", "team_name", "grand_prix__name")
    readonly_fields = ("updated_at",)
