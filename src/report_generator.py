import pandas as pd
import os
from datetime import datetime

def save_weather_report(
    city,
    temperature,
    humidity,
    condition,
    description,
    wind_speed
):

    # Create weather record
    weather_data = {
        "Date": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
        "City": [city],
        "Temperature": [temperature],
        "Humidity": [humidity],
        "Condition": [condition],
        "Description": [description],
        "Wind Speed": [wind_speed]
    }

    # Convert to DataFrame
    df = pd.DataFrame(weather_data)

    file_path = "data/weather_history.csv"

    # Append if file exists
    if os.path.exists(file_path):
        df.to_csv(file_path, mode='a', header=False, index=False)

    else:
        df.to_csv(file_path, index=False)

    print("\n✅ Weather report saved successfully!")