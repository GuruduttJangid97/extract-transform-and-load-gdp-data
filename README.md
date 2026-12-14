# Extract, Transform, and Load GDP Data

This project extracts nominal GDP data for countries from an archived Wikipedia page, transforms the values into billions of US dollars, and loads the result into both a CSV file and a SQLite database.

## Data Flow

1. **Extract:** Downloads the archived Wikipedia page and reads the country and GDP table.
2. **Transform:** Removes thousands separators from the nominal GDP values and converts USD millions to USD billions, rounded to two decimal places.
3. **Load:** Saves the transformed data to `csv_path` and to the `Countries_by_GDP` table in `World_Economies.db`.
4. **Validate:** Runs a query for countries with GDP greater than or equal to USD 100 billion and prints the results.

Each run appends timestamped progress messages to `etl_project_log.txt`.

## Project Files

| File | Description |
| --- | --- |
| `etl_project_gdp.py` | ETL script |
| `csv_path` | CSV output containing the transformed country GDP data |
| `World_Economies.db` | SQLite database output |
| `etl_project_log.txt` | Timestamped ETL progress log |

## Requirements

- Python 3
- `beautifulsoup4`
- `requests`
- `pandas`
- `numpy`

Install the Python dependencies:

```bash
pip install beautifulsoup4 requests pandas numpy
```

An internet connection is required to retrieve the archived source page.

## Usage

Run the ETL process from the project directory:

```bash
python etl_project_gdp.py
```

The script:

- Replaces the `Countries_by_GDP` table in `World_Economies.db` with fresh data.
- Writes the transformed data to `csv_path`.
- Prints countries whose GDP is at least USD 100 billion.
- Appends progress entries to `etl_project_log.txt`.

## Output Schema

The `Countries_by_GDP` SQLite table and CSV output use these columns:

| Column | Type | Description |
| --- | --- | --- |
| `Country` | TEXT | Country name |
| `GDP_USD_billions` | REAL | Nominal GDP in billions of US dollars |

Example database query:

```sql
SELECT Country, GDP_USD_billions
FROM Countries_by_GDP
WHERE GDP_USD_billions >= 100
ORDER BY GDP_USD_billions DESC;
```

## Data Source

The script reads an archived snapshot of the Wikipedia page [List of countries by GDP (nominal)](https://web.archive.org/web/20230902185326/https://en.wikipedia.org/wiki/List_of_countries_by_GDP_%28nominal%29).
