# Stock Data Extraction

Lightweight command-line tool to fetch the latest stock prices from the London Stock Exchange (LSE) for a list of instrument codes supplied in a CSV file, and to write the results to a CSV.

If you want to check how the program was created step by step, check:
https://github.com/ElizaZapalska/stock_data_extraction

## Key points
- Queries LSE data for each instrument code and returns the most recent timestamp and price.
- Designed for simple automation and integration in scripts or pipelines.
- Errors (network, parsing, missing fields) are surfaced as exceptions for callers to handle.

## Requirements
- Python 3.8+
- requests (used for HTTP calls)
- pytest (for running tests)

Install dependencies (if a requirements file exists):
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## CSV format
- Input CSV: a list of instruments to query. At minimum include:
  - `company name`, `stock code`
- Output CSV produced by the tool includes:
  - `company name`, `stock code`, `timestamp`, `value`

## Usage
Run the tool with an input CSV and an output path:
```bash
python3 __main__.py --csv_input=resources/LondonStockExchangeInput.csv --csv_output=output.csv
```

Example expected output row:
```
Acme Corp,ACME,2025-11-10T00:00:00Z,123.45
```

## Testing
Run the test suite with:
```bash
python3 -m pytest .
```

## Notes
- The project was scaffolded with assistance from code-generation tools and reviewed by the author.
- Network calls to the LSE API may fail or change over time; handle errors accordingly in production use.
```// filepath: /home/eliza/Documents/repos/NAUKA/PythonProject1/README.md
# Stock Data Extraction

Lightweight command-line tool to fetch the latest stock prices from the London Stock Exchange (LSE) for a list of instrument codes supplied in a CSV file, and to write the results to a CSV.

## Key points
- Queries LSE data for each instrument code and returns the most recent timestamp and price.
- Designed for simple automation and integration in scripts or pipelines.
- Errors (network, parsing, missing fields) are surfaced as exceptions for callers to handle.

## Requirements
- Python 3.8+
- requests (used for HTTP calls)
- pytest (for running tests)

Install dependencies (if a requirements file exists):
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## CSV format
- Input CSV: a list of instruments to query. At minimum include:
  - `company name`, `stock code`
- Output CSV produced by the tool includes:
  - `company name`, `stock code`, `timestamp`, `value`

## Usage
Run the tool with an input CSV and an output path:
```bash
python3 __main__.py --csv_input=resources/LondonStockExchangeInput.csv --csv_output=output.csv
```

Example expected output row:
```
Acme Corp,ACME,2025-11-10T00:00:00Z,123.45
```

## Testing
Run the test suite with:
```bash
python3 -m pytest .
```

## Notes
- The project documentation was auto-generated with VSCode Copilot assistance tools and reviewed by the author.