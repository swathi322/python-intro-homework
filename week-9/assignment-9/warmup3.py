
import requests

#url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"
URL: str = "https://restcountries.com"

def main() -> None:
    response = requests.get(URL, timeout=10)
    response.raise_for_status()

    countries: list[dict] = response.json()["data"]["objects"]

    for country in countries[:10]:
        print(country["names"]["common"])

if __name__ == "__main__":
    main()
