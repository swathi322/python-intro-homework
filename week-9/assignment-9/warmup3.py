
import os
import requests

URL: str ="https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"
#URL: str = "https://restcountries.com"
api_key = os.environ.get("RESTCOUNTRIES_API_KEY")
# API key as a header
headers = {"Authorization": f"Bearer {api_key}"}
#response = requests.get(url, params=params, headers=headers)


def main() -> None:
    #response = requests.get(URL, timeout=10)
    response = requests.get(URL, headers=headers,timeout=10)

    countries: list[dict] = response.json()["data"]["objects"]  

    for country in countries[:10]:
        print(country["names"]["common"])

if __name__ == "__main__":
    main()
