from django.urls import path
from . import views

urlpatterns = [
    path("", views.user_login, name="login"),
    path("register/", views.register, name="register"),
    path("home/", views.home, name="home"),
    path("drivers/<int:driver_id>/", views.driver_detail, name="driver_detail"),
    path("teams/", views.teams_list, name="teams"),
    path("teams/<slug:team_slug>/", views.team_detail, name="team_detail"),
    path("standings/", views.standings, name="standings"),
    path("calendar/", views.calendar_list, name="calendar"),
    path("circuits/<slug:circuit_slug>/", views.circuit_detail, name="circuit_detail"),
    path("logout/", views.user_logout, name="logout"),
]