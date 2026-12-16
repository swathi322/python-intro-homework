# Country Explorer

A Python command-line application that fetches global country data from the REST Countries API, allowing users to search by country name, filter by region, and generate a regional population bar chart saved as a PNG.

## Features

* **Paginated API Fetching:** Retrieves country data (`name.common`, `capital`, `region`, `population`) using bearer token authentication and automatic offset pagination.
* **Search by Name:** Case-insensitive partial matching to find specific countries and view their capital, region, and formatted population.
* **Filter by Region:** Lists all countries within a given region, sorted from largest to smallest population.
* **Data Visualization:** Aggregates total population by region and exports a labeled, high-resolution bar chart (`population_by_region.png`) using `matplotlib`.

## Prerequisites

* Python 3.7 or higher
* A valid API key for the REST Countries endpoint

## Installation

1. **Clone or download** this repository to your local machine.
2. **Install the required dependencies:**
   ```bash
   pip install requests matplotlib
   ```

## Configuration

Set your API key as an environment variable before running the script:

* **macOS / Linux:**
  ```bash
  export RESTCOUNTRIES_API_KEY="your_api_key_here"
  ```

* **Windows (Command Prompt):**
  ```cmd
  set RESTCOUNTRIES_API_KEY="your_api_key_here"
  ```

* **Windows (PowerShell):**
  ```powershell
  $env:RESTCOUNTRIES_API_KEY="your_api_key_here"
  ```

## Usage

Run the application from your terminal:

```bash
python main.py
```

Follow the interactive menu prompts:

```text
--- Country Explorer ---
1. Search by name
2. Filter by region
3. Save population chart (PNG)
4. Quit
Choose an option (1-4):
```

### Example Outputs

* **Option 1 (Search):** Enter `united` to view matching countries like *United States*, *United Kingdom*, etc.
* **Option 2 (Filter):** Enter `europe` to list European countries ordered by population.
* **Option 3 (Chart):** Generates `population_by_region.png` in the project directory displaying total population (in millions) across each region.

## Visualization

Selecting **Option 3** generates `population_by_region.png`.

* **What the Chart Shows:** The chart displays the aggregated total human population (measured in millions) across each major geographic region returned by the REST Countries API (Asia, Africa, Americas, Europe, Oceania, and Antarctic), sorted from highest to lowest.
* **Main Takeaway:** Global population is heavily concentrated in Asia—which accounts for well over half of the world's total population—followed by Africa, while regions like Oceania and the Antarctic represent a very small fraction of the global total.
* **Why This Chart Type Was Chosen:** A vertical bar chart is ideal for comparing discrete categorical totals side by side. Sorting the bars in descending order and adding direct value labels above each bar makes it immediately clear how each region ranks and highlights the dramatic scale differences between them—details that are harder to compare accurately in a pie chart or unaggregated country list.

## Project Structure

```text
├── main.py                     # Main application logic, API client, and chart generator
├── population_by_region.png    # Generated output chart (created after running Option 3)
└── README.md                   # Project documentation
```
## video demo link
project description, API used, how to run, CLI interactions, extension track, written explanation, and video demo link — all seven are required
https://youtu.be/Yp5EiUROBow?is=fuNoi9nYqLNkgH36