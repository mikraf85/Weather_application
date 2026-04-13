import os
import pandas as pd
from config import Config
def save_to_excel(data, filename="weather_data.xlsx"):
    new_df = pd.DataFrame(data)

    if os.path.exists(filename):
        existing_df = pd.read_excel(filename)
        full_df = pd.concat([existing_df, new_df], ignore_index=True)
    else:
        full_df = new_df

    full_df.to_excel(filename, index=False)

def read_excel(filename="weather_data.xlsx"):
    return pd.read_excel(filename)


# ODCZYTYWANIE DANYCH
def read_excel(filepath):
    try:
        df = pd.read_excel(filepath)
        return df
    except Exception as e:
        print(e)