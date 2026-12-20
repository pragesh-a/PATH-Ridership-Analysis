import pandas as pd
import pdfplumber
from datetime import datetime

def extract_month(page):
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
                record=[row[0]]+numbers
                records.append(record)
                stations_state[row[0]]=current_state  # stores NY or NJ based on the iteration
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

    # extracting months, year, and days denominators
    report_month = datetime.strptime(lines[1], "%B %Y").date()
    Weekday, Sat, Sun, Holiday=map(int, lines[4].rsplit(maxsplit=4)[1:])

    df.insert(0,'report_month',report_month)
    df.insert(1, 'State', df['Stations'].map(stations_state))

    # integrity check
    calculated_total = (
    df['Total_Weekday']
    + df['Total_Sat']
    + df['Total_Sun']
    + df['Total_Holiday']
    )
    if not (df['Monthly Total'] == calculated_total).all():
        raise ValueError(f"Ridership mismatch for {report_month}")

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

def main():
    ridership=[]
    calendar=[]
    loc='/Users/pragesh/Documents/PATH_ANALYSIS/data/2026-PATH-Monthly-Ridership-Report.pdf'
    with pdfplumber.open(loc) as pdf:
        for page in pdf.pages[:-1]:
            df,calendar_df,stations= extract_month(page)
            ridership.append(df)
            calendar.append(calendar_df)
    ridership_df=pd.concat(ridership,ignore_index=True)
    calendar_df=pd.concat(calendar,ignore_index=True)
    print(ridership_df)
    print(calendar_df)
    print(stations)
    
if __name__== "__main__":
    main()
        