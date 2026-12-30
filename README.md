# PATH Ridership Analytics

An end-to-end transportation analytics project examining historical ridership patterns across the PATH rail network using Python, pandas and MySQL.
<br>

## Findings

- PATH recorded approximately 61.3 million rides in 2026, accounting for 80.91% of its 2019 levels. This number is approximately 14.47 million below the 2019 riderships.

- About half (50.46%) of the remaining ridership gap is concentrated at just three of the 13 stations — Newark (18.63%), 33rd Street(18.14%) and WTC (13.69%).

- Weekend ridership exceeded pre-pandemic levels by 17.55%, while weekday ridership remained 24.03% below 2019 levels.

- The widest gap between weekend and weekday recovery rates since 2019 was seen in 2026 with 41.58 %.

- No station has fully recovered from the pandemic with Journal Square coming close at 99.86% recovery. Newark contributed the most to the overall ridership shortfall with 65.52% recovery rate. 

- Despite ranking fourth in recovery rate, WTC still had the third most share in overall ridership shortfall.

- Year-over-year ridership declined for three consecutive years fron 2023 to 2025 despite 2022 having the strongest recovery growth.

*All comparisons cover January through November of each year
to ensure consistent reporting periods.*
<br>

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
│   └── analysis/  
│       ├── yoy_recovery.sql
|       ├── station_level_gaps.sql
|       ├── days_recovery.sql
|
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
<br><br>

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

[Check out the processed datasets](data/processed)
<br>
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
    stations ||--o{ ridership : "records"
    calendar ||--o{ ridership : "covers"

    stations {
        INT station_id PK
        VARCHAR station UK
        CHAR state
    }

    calendar {
        DATE report_month PK
        TINYINT weekdays
        TINYINT saturdays
        TINYINT sundays
        TINYINT holidays
    }

    ridership {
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
Note: Station informations were removed from ridership dataframe after merging their IDs with the retreived column from the 'stations' table


## Analysis
The 2019 pre-pandemic ridership data has been used as a baseline to uncover changes in PATH ridership throughout this project. [View SQL Analysis](sql/analysis)

## Further plans

- GitHub Actions to automate data extraction, validation, and processing as new monthly ridership reports become available.
- Charts to visualize annual ridership recovery, weekday and weekend recovery gaps, and station-level trends.
- Automate chart generation and README updates to reflect the latest ridership data (Power BI).

## References

The [Hudson County Complete Streets PATH project](https://github.com/hudcostreets/path) served as an initial reference for exploring publicly available PATH ridership data.


This is an independent analytical project and is not affiliated with or endorsed by PANYNJ.





