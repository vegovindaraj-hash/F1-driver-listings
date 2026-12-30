import os
import django
import json
from urllib.request import urlopen

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE", "f1project.settings"
)

django.setup()

from drivers.models import Driver

url = "https://api.openf1.org/v1/drivers?session_key=9839"

try:
    with urlopen(url, timeout=30) as response:
        data = json.load(response)

    for item in data:
        number = item["driver_number"]
        photo = item.get("headshot_url")

        if photo:
            photo = photo.replace("1col", "4col")
            updated = Driver.objects.filter(
                number=number
            ).update(image=photo)

            if updated:
                print("Photo updated:", item["full_name"])

except Exception as error:
    print("Error:", error)

print("Photo update finished.")