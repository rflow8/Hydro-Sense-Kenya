import pandas as pd
import numpy as np

def clean_weather_data(filepath):
    df = pd.read_csv(filepath, na_values=["NA", ""]) # Treats NA values and empty strings as missing values
    df['ts'] = pd.to_datetime(df['ts'])
    
    # Aggregate to daily
    daily = df.groupby(df['ts'].dt.date.rename('date')).agg({
        'rg1': 'sum',
        'temp_sht': 'mean',
        'humidity_sht': 'mean',
        'wind_spd': 'mean',
        'si1145_vis': 'mean'
    }).reset_index() # convert date index back to a regular column
    
    daily = daily.rename(columns={
        'rg1': 'rainfall_mm', 'temp_sht': 'temperature_c',
        'humidity_sht': 'humidity_pct', 'wind_spd': 'wind_speed_mps',
        'si1145_vis': 'solar_index'
    })
    daily['date'] = pd.to_datetime(daily['date'])
    daily['solar_index'] = daily['solar_index'] / daily['solar_index'].max()
    return daily

def clean_soil_data(filepath):
    df = pd.read_csv(filepath, na_values=["NA", ""])
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    # Impute pump flow
    ok_means = df[df['sensor_status'] == 'OK'].groupby('zone_id')['pump_flow_lpm'].mean()
    for idx in df[df['sensor_status'] == 'CHECK'].index:
        zone = df.loc[idx, 'zone_id']
        df.loc[idx, 'pump_flow_lpm'] = ok_means[zone] # Finds average of that zone and replaces the CHECK with the average
        df.loc[idx, 'sensor_status'] = 'FIXED'
        
    # Interpolate moisture by filling missing values using linear interpolation
    df['soil_moisture_pct'] = df.groupby('zone_id')['soil_moisture_pct'].transform(lambda x: x.interpolate())
    return df