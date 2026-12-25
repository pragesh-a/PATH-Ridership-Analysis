def validate_ridership(ridership_df,expected_months):
    # if ridership_df.shape[0]!= 143 and ridership_df.shape[1]!=13:   # validating overall shape is not good idea 
    #     raise ValueError('Invalid data lengths')                      due to the unconfirmed inclusion of all reporting months plus no harcoding row numbers
    
    # checking missing values
    missing = ridership_df.isna().sum().sum()
    if missing>0:
        raise ValueError(f'{missing} missing values found')
    
    # checking duplicate values
    duplicates=ridership_df.duplicated(subset=['Stations','report_month']).sum()
    if duplicates>0:
        raise ValueError(f'{duplicates} duplicate records found')
    
    # checking no. of unique stations per month
    for month, others in ridership_df.groupby('report_month'):
        # if len(others['Stations'])!=13: this checks total station records within that reporting method
        # a better approach is to look for unique stations (below)
        count=others['Stations'].nunique()
        if count !=13:
            raise ValueError(f'{month} has {count} unique stations')
    
    # checking missing months  
    if expected_months!=ridership_df['report_month'].nunique():
        raise ValueError("Number of months in raw pdf do not match with extracted month")
     
    # checking negative values
    negatives=(ridership_df.select_dtypes(include='number')<0).sum().sum()   
    if negatives!=0:
        raise ValueError(f'{negatives} negative values detected')
    
    # checking if values match (by comparing extracted data with calculation)
    calculated_monthly_total=ridership_df['Total_Weekday']+ridership_df['Total_Sat']+ridership_df['Total_Sun']+ridership_df['Total_Holiday']
    if (ridership_df['Monthly Total']!=calculated_monthly_total).any():
        raise ValueError('Monthly totals do not match with individual days total')
    
    
def validate_calendar(calendar_df):
    total_days=calendar_df['Weekdays']+calendar_df['Saturdays']+calendar_df['Sundays']+calendar_df['Holidays']
    expected_days=calendar_df['report_month'].dt.days_in_month
    if (total_days!=expected_days).any():
        raise ValueError('Days in a month do not match')
        
    
def validate_station(ridership_df,station_df):
    duplicate_stations=station_df.duplicated(subset='station').sum()
    if duplicate_stations!=0:
        raise ValueError(f'{duplicate_stations} duplicate stations record found in stations table.') 
    
    if station_df[['station','state']].isna().any().any():
        raise ValueError('Missing data found in station table.')
    
    merged=ridership_df.merge(station_df,how='left',left_on='Stations',right_on='station',validate='many_to_one')
    check=merged['station'].isna().sum()
    if check>0:
        raise ValueError(f'{check} additional states detected in ridership table. Update stations table.')
    
    mismatch=merged['State']!= merged['state']
    if mismatch.any():
        raise ValueError(f'{mismatch.sum()} mismatched state records found.')
    # pass