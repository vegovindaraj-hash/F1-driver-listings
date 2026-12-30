"""Approved Wikimedia Commons 2025 Austrian Grand Prix racing car photo specs.

All 10 candidate photographs were captured by Lukas Raich on 27 June 2025 at
the Austrian Grand Prix (Red Bull Ring) and published under CC BY-SA 4.0.

Important: These are Austrian Grand Prix (27 June 2025) photographs — never
label them as Australian Grand Prix imagery.
"""

COMMONS_API_URL = "https://commons.wikimedia.org/w/api.php"
COMMONS_FILE_BASE = "https://commons.wikimedia.org/wiki/File:"
EXPECTED_PHOTOGRAPHER = "Lukas Raich"
EXPECTED_LICENSE = "CC BY-SA 4.0"
EXPECTED_LICENSE_URL = "https://creativecommons.org/licenses/by-sa/4.0/"
PHOTO_EVENT_LABEL = "Austrian Grand Prix, 27 June 2025"
MIN_WIDTH = 1920
MIN_HEIGHT = 1080

TEAM_PHOTO_SPECS = [
    {
        "slug": "ferrari",
        "team_name": "Ferrari",
        "chassis": "SF-25",
        "driver_subject": "Lewis Hamilton (#44)",
        "commons_file": "FIA F1 Austria 2025 Nr. 44 Hamilton.jpg",
        "output_stem": "ferrari-sf-25-austria-2025",
    },
    {
        "slug": "mclaren",
        "team_name": "McLaren",
        "chassis": "MCL39",
        "driver_subject": "Lando Norris (#4)",
        "commons_file": "FIA F1 Austria 2025 Nr. 4 Norris.jpg",
        "output_stem": "mclaren-mcl39-austria-2025",
    },
    {
        "slug": "red-bull-racing",
        "team_name": "Red Bull Racing",
        "chassis": "RB21",
        "driver_subject": "Max Verstappen (#1)",
        "commons_file": "FIA F1 Austria 2025 Nr. 1 Verstappen.jpg",
        "output_stem": "red-bull-racing-rb21-austria-2025",
    },
    {
        "slug": "mercedes",
        "team_name": "Mercedes",
        "chassis": "W16",
        "driver_subject": "George Russell (#63)",
        "commons_file": "FIA F1 Austria 2025 Nr. 63 Russell.jpg",
        "output_stem": "mercedes-w16-austria-2025",
    },
    {
        "slug": "aston-martin",
        "team_name": "Aston Martin",
        "chassis": "AMR25",
        "driver_subject": "Fernando Alonso (#14)",
        "commons_file": "FIA F1 Austria 2025 Nr. 14 Alonso.jpg",
        "output_stem": "aston-martin-amr25-austria-2025",
    },
    {
        "slug": "alpine",
        "team_name": "Alpine",
        "chassis": "A525",
        "driver_subject": "Pierre Gasly (#10)",
        "commons_file": "FIA F1 Austria 2025 Nr. 10 Gasly.jpg",
        "output_stem": "alpine-a525-austria-2025",
    },
    {
        "slug": "williams",
        "team_name": "Williams",
        "chassis": "FW47",
        "driver_subject": "Carlos Sainz (#55)",
        "commons_file": "FIA F1 Austria 2025 Nr. 55 Sainz.jpg",
        "output_stem": "williams-fw47-austria-2025",
    },
    {
        "slug": "haas",
        "team_name": "Haas",
        "chassis": "VF-25",
        "driver_subject": "Esteban Ocon (#31)",
        "commons_file": "FIA F1 Austria 2025 Nr. 31 Ocon.jpg",
        "output_stem": "haas-vf-25-austria-2025",
    },
    {
        "slug": "racing-bulls",
        "team_name": "Racing Bulls",
        "chassis": "VCARB 02",
        "driver_subject": "Isack Hadjar (#6)",
        "commons_file": "FIA F1 Austria 2025 Nr. 6 Hadjar.jpg",
        "output_stem": "racing-bulls-vcarb-02-austria-2025",
    },
    {
        "slug": "kick-sauber",
        "team_name": "Kick Sauber",
        "chassis": "C45",
        "driver_subject": "Nico Hülkenberg (#27)",
        "commons_file": "FIA F1 Austria 2025 Nr. 27 Hülkenberg.jpg",
        "output_stem": "kick-sauber-c45-austria-2025",
    },
]
