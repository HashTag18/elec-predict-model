import pandas as pd
import os

def load_and_preprocess(path="data/clean_power_data.csv"):
    df = pd.read_csv(path, index_col='Datetime', parse_dates=True)

    # Optional: Resample to hourly data (from minute-wise)
    df = df.resample('h').mean()

    # Add time-based features
    df['hour'] = df.index.hour
    df['day'] = df.index.day
    df['dayofweek'] = df.index.dayofweek
    df['month'] = df.index.month

    return df

if __name__ == "__main__":
    df = load_and_preprocess()
    print(df.head())
    df.to_csv("data/preprocessed_power_data.csv")
    print("✅ Preprocessed data saved to data/preprocessed_power_data.csv")
