# PATH Ridership Analytics

An end-to-end transportation analytics project examining historical ridership patterns across the PATH rail network using Python, pandas and MySQL.


## Findings

The analytical phase will investigate the following questions:

1. How has PATH ridership recovered relative to pre-pandemic levels?
2. Which stations are leading or lagging in ridership recovery?
3. Has weekend ridership recovered faster than weekday ridership?
4. Which stations contribute most to systemwide ridership growth?
5. How does calendar normalization affect the interpretation of monthly ridership changes?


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
├── sql/
│   ├── schema.sql
│   └── analysis.sql (planned)
│
├── .env (local)                     
├── .gitignore
├── requirements.txt
└── README.md
```


## Pipeline

```mermaid
flowchart LR
    A["PANYNJ Reports (2019–2026) Raw PDFs"] --> B["Data Extraction & Cleaning"]
    B -->|DataFrames| C["Data Validation"]
    C --> D["Historical Records Consolidation"]
    D -->|Export| E["Processed CSVs"]
    D -->|SQLAlchemy| F[("MySQL Database")]
    G["Relational Schema Design"] --> F
    G --> C
    F --> H["SQL Analysis"]
```

## Dataset

| Attribute | Description |
|---|---|
| Source | Port Authority of New York and New Jersey (PANYNJ) |
| Reporting period | January 2019 – November 2026 |
| Annual reports | 8 |
| Reporting months | 95 |
| Stations | 13 |
| Station-month records | 1,235 |

[Official PATH Ridership Reports](https://www.panynj.gov/path/en/about/stats.html)


## Data Structure

The extraction pipeline produces three validated and structured datasets.

### Ridership

&emsp; Granularity: One record per station per reporting month.

&emsp; Contains monthly ridership totals, average daily ridership, and total and average ridership across weekdays, Saturdays, Sundays, and holidays.

### Calendar

&emsp; Granularity: One record per reporting month.

&emsp; Contains the number of weekdays, Saturdays, Sundays, and holidays within each reporting period.

### Stations

&emsp; Granularity: One record per unique station.

&emsp; Contains standardized station names and their corresponding states.

## Data Validation

Each annual report undergoes a series of automated validation checks before historical consolidation. These checks ensure structural consistency, referential integrity, and numerical accuracy across extracted datasets. Any failed validation raises an exception and halts the pipeline to prevent invalid records from entering the database.

```mermaid
flowchart TD
    A["Extracted DataFrames"] --> B["Structure Validation"]
    A --> C["Data Integrity"]
    A --> D["Calendar Validation"]

    B --> E["Cross-Table Validation"]
    C --> E
    D --> E

    E --> F["Arithmetic & YTD Reconciliation"]
    F --> G{"All Checks Passed?"}

    G -->|Yes| H["Historical Consolidation"]
    G -->|No| I["Raise Error"]
```

## Schema Design
```mermaid
erDiagram
    STATIONS ||--o{ RIDERSHIP : "records"
    CALENDAR ||--o{ RIDERSHIP : "covers"

    STATIONS {
        INT station_id PK
        VARCHAR station UK
        CHAR state
    }

    CALENDAR {
        DATE report_month PK
        TINYINT weekdays
        TINYINT saturdays
        TINYINT sundays
        TINYINT holidays
    }

    RIDERSHIP {
        DATE report_month PK, FK
        INT station_id PK, FK
        INT monthly_total
        INT avg_weekday
        INT avg_sat
        INT avg_sun
        INT avg_holiday
        INT avg_daily
        INT total_weekday
        INT total_sat
        INT total_sun
        INT total_holiday
    }
```


## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Pipeline development and automation |
| pdfplumber | PDF data extraction |
| pandas | Data transformation, consolidation and validation |
| pathlib | Dynamic file discovery and path management |
| MySQL | Relational data storage and SQL analysis |
| SQLAlchemy | Python-to-MySQL integration |

## References

The [Hudson County Complete Streets PATH project](https://github.com/hudcostreets/path) served as an initial reference for exploring publicly available PATH ridership data.


This is an independent analytical project and is not affiliated with or endorsed by PANYNJ.





