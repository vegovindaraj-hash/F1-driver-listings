
import os
import django
import json
from urllib.request import urlopen

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE", "f1project.settings"
)

django.setup()

from drivers.models import Driver

drivers = [
    ("Lewis Hamilton", "Ferrari", 44, "British", "#E80020"),
    ("Charles Leclerc", "Ferrari", 16, "Monégasque", "#E80020"),

    ("Max Verstappen", "Red Bull Racing", 1, "Dutch", "#3671C6"),
    ("Liam Lawson", "Red Bull Racing", 30, "New Zealander", "#3671C6"),

    ("Lando Norris", "McLaren", 4, "British", "#FF8000"),
    ("Oscar Piastri", "McLaren", 81, "Australian", "#FF8000"),

    ("George Russell", "Mercedes", 63, "British", "#27F4D2"),
    ("Kimi Antonelli", "Mercedes", 12, "Italian", "#27F4D2"),

    ("Fernando Alonso", "Aston Martin", 14, "Spanish", "#229971"),
    ("Lance Stroll", "Aston Martin", 18, "Canadian", "#229971"),

    ("Pierre Gasly", "Alpine", 10, "French", "#0093CC"),
    ("Jack Doohan", "Alpine", 7, "Australian", "#0093CC"),

    ("Carlos Sainz", "Williams", 55, "Spanish", "#64C4FF"),
    ("Alexander Albon", "Williams", 23, "Thai", "#64C4FF"),

    ("Esteban Ocon", "Haas", 31, "French", "#B6BABD"),
    ("Oliver Bearman", "Haas", 87, "British", "#B6BABD"),

    ("Yuki Tsunoda", "Racing Bulls", 22, "Japanese", "#6692FF"),
    ("Isack Hadjar", "Racing Bulls", 6, "French", "#6692FF"),

    ("Nico Hulkenberg", "Kick Sauber", 27, "German", "#52E252"),
    ("Gabriel Bortoleto", "Kick Sauber", 5, "Brazilian", "#52E252"),
]

# Retrieve driver photographs from OpenF1

photos = {}

try:
    url = (
        "https://api.openf1.org/v1/drivers"
        "?session_key=latest&year=2025"
    )

    with urlopen(url, timeout=20) as response:
        data = json.load(response)

    for item in data:
        photos[item["driver_number"]] = item.get(
            "headshot_url"
        ) or ""

except Exception as error:
    print("Photographs could not be retrieved:", error)


# Save drivers to MySQL

for name, team, number, nationality, color in drivers:

    details = {
        "team": team,
        "number": number,
        "nationality": nationality,
        "team_color": color,
    }

    if photos.get(number):
        details["image"] = photos[number]

    driver, created = Driver.objects.update_or_create(
        name=name,
        defaults=details
    )

    if created:
        print(f"Added: {name}")
    else:
        print(f"Updated: {name}")

print("\nAll 20 driver records processed successfully!")
