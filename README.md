# PATH Ridership Analytics

An end-to-end transportation analytics project examining historical ridership patterns across the Port Authority Trans-Hudson (PATH) rail network using Python, pandas and MySQL.

The primary objective is to understand how passenger demand has evolved since 2019, particularly across stations, weekdays, weekends and holidays.


## Research Questions

The analytical phase will investigate the following questions:

1. How has PATH ridership recovered relative to pre-pandemic levels?
2. Which stations are leading or lagging in ridership recovery?
3. Has weekend ridership recovered faster than weekday ridership?
4. Which stations contribute most to systemwide ridership growth?
5. How does calendar normalization affect the interpretation of monthly ridership changes?


## Dataset

| Attribute | Description |
|---|---|
| Source | Port Authority of New York and New Jersey (PANYNJ) |
| Reporting period | January 2019 – November 2026 |
| Annual reports | 8 |
| Reporting months | 95 |
| Stations | 13 |
| Station-month records | 1,235 |
| Geographic coverage | New York and New Jersey |

[Official PATH Ridership Reports](https://www.panynj.gov/path/en/about/stats.html)


## Project Structure

```text
PATH_ANALYSIS/
│
├── data/
│   ├── raw/
│   │   └── *.pdf
│   └── processed/
│       ├── ridership.csv
│       ├── calendar.csv
│       └── stations.csv
│
├── src/
│   ├── main.py
│   ├── extraction.py
│   ├── validation_check.py
│   └── database.py
│
├── .env
├── .gitignore
└── README.md
```


## Report Pipeline

```mermaid
flowchart LR
    A["PANYNJ Reports<br/>2019–2026<(Raw PDFs)>"] --> B["Data Extraction & Cleaning<br/>(Three dataframes)"]
    B --> C["Data Validation"]
    C --> D["Historical Data Consolidation]
    D --> |Export| E["Processed CSVs"]
    D --> |SQLAlchemy| F[("MySQL Database")]
    G["Relational Schema Design"] --> F
    F --> H["SQL Analysis"]
```


## Data Validation

Automated validation checks are performed before annual datasets are consolidated.

| Validation | Description |
|---|---|
| Completeness | Detects missing values and unexpected reporting month counts |
| Uniqueness | Identifies duplicate station-month combinations |
| Station coverage | Checks for 13 unique stations per reporting month |
| Numerical validity | Detects negative ridership values |
| Referential integrity | Checks station membership and state consistency |
| Calendar consistency | Verifies day-type counts against actual calendar days |
| Monthly reconciliation | Compares monthly ridership against cumulative day-type totals |
| Average reconciliation | Recalculates published averages with rounding tolerance |
| Zero-denominator handling | Validates records where a day type has zero occurrences |
| YTD reconciliation | Compares cumulative monthly ridership against published year-to-date totals |


## Data Structure

The extraction pipeline produces three validated and structured datasets.

### Ridership

Granularity is one record per station per reporting month.

Contains monthly ridership totals, average daily ridership, and total and average ridership across weekdays, Saturdays, Sundays and holidays.

### Calendar

Granularity is one record per reporting month.

Contains the number of weekdays, Saturdays, Sundays and holidays within each reporting period.

### Stations

Granularity is one record per unique station.

Contains standardized station names and their corresponding states.


## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Pipeline development and automation |
| pdfplumber | PDF data extraction |
| pandas | Data transformation, consolidation and validation |
| pathlib | Dynamic file discovery and path management |
| MySQL | Relational data storage and SQL analysis |
| SQLAlchemy | Python-to-MySQL integration |


## Data Source

The datasets were extracted, cleaned, standardized, and validated from publicly available PATH Monthly Ridership Reports published by the Port Authority of New York and New Jersey (PANYNJ).

Source: https://www.panynj.gov/path/en/about/stats.html

The [Hudson County Complete Streets PATH project](https://github.com/hudcostreets/path) served as an initial reference for exploring publicly available PATH ridership data.


This is an independent analytical project and is not affiliated with or endorsed by PANYNJ.





