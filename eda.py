from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).parent

# 1. Load and inspect
df = pd.read_csv(folder / "tips.csv")
print(df.head())
df.info()
print("\nMissing values:\n", df.isnull().sum())
print("\nDuplicate rows:", df.duplicated().sum())
# Repeated rows are kept: there is no bill ID, so they may be separate bills

# 2. Descriptive statistics
print("\n", df.describe().round(2))
for col in ["day", "time", "sex", "smoker"]:
    print("\n", df[col].value_counts())

def save(name, title):
    plt.title(title)
    plt.tight_layout()
    plt.savefig(folder / name)
    plt.close()

# 3. Distributions
df["total_bill"].plot(kind="hist", bins=20)
plt.xlabel("Total bill")
save("1_bill_distribution.png", "Distribution of bill amounts")

# 4. Trends by day and time
by_day = df.groupby("day")["total_bill"].agg(["count", "sum", "mean"])
by_day = by_day.reindex(["Thur", "Fri", "Sat", "Sun"])
print("\nBy day:\n", by_day.round(2))
print("\nBy time:\n", df.groupby("time")["total_bill"].agg(["count", "sum", "mean"]).round(2))
by_day["sum"].plot(kind="bar", rot=0)
plt.ylabel("Total sales")
save("2_sales_by_day.png", "Sales by day")

# 5. Relationships
print("\nCorrelation:\n", df[["total_bill", "tip", "size"]].corr().round(2))
df.plot(kind="scatter", x="total_bill", y="tip")
save("3_bill_vs_tip.png", "Bill amount vs tip")

# 6. Outliers (IQR rule)
for col in ["total_bill", "tip"]:
    q1, q3 = df[col].quantile([0.25, 0.75])
    upper = q3 + 1.5 * (q3 - q1)
    lower = q1 - 1.5 * (q3 - q1)
    out = df[(df[col] > upper) | (df[col] < lower)]
    print(f"\n{col}: {len(out)} outliers (limits {lower:.2f} to {upper:.2f}), max {df[col].max()}")
df[["total_bill", "tip"]].plot(kind="box")
save("4_outliers.png", "Outliers in bill and tip")

# 7. Business questions
df["tip_pct"] = df["tip"] / df["total_bill"] * 100
print("\nTotal sales:", round(df["total_bill"].sum(), 2))
print("Average bill:", round(df["total_bill"].mean(), 2))
print("Average tip %:", round(df["tip_pct"].mean(), 2))
for col in ["day", "time", "size", "smoker", "sex"]:
    print("\nTip % by", col, "\n", df.groupby(col)["tip_pct"].agg(["count", "mean"]).round(2))