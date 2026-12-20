from extraction import extract_year
from validation_check import (validate_ridership, validate_calendar, validate_station)

def main():
    loc='/Users/pragesh/Documents/PATH_ANALYSIS/data/2026-PATH-Monthly-Ridership-Report.pdf'
    ridership_df,calendar_df,station_df=extract_year(loc)
    validate_ridership(ridership_df)
    validate_calendar(calendar_df)
    validate_station(station_df)

if __name__=='__main__':
    main()
