# Week 10 — Final Project Part I

This is the mandatory core of the two-week final project: fetch from a public API, transform JSON into structured Python, and wrap it in a CLI. No new syntax — students integrate Weeks 6-9 skills into their own project. Delivered in two phases (core program, then CLI) plus planning (Phase 0).

## API Used
"https://restcountries.com" – Briefly explain what data you fetch from it (e.g., *OpenWeatherMap API for fetching current weather forecasts by city*).

## Installation & Setup

1. Navigate to the project directory:
   ```bash
   cd week-10/week-10-final-project
   ```

2. Install the required dependencies:
   ```bash
   # Replace with your actual install command, e.g.:
   npm install
   # OR
   pip install -r requirements.txt
   ```

3. *(Optional)* Set up your API key if required:
   ```bash
   # Example: Create a .env file and add API_KEY=your_key_here
   ```

## How to Run

Start the application using the following command:
```bash
# Replace with your actual run command, e.g.:
node index.js
# OR
python main.py
```

## CLI Interactions

Required CLI tool with argument-based behavior — accept input via input() prompts or argparse; implement at least one meaningful interaction (filter / lookup / compare); formatted output; unexpected input handled without crashing.

CLI arg parsing — argparse positional-vs-optional args and case-sensitive matching (.lower() both sides). Remind them input() is a valid, simpler choice; the filter/lookup/compare logic is identical either way.

CLI Tool

Accept at least one form of user input (via input() prompts or argparse arguments)
Implement at least one meaningful interaction: filter by a field, look up a specific record, or compare two results
Display results in a readable, formatted way
Handle unexpected input without crashing