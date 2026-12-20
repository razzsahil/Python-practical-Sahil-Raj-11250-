# Name: Sahil Raj
# Roll Number: 11250
# Unit: 5
# Question Number: 5.1

import pandas as pd
from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parent

def main():
    data = [
        [1001, "2026-11-01", "East", "Electronics", "Mouse", 3, 500],
        [1002, "2026-11-02", "West", "Stationery", "Notebook", 10, 60],
        [1003, "2026-11-03", "North", "Electronics", "Keyboard", 2, 1200],
        [1004, "2026-11-04", "South", "Furniture", "Chair", 1, 3500],
        [1005, "2026-11-05", "East", "Stationery", "Pen", 20, 15],
        [1006, "2026-11-06", "West", "Electronics", "Headphones", 2, 1800],
        [1007, "2026-11-07", "North", "Furniture", "Desk", 1, 6000],
        [1008, "2026-11-08", "South", "Stationery", "File", 8, 40],
        [1009, "2026-11-09", "East", "Electronics", "Webcam", None, 1500],
        [1010, "2026-11-10", "West", "Furniture", "Lamp", 2, None],
        [1011, "2026-11-11", "North", "Stationery", "Marker", 6, 35],
        [1012, "2026-11-12", "South", "Electronics", "Speaker", 3, 900],
        [1013, "2026-11-13", "East", "Furniture", "Shelf", 1, 2400],
        [1014, "2026-11-14", "West", "Stationery", "Pencil", 15, 10],
        [1015, "2026-11-15", "North", "Electronics", "Monitor", 1, 9000],
    ]
    columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
    df = pd.DataFrame(data, columns=columns)

    # Add two duplicate rows as required, then remove duplicates.
    df = pd.concat([df, df.iloc[[1, 4]]], ignore_index=True)
    df = df.drop_duplicates().copy()
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())

    units_series = df["Units_Sold"]
    price_series = df["Unit_Price"]
    df["Total_Sales"] = units_series.mul(price_series, fill_value=0)

    print("--- CLEANED SALES DATA ---")
    print(df.to_string(index=False))
    print("\nloc sample (first 5 rows):")
    print(df.loc[0:4, ["Order_ID", "Region", "Total_Sales"]].to_string(index=False))
    print("\niloc sample (first 3 rows):")
    print(df.iloc[0:3, 0:4].to_string(index=False))
    print("\nGrouped summary by Region:")
    print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\nGrouped summary by Category:")
    print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\nDescribe:")
    print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())

    output_path = OUTPUT_DIR / "cleaned_sales.csv"
    df.to_csv(output_path, index=False)
    print(f"\nSaved cleaned data to {output_path.name}")

if __name__ == "__main__":
    main()
