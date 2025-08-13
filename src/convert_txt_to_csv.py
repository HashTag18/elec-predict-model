import pandas as pd
import os

# Define file paths
input_path = os.path.join("data", "household_power_consumption.txt")
output_path = os.path.join("data", "clean_power_data.csv")

# Load the data from TXT (semicolon-separated)
df = pd.read_csv(input_path, sep=';', low_memory=False, na_values='?')

# Drop rows with missing values
df.dropna(inplace=True)

# Combine 'Date' and 'Time' into one datetime column
df['Datetime'] = pd.to_datetime(df['Date'] + ' ' + df['Time'], format='%d/%m/%Y %H:%M:%S')
df.set_index('Datetime', inplace=True)

# Drop original Date and Time columns
df.drop(columns=['Date', 'Time'], inplace=True)

# Convert remaining columns to float
for col in df.columns:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# Save cleaned version to CSV
df.to_csv(output_path)
print(f"✅ Clean CSV saved at: {output_path}")
