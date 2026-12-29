# Task 2: Exploratory Data Analysis

**Dataset:** restaurant tips, 244 bills (public sample from the seaborn-data repository). No currency is stated.

## Data check
7 columns, no missing values. One repeated row was kept because there is no bill ID to show it is a true duplicate.

## Key findings

| Question | Answer |
|---|---|
| Total sales | 4827.77 |
| Average bill / average tip | 19.79 / 16.08% of the bill |
| Best day by sales | Saturday (1778.40), then Sunday (1627.16) |
| Highest average bill | Sunday (21.41) |
| Lunch or dinner? | Dinner: 3660.30 against 1167.47 |

### Distribution
Most bills are small to medium (median 17.80), with a tail of large bills.

![Bill distribution](1_bill_distribution.png)

### Trends
Weekend days bring in far more than Thursday and Friday.

![Sales by day](2_sales_by_day.png)

### Relationships
Bigger bills tend to get bigger tips (correlation 0.68). Larger groups spend more (0.60).

![Bill vs tip](3_bill_vs_tip.png)

### Outliers
Using the IQR rule, there are 9 high bills (above 40.30) and 9 high tips (above 5.91). The largest tip is 10.00. They look like genuine values, so they were kept.

![Outliers](4_outliers.png)

### Unusual pattern
The average tip percentage generally falls as group size rises, from 21.7% (1 person) to 14.2% (5 people), rising slightly for 6. The groups of 1, 5 and 6 are very small, so treat this with caution.

## Suggestions
- Plan more staff and stock for Saturday and Sunday dinners.
- Test offers on Thursday and Friday to lift sales.

## Limitations
The data covers only four days of the week and has no dates, so it cannot show trends over months. These are patterns, not proof of cause.

## How to run
    pip install pandas matplotlib
    python eda.py
