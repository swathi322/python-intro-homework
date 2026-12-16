import os
import requests
import sys
import matplotlib.pyplot as plt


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


def build_population_chart(countries):
    # Aggregate total population per region
    region_totals = {}
    for c in countries:
        region = c["region"]
        if region != "N/A":
            region_totals[region] = region_totals.get(region, 0) + c["population"]

    # Sort regions from highest to lowest population
    sorted_regions = sorted(region_totals.items(), key=lambda x: x[1], reverse=True)
    regions = [item[0] for item in sorted_regions]
    # Convert population to millions for cleaner axis labels
    populations_millions = [item[1] / 1_000_000 for item in sorted_regions]

    # Build the bar chart
    plt.figure(figsize=(10, 6))
    bars = plt.bar(regions, populations_millions, color="#2b7bba", edgecolor="black")

    # Add labels and title
    plt.title("Total Population by Region", fontsize=14, fontweight="bold")
    plt.xlabel("Region", fontsize=12)
    plt.ylabel("Population (in Millions)", fontsize=12)
    plt.xticks(rotation=30, ha="right")
    plt.grid(axis="y", linestyle="--", alpha=0.6)

    # Label the exact value above each bar
    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height,
            f"{height:,.1f}M",
            ha="center",
            va="bottom",
            fontsize=9
        )

    plt.tight_layout()

    # Save as PNG
    filename = "population_by_region.png"
    plt.savefig(filename, dpi=300)
    plt.close()
    print(f"Chart successfully saved as '{filename}'.")


def main():
    raw_countries = fetch_all_countries()
    countries = [parse_country_data(c) for c in raw_countries]

    while True:
        print("\n--- Country Explorer ---")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Save population chart (PNG)")
        print("4. Quit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            search_by_name(countries)
        elif choice == "2":
            filter_by_region(countries)
        elif choice == "3":
            build_population_chart(countries)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
