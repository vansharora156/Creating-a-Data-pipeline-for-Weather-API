import pandas as pd
import json
import os
import glob
from datetime import datetime

RAW_DIR = "data/raw"
PROCESSED_FILE = "data/processed/weather_history.csv"

def process_raw_files():
    """
    Reads all JSON files from raw directory, cleans, processes, and appends to a master CSV.
    """
    files = glob.glob(os.path.join(RAW_DIR, "weather_*.json"))
    
    if not files:
        print("No new raw files found.")
        return None

    data_list = []
    
    for file in files:
        try:
            with open(file, 'r') as f:
                data = json.load(f)
                
            # Flatten relevant nested structures
            processed = {
                "timestamp": datetime.fromtimestamp(data.get("dt", 0)),
                "city": data.get("name"),
                "temp_kelvin": data["main"].get("temp"),
                "humidity": data["main"].get("humidity"),
                "pressure": data["main"].get("pressure"),
                "wind_speed": data["wind"].get("speed"),
                "description": data["weather"][0]["description"] if data.get("weather") else None
            }
            
            # Transformation: Kelvin to Celsius
            processed["temp_celsius"] = processed["temp_kelvin"] - 273.15
            
            data_list.append(processed)
            
            # Optional: Move processed file to archive to avoid re-processing
            # shutil.move(file, "data/archive/") 
            # For simplicity, we just keep append logic with deduplication
            
        except Exception as e:
            print(f"Error processing {file}: {e}")
            continue

    if not data_list:
        return None
        
    df_new = pd.DataFrame(data_list)
    
    # Cleaning: Drop duplicates based on timestamp
    if os.path.exists(PROCESSED_FILE):
        df_existing = pd.read_csv(PROCESSED_FILE)
        # Convert timestamp strings back to datetime for proper sorting/merging 
        df_existing['timestamp'] = pd.to_datetime(df_existing['timestamp'])
        
        df_combined = pd.concat([df_existing, df_new]).drop_duplicates(subset=['timestamp', 'city']).sort_values(by='timestamp')
    else:
        df_combined = df_new.sort_values(by='timestamp')

    # Statistics: Calculate Rolling Statistics
    # Calculate 1-hour rolling mean for temperature if enough data points exist
    # Here we simulate simpler stats like cumulative mean for demo
    df_combined['temp_rolling_mean'] = df_combined['temp_celsius'].rolling(window=3, min_periods=1).mean()
    df_combined['temp_max_daily'] = df_combined.groupby(df_combined['timestamp'].astype(str).str[:10])['temp_celsius'].transform('max')

    # Save processed data
    df_combined.to_csv(PROCESSED_FILE, index=False)
    print(f"Processed data saved to {PROCESSED_FILE}. Total records: {len(df_combined)}")
    
    return df_combined

if __name__ == "__main__":
    process_raw_files()
