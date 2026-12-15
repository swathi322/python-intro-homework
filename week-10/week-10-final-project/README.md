# Country Explorer

A lightweight Python command-line application that fetches global country data from an API and lets you interactively search and filter countries by name or region.

## Features

- **Paginated Data Fetching:** Automatically retrieves all country records in batches of 100 (`name.common`, `capital`, `region`, and `population`).
- **Search by Name:** Case-insensitive partial matching to quickly find countries and view their capital, region, and formatted population.
- **Filter by Region:** Case-insensitive exact region filtering (e.g., `Europe`, `Asia`, `Americas`, `Africa`, `Oceania`) with results sorted by population from largest to smallest.
- **Safe Data Parsing:** Gracefully handles missing or empty capital and region fields.

## Prerequisites

- **Python 3.6+**
- **`requests`** library
- A valid API key stored in the `RESTCOUNTRIES_API_KEY` environment variable

## Installation

1. **Clone or download the repository:**
   ```bash
   git clone <your-repository-url>
   cd <your-repository-directory>
   ```

2. **Install dependencies:**
   ```bash
   pip install requests
   ```

3. **Set your API key environment variable:**
   - **macOS / Linux:**
     ```bash
     export RESTCOUNTRIES_API_KEY="your_api_key_here"
     ```
   - **Windows (Command Prompt):**
     ```cmd
     set RESTCOUNTRIES_API_KEY=your_api_key_here
     ```
   - **Windows (PowerShell):**
     ```powershell
     $env:RESTCOUNTRIES_API_KEY="your_api_key_here"
     ```

## Usage

Run the application from your terminal:

```bash
python main.py
```

Once the country data loads, follow the interactive menu prompts:

```text
--- Country Explorer ---
1. Search by name
2. Filter by region
3. Quit
Choose an option (1-3):
```

### Example Output

```text
Choose an option (1-3): 1
Search: united
United States | Capital: Washington, D.C. | Region: Americas | Population: 329,484,123
United Kingdom | Capital: London | Region: Europe | Population: 67,215,293
```

## Error Handling

- **Network / HTTP Errors:** Exits cleanly with an error message if the API request fails or times out (10-second timeout).
- **Parsing Errors:** Exits cleanly if the JSON response structure does not match the expected schema (`data.objects` and `data.meta.more`).
