import pandas as pd

# Load dataset
df = pd.read_csv("Unemployment in India.csv")

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Rename columns
df.rename(columns={
    'Region': 'State',
    'Estimated Unemployment Rate (%)': 'Unemployment_Rate',
    'Estimated Employed': 'Employed',
    'Estimated Labour Participation Rate (%)': 'Labour_Participation_Rate'
}, inplace=True)

# ✅ FIX: Correct date parsing (day first)
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True, errors='coerce')

# Check how many dates failed
print("Invalid dates:", df['Date'].isna().sum())

# Remove rows with missing important values
df.dropna(subset=['Date', 'State', 'Unemployment_Rate'], inplace=True)

# Sort by date
df.sort_values('Date', inplace=True)

# Final check
print("\nAfter Cleaning:")
print(df.info())
print(df.head())

# Save cleaned dataset
df.to_csv("Unemployment_Cleaned.csv", index=False)

print("Data cleaning completed successfully!")
