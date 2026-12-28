def validate_ridership(ridership_df):
    # if ridership_df.shape[0]!= 143 and ridership_df.shape[1]!=13:   
    #     raise ValueError('Invalid data lengths')                      
    # validating overall shape is not good idea  due to the
    # unconfirmed inclusion of all reporting months plus no harcoding row numbers
    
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
     
    # checking negative values
    negatives=(ridership_df.select_dtypes(include='number')<0).sum().sum()   
    if negatives!=0:
        raise ValueError(f'{negatives} negative values detected')
    
    # checking if values match (by comparing extracted data with calculation)
    calculated_monthly_total=ridership_df['Total_Weekday']+ridership_df['Total_Sat']+ridership_df['Total_Sun']+ridership_df['Total_Holiday']
    if (ridership_df['Monthly Total']!=calculated_monthly_total).any():
        raise ValueError('Monthly totals do not match with individual days total')
    
    
    
def validate_calendar(calendar_df,expected_months):
    # check for missing values (days in month)
    days_missing=calendar_df[['Weekdays','Saturdays','Sundays']].isna().sum().sum() # Holidays are excluded as they can be missing in a given month
    if days_missing>0:
        raise ValueError(f'{days_missing} days found in calendar table')
        
    # check for missing months  
    if expected_months!=calendar_df['report_month'].nunique():
        raise ValueError("Number of months in raw pdf do not match with number in calendar table")
    
    # check for total days in a month
    total_days=calendar_df['Weekdays']+calendar_df['Saturdays']+calendar_df['Sundays']+calendar_df['Holidays']
    expected_days=calendar_df['report_month'].dt.days_in_month
    if (total_days!=expected_days).any():
        raise ValueError('Days in a month do not match')
    
    
    
def validate_station(ridership_df,station_df):
    # check for duplicates within the station table
    duplicate_stations=station_df.duplicated(subset='station').sum()
    if duplicate_stations!=0:
        raise ValueError(f'{duplicate_stations} duplicate stations record found in stations table.') 
    
    # check for missing values within the station table
    if station_df[['station','state']].isna().any().any():
        raise ValueError('Missing data found in station table.')
    
    # check for additional states in the ridership table
    merged=ridership_df.merge(station_df,how='left',left_on='Stations',right_on='station',validate='many_to_one')
    check=merged['station'].isna().sum()
    if check>0:
        raise ValueError(f'{check} additional states detected in ridership table. Update stations table.')
    
    # check for mismatch states value between the ridership and station table
    mismatch=merged['State']!= merged['state']
    if mismatch.any():
        raise ValueError(f'{mismatch.sum()} mismatched state records found.')

    

def validate_raw_averages(ridership_df,calendar_df):
    # check for raw avg values from the pdf
    combined_data=ridership_df.merge(calendar_df,how='left',left_on='report_month',right_on='report_month',validate='many_to_one')
    # diff=[]
    # calc_avg_weekday=combined_data['Total_Weekday']/combined_data['Weekdays']
    # diff.append((abs(calc_avg_weekday-combined_data['Avg_Weekday'])>0.5).sum())
    # calc_avg_sat=combined_data['Total_Sat']/combined_data['Saturdays']
    # diff.append((abs(calc_avg_sat-combined_data['Avg_Sat'])>0.5).sum())
    # calc_avg_sun=combined_data['Total_Sun']/combined_data['Sundays']
    # diff.append((abs(calc_avg_sun-combined_data['Avg_Sun'])>0.5).sum())
    # calc_avg_holiday=combined_data['Total_Holiday']/combined_data['Holidays']
    # diff.append((abs(calc_avg_holiday-combined_data['Avg_Holiday'])>0.5).sum())
    # calc_daily_avg=combined_data['Monthly Total']/combined_data['report_month'].dt.days_in_month
    # diff.append((abs(calc_daily_avg-combined_data['Avg_daily'])>0.5).sum())
    # if sum(diff)>0:
    #     raise ValueError(f'{sum(diff)} average numbers do not match in the raw data.')
    
    # check for missing values:
    null=combined_data.isna().sum().sum()
    if null >0:
        raise ValueError(f'{null} missing values found after joining ridership and calendar tables.')
    # Above formula works. But below is a better way to calculate this instead of repeating formulas
    combined_data['days_in_month']=combined_data['report_month'].dt.days_in_month
    avg_check=[
        ('Total_Weekday','Weekdays','Avg_Weekday'),
        ('Total_Sat','Saturdays','Avg_Sat'),
        ('Total_Sun','Sundays','Avg_Sun'),
        ('Total_Holiday','Holidays','Avg_Holiday'),
        ('Monthly Total','days_in_month','Avg_daily'),
    ]
    for total,days,avg in avg_check:
        zeros=(combined_data[days]==0)
        valid_days=combined_data.loc[~zeros]
        calc=valid_days[total]/valid_days[days]
        not_valid=(abs(calc-valid_days[avg])>0.5).sum()
        if not_valid>0:
            raise ValueError(f'{not_valid} mismatches were detected in {avg}.')
        
        zero_days=combined_data.loc[zeros]
        if((zero_days[total]!=0) | (zero_days[avg]!=0)).any():
            raise ValueError(f'Value found in raw pdf even when there were 0 {days}.')
        
        
        
def validate_ytd_records(ridership_df,ytd_df):
    monthly_total=ridership_df.groupby('Stations',as_index=False)['Monthly Total'].sum()
    check_total=monthly_total.merge(ytd_df,how='outer',on='Stations',validate='one_to_one',indicator=True)
    total_rec=(check_total['Monthly Total']!=check_total['ytd_total'])
    if total_rec.any():
        raise ValueError(f'{total_rec.sum()} records of overall monthly sum do not match with ytd totals.')
    
    no_match= (check_total['_merge']!='both')
    if no_match.any():
        raise ValueError(f'{no_match.sum()} stations did not match with the ytd station numbers.')
    
    
    
    