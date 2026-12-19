import numpy as np
import pandas as pd
import pdfplumber
from datetime import datetime

pdf=pdfplumber.open('/Users/pragesh/Documents/PATH_ANALYSIS/data/2026-PATH-Monthly-Ridership-Report.pdf')
page1=pdf.pages[0]
lines=page1.extract_text().splitlines()

records=[]
stations_state={}
for line in lines:
    if line=='NEW YORK STATIONS':
        current_state='NY'
        continue
    if line=='NEW JERSEY STATIONS':
        current_state='NJ'
        continue
    row=line.rsplit(maxsplit=5)
    if (len(row)==6) & ('TOTAL' not in row[0]):
        try:
            numbers=[int(i.replace(',','')) for i in row[1:]]
            record=[row[0]]+numbers
            records.append(record)
            stations_state[row[0]]=current_state
        except ValueError:
            continue
        
matched_records={}
for r in records:
    if r[0] not in matched_records:
        matched_records[r[0]]= r[1:]
    else:
        matched_records[r[0]].extend(r[1:])
# print(matched_records)

df=pd.DataFrame.from_dict(matched_records,orient='index', columns=['Jan (Totals)','Avg_Weekday','Avg_Sat','Avg_Sun','Avg_Holiday','Avg_daily(Jan)','Total_Weekday','Total_Sat','Total_Sun','Total_Holiday'])
df=df.rename_axis('Stations').reset_index()
# print(df)

# integrity check
# print(df['Jan (Totals)']==df['Total_Weekday']+df['Total_Sat']+df['Total_Sun']+df['Total_Holiday'])

report_month = datetime.strptime(lines[1], "%B %Y").date()
Weekday, Sat, Sun, Holiday=lines[4].rsplit(maxsplit=4)[1:]

df.insert(0,'report_month',report_month)
df.insert(1,'State',stations_state.values())
print(df)