# Data Profiler — Olist

A data quality profiling tool built with Python and Pandas. It inspects the [Olist Brazilian e-commerce dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) across four profiling layers and produces per-table JSON reports plus a single summary report.

---

## Project Structure

```
data_profiler_olist/
│
├── main.py                  # Entry point
├── orchestrator.py          # Coordinates loading and profiling of all tables
├── utils.py                 # CSV loader + console/log display helpers
├── logger.py                # Centralized logging (file + console)
│
├── configs/
│   └── table.py             # Table registry: file paths, rules, relationships
│
├── profilers/
│   ├── base_profiler.py     # Abstract base class
│   ├── structure.py         # Layer 1 — shape, dtypes, null counts
│   ├── content.py           # Layer 2 — value stats per column
│   ├── quality.py           # Layer 3 — business rule checks
│   ├── relationship.py      # Layer 4 — FK join rate checks
│   └── summary.py           # Aggregates all 4 layer results into one dict
│
├── reporters/
│   ├── json_reporter.py     # Writes output/report_<table>.json
│   └── summary_reporter.py  # Writes output/summary_report.json
│
├── datasets/                # Raw CSV files (not committed)
├── output/                  # Generated reports (not committed)
└── logs/                    # Log files (not committed)
```

---

## The 4 Profiling Layers

### Layer 1 — Structure
Answers: *What does the table look like?*

- Total rows, columns, cells
- Overall null percentage
- Per-column: dtype, null count, null %, unique value count
- Flags columns with > 20% nulls

### Layer 2 — Content
Answers: *What values are inside each column?*

- **Numeric columns** — min, max, mean, median, negative count, zero count
- **Date columns** — earliest date, latest date, future date count
- **Text columns** — top 5 most frequent values

### Layer 3 — Quality
Answers: *Does the data pass the business rules?*

Each check reports **PASS** or **FAIL**:

| Rule | Description |
|---|---|
| `primary_key` | No duplicate values |
| `not_null` | Column has zero nulls |
| `not_negative` | Numeric column has no negative values |
| `not_future` | Date column has no future dates |
| `allowed_values` | Column values are within a defined set |
| `row_count_min` | Table meets a minimum row count |

A quality score (%) is calculated as `passed / total checks`.

### Layer 4 — Relationships
Answers: *Do foreign keys match their reference tables?*

| Join Rate | Status |
|---|---|
| ≥ 95% | PASS |
| ≥ 80% | WARN |
| < 80% | FAIL |

Orphan records (FK values with no match) are counted and sampled.

---

## Datasets

Nine CSV files from the Olist dataset, placed in the `datasets/` directory:

| File | Description |
|---|---|
| `olist_customers_dataset.csv` | Customer profiles |
| `olist_geolocation_dataset.csv` | Zip code coordinates |
| `olist_sellers_dataset.csv` | Seller profiles |
| `olist_products_dataset.csv` | Product catalog |
| `olist_orders_dataset.csv` | Order headers |
| `olist_order_items_dataset.csv` | Order line items |
| `olist_order_payments_dataset.csv` | Payment records |
| `olist_order_reviews_dataset.csv` | Customer reviews |
| `product_category_name_translation.csv` | Category name translations |

---

## Output

Each run produces files in the `output/` directory:

| File | Description |
|---|---|
| `report_<table>.json` | Full 4-layer profile for one table |
| `summary_report.json` | One-line result per table (PASS/FAIL overview) |

Files are **overwritten on each run** (no timestamp accumulation).

### Example `summary_report.json`

```json
{
  "overall_status": "FAIL",
  "tables_total": 9,
  "tables_passed": 8,
  "tables_failed": 1,
  "tables": [
    {
      "table": "olist_customers",
      "overall": "PASS",
      "rows": 99441,
      "columns": 5,
      "null_pct": 0.0,
      "quality_score": 100.0,
      "checks_passed": 8,
      "checks_failed": 0,
      "fk_total": 0,
      "fk_issues": 0
    }
  ]
}
```

---

## Setup

```bash
# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS / Linux

# Install dependencies
pip install pandas openpyxl
```

---

## Usage

**Profile all tables:**

```bash
python main.py
```

**Profile a single table:**

```python
# In main.py, change:
orchestrator.run()
# to:
orchestrator.run(target_table="olist_customers")
```

---

## Adding a New Table

1. Add a new entry to `configs/table.py`:

```python
"my_table": {
    "file": "datasets/my_table.csv",
    "rules": {
        "primary_key":   "id",
        "row_count_min": 100,
        "not_null":      ["id", "name"],
        "not_negative":  ["amount"],
        "not_future":    ["created_at"],
        "allowed_values": {
            "status": ["active", "inactive"]
        },
    },
    "relationships": [
        {
            "fk_col":    "order_id",
            "ref_table": "olist_orders",
            "ref_col":   "order_id",
        }
    ],
}
```

2. Place the CSV file in `datasets/`.
3. Run `python main.py`.

---

## Logging

Logs are written to both the console and `logs/data_pipeline.log`.

Format:
```
2026-07-30 15:07:04,119 | INFO | utils | [customer_state] allowed values [PASS] all values valid
```
