import pandas as pd

# Load dataset
df = pd.read_csv("Shark Tank India.csv")

# Remove duplicates
df = df.drop_duplicates()

# Handle missing values
df['Amount Invested lakhs'] = df['Amount Invested lakhs'].fillna(0)
df['Equity Taken %'] = df['Equity Taken %'].fillna(0)

# Convert to numeric
df['Amount Invested lakhs'] = pd.to_numeric(df['Amount Invested lakhs'], errors='coerce')
df['Equity Taken %'] = pd.to_numeric(df['Equity Taken %'], errors='coerce')

# Create new columns
df['Amount Invested Crores'] = df['Amount Invested lakhs'] / 100
df['Deal Status'] = df['Amount Invested lakhs'].apply(lambda x: 'Deal' if x > 0 else 'No Deal')

# Clean column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# Save cleaned file
df.to_csv("SharkTankIndia_Cleaned.csv", index=False)

print("Cleaning Done ✅")