import pandas as pd
## Part 1: Reading and inspecting data
df = pd.read_csv("global_sales.csv")
df.head(5)
print(df.dtypes)

df
mean_units = df["Units_Sold"].mean()
print(mean_units)
df["Units_Sold"].replace("NaN", mean_units, inplace = True)
df["Units_Sold"] = df["Units_Sold"].fillna(mean_units)
df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
df["Sales"] = df["Sales"].fillna(0)
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
##2. Indexing and Setting:
df = df.set_index("OrderID")
df = df.reset_index()
df = df.set_index("Date")
df

## Part 3: Filtering, Modifying, and Sorting
##1. Filtering Data:              
filt = (df["Sales"] > 500) & (df["Region"].isin(["Europe"]))


high_value_sales  = df[filt]
high_value_sales.head()

##2. Updating and Adding Columns:
df.iloc[4, df.columns.get_loc("Units_Sold")] = 99

df["Profit"] = df["Sales"] * 0.20
## 3. Sorting Data:
df_sorted = df.sort_values(by=["Region", "Sales"], ascending=[True, False])
## Part 4: Grouping and Aggregation (Analysis)
##1. Regional Performance:
regional_perf = df.groupby("Region").agg({
    "Sales": "sum",         # Summe der Sales
    "Units_Sold": "mean"    # Durchschnitt Units_Sold
})
##2. Product Deep Dive:
product_profit = df.groupby("Product")["Profit"].max()
##3. Time Series Analysis (Bonus/Challenge):
monthly_sales = df["Sales"].resample("M").sum()