import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text
from pathlib import Path

ROOT= Path(__file__).resolve().parent.parent
env_location= ROOT / '.env'
load_dotenv(env_location)

def get_engine():
    url=URL.create(
        drivername='mysql+mysqlconnector',
        username=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD'),
        host=os.getenv('DB_HOST'),
        port=int(os.getenv('DB_PORT')),
        database=os.getenv('DB_NAME')
    )
    
    return create_engine(url)

def load_data(engine, stations_df, calendar_df, ridership_df):
    stations_df=stations_df.copy()
    calendar_df=calendar_df.copy()
    ridership_df=ridership_df.copy()
    for df in [stations_df, calendar_df, ridership_df]:
        df.columns = df.columns.str.lower().str.replace(' ','_')

    ridership_df = ridership_df.rename(columns={'stations':'station'}) # names have been converted to lowercase
    
    with engine.begin() as connection:
        stations_df.to_sql(name='stations', con=connection, if_exists='append', index=False)
        calendar_df.to_sql(name='calendar', con=connection, if_exists='append', index=False)
        
        # Retrieving station_id from the stations table
        retrieve_station_id=pd.read_sql(text('SELECT station_id, station FROM stations'),con=connection)
        
        # Merging to establish relationship using station_id
        ridership_df=ridership_df.merge(retrieve_station_id, how='left', on='station', validate='many_to_one')
        if ridership_df['station_id'].isna().any():
            raise ValueError('Empty station_id found. Check for additional streets then the stations table value insertions.')
        # can safely drop columns to match the sql database table design
        ridership_df=ridership_df.drop(columns=['station','state'])
        
        ridership_df.to_sql(name='ridership', con=connection, if_exists='append', index=False)
        

        
