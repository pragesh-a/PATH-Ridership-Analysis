from extraction import extract_year
from validation_check import (validate_ridership, validate_calendar, validate_station,validate_raw_averages,validate_ytd_records)
from pathlib import Path
import pandas as pd

def main():
    all_ridership_records=[]
    final_calendar=[]
    
    print("The following source reports were used to extract, clean, and validate the PATH ridership data:\n")
    
    path=Path('data/raw')
    for loc in sorted(path.glob('*.pdf')):
        print(loc.name)
        
        ridership_df, calendar_df, station_df, expected_months, ytd_df = extract_year(loc)
        validate_ridership(ridership_df)
        validate_calendar(calendar_df,expected_months)
        validate_station(ridership_df,station_df)
        validate_raw_averages(ridership_df,calendar_df)
        validate_ytd_records(ridership_df,ytd_df)
        all_ridership_records.append(ridership_df)
        final_calendar.append(calendar_df)
        
    master_ridership=pd.concat(all_ridership_records, ignore_index=True)
    master_calendar=pd.concat(final_calendar,ignore_index=True)
    master_stations=station_df
    
    validate_station(master_ridership,master_stations)
    print('\n')
    print(master_ridership)
    print(master_calendar)
    print(master_stations)
    
if __name__=='__main__':
    main()
