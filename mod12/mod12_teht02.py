import urllib.request
import urllib.parse
import json

api_key = "gonna-put-my-api-here"

paikkakunta = input("Anna paikkakunta: ")

geo_url = (
    "https://api.openweathermap.org/geo/1.0/direct?"
    + urllib.parse.urlencode({
        "q": paikkakunta,
        "limit": 1,
        "appid": api_key
    })
)

with urllib.request.urlopen(geo_url) as vastaus:
    sijainnit = json.loads(vastaus.read())

if sijainnit:
    lat = sijainnit[0]["lat"]
    lon = sijainnit[0]["lon"]

    url = (
        "https://api.openweathermap.org/data/2.5/weather?"
        + urllib.parse.urlencode({
            "lat": lat,
            "lon": lon,
            "appid": api_key,
            "lang": "fi"
        })
    )

    with urllib.request.urlopen(url) as vastaus:
        tiedot = json.loads(vastaus.read())

    saatila = tiedot["weather"][0]["description"]
    lampotila = tiedot["main"]["temp"] - 273.15

    print("Saatila:", saatila)
    print(f"Lampotila: {lampotila:.1f} C")

else:
    print("Paikkakuntaa ei loytynyt.")