# Data Profiling with Pandas

## 1. What is data profiling?

**Data profiling = examining a dataset you did NOT create, to understand what it actually contains, before you trust it or build pipelines on it.**

Think of it as a medical checkup for data. Before a doctor treats a patient, they measure temperature, blood pressure, heart rate. Before a data engineer loads data into a warehouse, they profile it: row counts, missing values, duplicates, weird values, broken formats.

> Rule of thumb in data engineering: **never load data you haven't profiled.**
> Garbage that enters your pipeline silently becomes garbage in every dashboard downstream.

## 2. The Big Picture

Data profiling sits at the very start of every data pipeline:

```
 SOURCE DATA          PROFILING              DECISIONS              PIPELINE
┌────────────┐   ┌─────────────────┐   ┌──────────────────┐   ┌──────────────┐
│ CSV / API  │──▶│ 1. Structure    │──▶│ What to clean?   │──▶│ Ingest       │
│ Database   │   │ 2. Content      │   │ What to reject?  │   │ Transform    │
│ Excel/logs │   │ 3. Relationships│   │ What rules to    │   │ Validate     │
└────────────┘   └─────────────────┘   │ enforce forever? │   │ Load (DWH)   │
                                       └──────────────────┘   └──────────────┘
```

Industry-standard profiling has **3 categories of discovery**:

| Category                   | Question it answers                      | Example                            |
| -------------------------- | ---------------------------------------- | ---------------------------------- |
| **Structure discovery**    | Is the data shaped correctly?            | Column count, data types, formats  |
| **Content discovery**      | Are the values themselves valid?         | Nulls, duplicates, outliers, typos |
| **Relationship discovery** | Do tables/columns agree with each other? | Foreign keys, cross-column logic   |

Within those 3 categories, a professional profiler routinely checks about **10 concrete cases**. That is the practical answer to "how many cases does a data profiler do."

## 3. The 10 Profiling Cases

Assume `df = pd.read_csv("data/messy_orders.csv")` for all examples.

### Category A — Structure Discovery

**Case 1: Shape & schema** — how big is it, what columns exist, what types did Pandas infer?

```python
df.shape                 # (rows, columns)
df.dtypes                # inferred types — 'object' often means "dirty"
df.info(memory_usage="deep")
```

Red flag: a column you expect to be numeric (like `price`) shows up as `object` — something non-numeric is hiding in it.

**Case 2: Data type validity** — do values actually match the intended type?

```python
# Which price values fail to convert to a number?
prices = pd.to_numeric(df["price"], errors="coerce")
df.loc[prices.isna() & df["price"].notna(), "price"]

# Which dates fail to parse?
dates = pd.to_datetime(df["order_date"], errors="coerce", format="mixed")
df.loc[dates.isna() & df["order_date"].notna(), "order_date"]
```

**Case 3: Format / pattern conformity** — do strings match the expected pattern?

```python
# Emails should match a basic pattern
bad_emails = ~df["email"].str.match(r"^[\w.+-]+@[\w-]+\.[\w.]+$", na=False)
df.loc[bad_emails & df["email"].notna(), "email"]
```

### Category B — Content Discovery

**Case 4: Completeness (missing values)** — how much is missing, and where?

```python
df.isna().sum()                          # nulls per column
(df.isna().mean() * 100).round(1)        # percentage per column
# Careful: "missing" also hides as "", "N/A", "unknown", "-"
df.replace(["", "N/A", "n/a", "unknown", "-"], pd.NA).isna().sum()
```

**Case 5: Uniqueness & duplicates** — full-row duplicates and duplicate keys.

```python
df.duplicated().sum()                       # identical rows
df["order_id"].duplicated().sum()           # duplicate primary keys — very bad
df[df.duplicated(subset="order_id", keep=False)].sort_values("order_id")
```

**Case 6: Cardinality (distinct values)** — how many unique values per column?

```python
df.nunique()
```

Interpretation: a `country` column with 200 unique values in 100 rows means free-text chaos. An ID column with fewer unique values than rows means duplicates.

**Case 7: Distribution & summary statistics** — min, max, mean, quartiles.

```python
df.describe()                    # numeric columns
df.describe(include="object")    # text columns: count, unique, top, freq
df["quantity"].value_counts()
```

**Case 8: Range & outlier detection** — impossible or extreme values.

```python
# Domain rules: quantity must be positive, price must be >= 0
df[df["quantity"] <= 0]
df[pd.to_numeric(df["price"], errors="coerce") < 0]

# Statistical outliers with the IQR rule
q1, q3 = df["quantity"].quantile([0.25, 0.75])
iqr = q3 - q1
df[(df["quantity"] < q1 - 1.5 * iqr) | (df["quantity"] > q3 + 1.5 * iqr)]
```

**Case 9: Consistency (categorical standardization)** — the same thing written many ways.

```python
df["status"].value_counts()
# e.g. 'shipped', 'Shipped', 'SHIPPED', ' shipped ' are 4 different values!
df["status"].str.strip().str.lower().value_counts()   # normalized view
```

### Category C — Relationship Discovery

**Case 10: Cross-column & cross-table integrity** — do related values agree?

```python
# Cross-column: total should equal quantity * price
price_num = pd.to_numeric(df["price"], errors="coerce")
expected = df["quantity"] * price_num
mismatch = (df["total"] - expected).abs() > 0.01
df[mismatch & expected.notna()]

# Cross-table (referential integrity): every customer_id must exist in customers table
# orphans = ~df["customer_id"].isin(customers["customer_id"])
```

## 4. Cheat sheet — the 10 cases in one table

| #   | Case             | Key Pandas tools                                   |
| --- | ---------------- | -------------------------------------------------- |
| 1   | Shape & schema   | `.shape`, `.dtypes`, `.info()`                     |
| 2   | Type validity    | `pd.to_numeric(errors="coerce")`, `pd.to_datetime` |
| 3   | Format/pattern   | `.str.match()`, `.str.contains()`                  |
| 4   | Completeness     | `.isna().sum()`, `.replace()`                      |
| 5   | Uniqueness       | `.duplicated()`, `subset=`                         |
| 6   | Cardinality      | `.nunique()`                                       |
| 7   | Distribution     | `.describe()`, `.value_counts()`                   |
| 8   | Range & outliers | boolean filters, `.quantile()` (IQR)               |
| 9   | Consistency      | `.str.strip().str.lower()`, `.value_counts()`      |
| 10  | Integrity        | column math, `.isin()`                             |

## 5. From profiling to production (the data engineering angle)

Profiling is exploratory — you do it once per new source. In production you turn your findings into **automated checks**:

- Findings → **data quality rules** ("order_id must be unique", "price ≥ 0")
- Rules → enforced by tools like **Great Expectations**, **Soda**, **dbt tests**, or plain `assert` statements in your pipeline
- Failed checks → alerts, quarantined rows, or blocked loads

## 6. Bonus: one-command automated profiling

```python
# pip install ydata-profiling
from ydata_profiling import ProfileReport
import pandas as pd

df = pd.read_csv("data/messy_orders.csv")
ProfileReport(df, title="Orders Profile").to_file("orders_profile.html")
```

This generates an HTML report covering most of the 10 cases automatically. Great for a first look — but you still need the manual skills to interpret it and to profile data too big for it.

Now go do `exercises.py`!
