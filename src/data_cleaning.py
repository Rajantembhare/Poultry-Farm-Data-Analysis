 
import pandas as pd
from pathlib import Path

# Project paths
project_path = Path(__file__).resolve().parent.parent

file_path = project_path / "data" / "raw" / "FINAL DATA MATERIAL.xlsx"
output_path = project_path / "data" / "processed" / "cleaned_bird_stock.csv"

# Read original sheets
df = pd.read_excel(file_path, sheet_name="Daily_Bird_Stock")
sales = pd.read_excel(file_path, sheet_name="Bird_Sale_Details")

# Convert numeric columns
numeric_columns = [
    "Age_Days",
    "Opening_Birds",
    "Daily_Mortality",
    "Birds_Sold",
    "Closing_Birds"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

sales["Birds_Sold"] = pd.to_numeric(
    sales["Birds_Sold"], errors="coerce"
)

# Keep original values for audit
df["Original_Opening_Birds"] = df["Opening_Birds"]
df["Original_Birds_Sold"] = df["Birds_Sold"]
df["Original_Closing_Birds"] = df["Closing_Birds"]

# Correct identified stock entries
df.loc[df["Age_Days"] == 7, "Closing_Birds"] = 5481
df.loc[df["Age_Days"] == 18, "Opening_Birds"] = 5387
df.loc[df["Age_Days"] == 20, "Opening_Birds"] = 5383

# Allocate sales using actual sale dates
sales_by_date = sales.groupby("Date")["Birds_Sold"].sum()

df["Date"] = pd.to_datetime(df["Date"])
sales_by_date.index = pd.to_datetime(sales_by_date.index)

df["Birds_Sold"] = (
    df["Date"].map(sales_by_date).fillna(0)
)

# Recalculate closing stock from Day 43 onwards
for day in [43, 44, 45]:
    idx = df.index[df["Age_Days"] == day]

    if len(idx) == 1:
        i = idx[0]
        opening = df.at[i, "Opening_Birds"]
        mortality = df.at[i, "Daily_Mortality"]
        sold = df.at[i, "Birds_Sold"]

        if pd.notna(opening) and pd.notna(mortality):
            df.at[i, "Closing_Birds"] = (
                opening - mortality - sold
            )

        # Carry forward closing stock to next day
        next_idx = df.index[df["Age_Days"] == day + 1]
        if len(next_idx) == 1 and pd.notna(df.at[i, "Closing_Birds"]):
            df.at[next_idx[0], "Opening_Birds"] = df.at[i, "Closing_Birds"]

# Save separate cleaned file
df.to_csv(output_path, index=False)

print("Cleaned dataset saved successfully!")
print("File:", output_path)
print("\nSales total:", df["Birds_Sold"].sum())
print("\nFinal closing birds:", df.loc[
    df["Age_Days"] == 45, "Closing_Birds"
].iloc[0])
# Verify cleaned CSV file
cleaned_df = pd.read_csv(output_path)

print("\nCleaned Data Verification:")

print(cleaned_df[
    cleaned_df["Age_Days"].isin([7, 18, 20, 43, 44, 45])
][[
    "Age_Days",
    "Opening_Birds",
    "Daily_Mortality",
    "Birds_Sold",
    "Closing_Birds"
]].to_string(index=False))

print("\nTotal Records:", len(cleaned_df))

