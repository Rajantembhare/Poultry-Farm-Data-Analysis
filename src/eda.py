
import pandas as pd
from pathlib import Path

# Project path
project_path = Path(__file__).resolve().parent.parent

# Cleaned dataset load karo
file_path = project_path / "data" / "processed" / "cleaned_bird_stock.csv"

df = pd.read_csv(file_path)

# Basic analysis
print("POULTRY FARM - BIRD ANALYSIS")

print("\nTotal Birds Sold:")
print(df["Birds_Sold"].sum())

print("\nTotal Mortality:")
print(df["Daily_Mortality"].sum())

print("\nDaily Mortality Statistics:")
print(df["Daily_Mortality"].describe())

print("\nHighest Daily Mortality:")
print(df.loc[
    df["Daily_Mortality"].idxmax(),
    ["Age_Days", "Daily_Mortality"]
])

import matplotlib.pyplot as plt

# Daily mortality trend
plt.figure(figsize=(12, 5))

plt.plot(
    df["Age_Days"],
    df["Daily_Mortality"],
    marker="o"
)

plt.title("Daily Bird Mortality Trend")
plt.xlabel("Bird Age (Days)")
plt.ylabel("Number of Birds Died")

plt.xticks(range(1, 46, 2))
plt.grid(True)

plt.tight_layout()
plt.savefig(
    project_path / "reports" / "daily_mortality_trend.png"
)

plt.show()

 
# Overall mortality percentage

initial_birds = 5526
total_mortality = df["Daily_Mortality"].sum()

mortality_percentage = (
    total_mortality / initial_birds
) * 100

print("\nOVERALL MORTALITY ANALYSIS")

print("Initial Birds:", initial_birds)
print("Total Mortality:", total_mortality)

print(
    "Overall Mortality Percentage:",
    round(mortality_percentage, 2), "%"
)

# Daily mortality percentage
df["Daily_Mortality_Percent"] = (
    df["Daily_Mortality"] / initial_birds
) * 100

print("\nHighest Daily Mortality Percentage:")
print(
    round(df["Daily_Mortality_Percent"].max(), 2),
    "%"
)

# Overall mortality percentage

initial_birds = 5526
total_mortality = df["Daily_Mortality"].sum()

mortality_percentage = (
    total_mortality / initial_birds
) * 100

print("\nOVERALL MORTALITY ANALYSIS")

print("Initial Birds:", initial_birds)
print("Total Mortality:", total_mortality)

print(
    "Overall Mortality Percentage:",
    round(mortality_percentage, 2), "%"
)

# Daily mortality percentage
df["Daily_Mortality_Percent"] = (
    df["Daily_Mortality"] / initial_birds
) * 100

print("\nHighest Daily Mortality Percentage:")
print(
    round(df["Daily_Mortality_Percent"].max(), 2),
    "%"
)

# Read actual bird sale details
project_path = Path(__file__).resolve().parent.parent

file_path = (
    project_path / "data" / "raw" / "FINAL DATA MATERIAL.xlsx"
)

sales = pd.read_excel(
    file_path,
    sheet_name="Bird_Sale_Details"
)

total_sold = sales["Birds_Sold"].sum()
total_weight = sales["Total_Weight_Kg"].sum()

average_weight = total_weight / total_sold

print("\nBIRD SALE PERFORMANCE")

print("Total Birds Sold:", total_sold)
print("Total Sale Weight:", round(total_weight, 2), "kg")

print(
    "Average Weight Per Bird:",
    round(average_weight, 3), "kg"
)

# Read actual feed performance sheet

feed = pd.read_excel(
    file_path,
    sheet_name="Feed_Performance"
)

print("\nFEED PERFORMANCE DATA")

print("Total Feed Records:", len(feed))

print("\nFeed Column Names:")
print(feed.columns.tolist())

print("\nFeed Data Sample:")
print(feed.head(10).to_string(index=False))

print("\nMissing Feed Values:")
print(feed.isnull().sum())

print("\nFEED AGE VALIDATION")

print("Total rows:", len(feed))

print("Missing Age Days:")
print(feed["Age_Days"].isna().sum())

print("\nAge-wise record count:")
print(feed["Age_Days"].value_counts().sort_index().to_string())

print("\nDuplicate Age Days:")
print(
    feed.loc[
        feed["Age_Days"].duplicated(keep=False),
        ["Age_Days"]
    ].to_string(index=False)
)

print("\nLast 10 Feed Records:")
print(
    feed[[
        "Age_Days",
        "PS_PreStarter_gms",
        "ST_Starter_gms",
        "GRW_Grower_Kg",
        "FIN_Finisher_gms",
        "Actual_ABW_g",
        "FCR"
    ]].tail(10).to_string(index=False)
)

# Remove only rows where Age_Days is blank
feed_valid = feed.dropna(subset=["Age_Days"]).copy()

print("\nFEED DATA CLEANING")
print("Original rows:", len(feed))
print("Valid feed rows:", len(feed_valid))
print("Removed blank rows:", len(feed) - len(feed_valid))

print("\nDuplicate Age Days:")
print(
    feed_valid.loc[
        feed_valid["Age_Days"].duplicated(keep=False),
        ["Age_Days"]
    ].to_string(index=False)
)

print("\nFinal Age Range:")
print("Minimum age:", feed_valid["Age_Days"].min())
print("Maximum age:", feed_valid["Age_Days"].max())
# STANDARD ABW VS ACTUAL ABW

abw_data = feed.dropna(
    subset=["Standard_ABW_g", "Actual_ABW_g"]
)

plt.figure(figsize=(10, 5))

plt.plot(
    abw_data["Age_Days"],
    abw_data["Standard_ABW_g"],
    marker="o",
    label="Standard ABW"
)

plt.plot(
    abw_data["Age_Days"],
    abw_data["Actual_ABW_g"],
    marker="o",
    label="Actual ABW"
)

plt.title("Standard ABW vs Actual ABW")
plt.xlabel("Bird Age (Days)")
plt.ylabel("Average Body Weight (Grams)")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()
# DAILY FEED CONSUMPTION ANALYSIS

feed_columns = [
    "PS_PreStarter_gms",
    "ST_Starter_gms",
    "GRW_Grower_Kg",
    "FIN_Finisher_gms"
]

feed["Daily_Feed_Total"] = feed[feed_columns].sum(axis=1, min_count=1)

plt.figure(figsize=(10, 5))

plt.bar(
    feed["Age_Days"],
    feed["Daily_Feed_Total"]
)

plt.title("Daily Feed Consumption by Bird Age")
plt.xlabel("Bird Age (Days)")
plt.ylabel("Recorded Feed Quantity")
plt.grid(axis="y")

plt.tight_layout()
plt.show()
print(feed[feed_columns].sum())
 




