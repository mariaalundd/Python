import urllib.request
import json

url = "https://api.chucknorris.io/jokes/random"

vastaus = urllib.request.urlopen(url)
tiedot = json.loads(vastaus.read())

print(tiedot["value"])