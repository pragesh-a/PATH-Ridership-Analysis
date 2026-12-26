from extraction import extract_year
from validation_check import (validate_ridership, validate_calendar, validate_station,validate_raw_averages,validate_ytd_records)

def main():
    loc='/Users/pragesh/Documents/PATH_ANALYSIS/data/2019-PATH-Monthly-Ridership-Report.pdf'
    ridership_df, calendar_df, station_df, expected_months, ytd_df = extract_year(loc)
    validate_ridership(ridership_df)
    validate_calendar(calendar_df,expected_months)
    validate_station(ridership_df,station_df)
    validate_raw_averages(ridership_df,calendar_df)
    validate_ytd_records(ridership_df,ytd_df)
    print('Everything works!')
    
if __name__=='__main__':
    main()
