import os
import requests

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()

url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"

headers = {"Authorization": f"Bearer {API_KEY}"}
response = requests.get(url, headers=headers)

response.raise_for_status()
data = response.json()
countries = data["data"]["objects"]

""" for country in countries:
    print(type(country))
    print(country)
    break """


for country in countries[:10]:
    print(country['names']['common'])
    