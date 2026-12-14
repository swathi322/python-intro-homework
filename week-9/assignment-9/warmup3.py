
import requests

#url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"
URL: str = "https://restcountries.com"
params = {"api_key": "your-key-here"}
# API key as a header
headers = {"Authorization": "Bearer your-key-here"}
#response = requests.get(url, params=params, headers=headers)


def main() -> None:
    #response = requests.get(URL, timeout=10)
    response = requests.get(URL, params=params, headers=headers,timeout=10)

    countries: list[dict] = response.json()["data"]["objects"]

    for country in countries[:10]:
        print(country["names"]["common"])

if __name__ == "__main__":
    main()
