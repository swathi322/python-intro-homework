import os
import requests
import sys

def fetch_all_countries():
    base_url = "https://restcountries.com"
    all_countries = []
    offset = 0
    more = True

    while more:
        params = {
            "response_fields": "name.common,capital,region,population",
            "limit": 100,
            "offset": offset
        }
        api_key = os.environ.get("RESTCOUNTRIES_API_KEY")
        headers = {"Authorization": f"Bearer {api_key}"}
        try:
            response = requests.get(base_url, params=params, headers=headers, timeout=10)
            response.raise_for_status()
            data = response.json()

            # Add this page's objects to all_countries
            all_countries.extend(data["data"]["objects"])

            # Check if there are more pages and update offset
            more = data["data"]["meta"]["more"]
            offset += 100

        except requests.exceptions.RequestException as e:
            print(f"Error fetching data from the API: {e}")
            sys.exit(1)
        except (KeyError, ValueError) as e:
            print(f"Error parsing API response: {e}")
            sys.exit(1)

    return all_countries


def parse_country_data(raw_country):
    # Extract common name safely
    name_data = raw_country.get("name", {})
    name = name_data.get("common", "Unknown") if isinstance(name_data, dict) else str(name_data)

    # Extract capital safely (handles missing or empty lists)
    capitals = raw_country.get("capital")
    if isinstance(capitals, list) and len(capitals) > 0:
        capital = capitals[0]
    elif isinstance(capitals, str) and capitals:
        capital = capitals
    else:
        capital = "N/A"

    region = raw_country.get("region") or "N/A"
    population = raw_country.get("population", 0)

    return {
        "name": name,
        "capital": capital,
        "region": region,
        "population": population
    }


def search_by_name(countries):
    search_term = input("Search: ").strip().lower()
    matches = [c for c in countries if search_term in c["name"].lower()]

    if not matches:
        print("No countries found matching that name.")
        return

    for c in matches:
        print(f"{c['name']} | Capital: {c['capital']} | Region: {c['region']} | Population: {c['population']:,}")


def filter_by_region(countries):
    region_query = input("Region: ").strip().lower()
    matches = [c for c in countries if c["region"].lower() == region_query]

    if not matches:
        print("No countries found in that region.")
        return

    # Sort by population (largest first)
    matches.sort(key=lambda c: c["population"], reverse=True)

    for c in matches:
        print(f"{c['name']} | Capital: {c['capital']} | Region: {c['region']} | Population: {c['population']:,}")


def main():
    raw_countries = fetch_all_countries()
    countries = [parse_country_data(c) for c in raw_countries]

    while True:
        print("\n--- Country Explorer ---")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Quit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            search_by_name(countries)
        elif choice == "2":
            filter_by_region(countries)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
