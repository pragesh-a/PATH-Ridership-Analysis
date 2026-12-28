import pandas as pd
import pdfplumber

Conflicted_Station_Names={
    'Pavonia/ Newport': 'Newport'
}

def extract_month(page,ytd=False):
    lines=page.extract_text().splitlines()
    records=[]
    stations_state={}
    current_state=None
    for line in lines:
        if line=='NEW YORK STATIONS':
            current_state='NY'
            continue
        if line=='NEW JERSEY STATIONS':
            current_state='NJ'
            continue
        row=line.rsplit(maxsplit=5)
        if (len(row)==6) and ('TOTAL' not in row[0]): # filtering station numbers
            try:
                numbers=[int(i.replace(',','')) for i in row[1:]] # str to int
                station=Conflicted_Station_Names.get(row[0],row[0])
                record=[station]+numbers
                records.append(record)
                stations_state[station]=current_state  # stores NY or NJ based on the iteration
            except ValueError:
                continue

    # setting granularity to individual stations  
    matched_records={}
    for r in records:
        if r[0] not in matched_records:
            matched_records[r[0]]= r[1:]
        else:
            matched_records[r[0]].extend(r[1:])
    # print(matched_records)

    df=pd.DataFrame.from_dict(matched_records,orient='index', columns=['Monthly Total','Avg_Weekday','Avg_Sat','Avg_Sun','Avg_Holiday','Avg_daily','Total_Weekday','Total_Sat','Total_Sun','Total_Holiday'])
    df=df.rename_axis('Stations').reset_index()

    # exiting for yearly records
    if ytd:
        ytd=df[['Stations','Monthly Total']].rename(columns={'Monthly Total':'ytd_total'})
        return ytd

    # extracting months, year, and days denominators
    report_month = pd.to_datetime(lines[1],format="%B %Y")
    for k,lin in enumerate(lines):
        if lin.startswith('Totals'):
            splt=lin.split()[1:]
            if  (len(splt)!=4) or not all(x.isdigit() for x in splt):
                splt=lines[k+1].split()

            Weekday, Sat, Sun, Holiday=map(int, splt)
            break

    # granularity to stations per month
    df.insert(0,'report_month',report_month)
    df.insert(2, 'State', df['Stations'].map(stations_state))

    stations=pd.DataFrame.from_dict(stations_state, orient='index',columns=['state'])
    stations=stations.rename_axis('station').reset_index()

    calendar_df=pd.DataFrame({
        'report_month':[report_month],
        'Weekdays': [Weekday],
        'Saturdays':[Sat],
        'Sundays':[Sun],
        'Holidays':[Holiday]
    })
    return df, calendar_df, stations

def extract_year(loc):
    ridership=[]
    calendar=[]
    with pdfplumber.open(loc) as pdf:
        expected_months=len(pdf.pages)-1
        for page in pdf.pages[:-1]:
            df,calendar_df,stations= extract_month(page)
            ridership.append(df)
            calendar.append(calendar_df)
            
        ytd_df=extract_month(pdf.pages[-1],ytd=True)
        
    ridership_df=pd.concat(ridership,ignore_index=True)
    calendar_df=pd.concat(calendar,ignore_index=True)
    return ridership_df, calendar_df, stations, expected_months, ytd_df

    
        