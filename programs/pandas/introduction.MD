# 📊 Data Profiling Checklist for Data Engineering

> **Purpose**
>
> Data profiling is the process of understanding the quality, structure, and business meaning of a dataset **before** performing data cleaning, ETL, or analysis.
>
> **Golden Rule**
>
> > **Profile first → Clean later → Validate → Load**

---

# Data Profiling Workflow

```text
Raw Data
    │
    ▼
Business Understanding
    │
    ▼
Structure Discovery
    │
    ▼
Content Discovery
    │
    ▼
Data Quality Rules
    │
    ▼
Relationship Discovery
    │
    ▼
Generate Profile Report
    │
    ▼
Data Cleaning
    │
    ▼
Validation
    │
    ▼
Data Warehouse
```

---

# Phase 1 — Business Understanding

## Goal

Understand **what the dataset represents** before writing any code.

## Questions to Ask

- [ ] What does this dataset represent?
- [ ] What does one row represent?
- [ ] Why does this table exist?
- [ ] Which business process created this data?
- [ ] What is the primary key?
- [ ] Does it have foreign keys?
- [ ] Which tables are related?

### Example (Customers)

| Question           | Answer              |
| ------------------ | ------------------- |
| One row represents | One customer record |
| Primary Key        | customer_id         |
| Related Table      | orders              |

---

# Phase 2 — Structure Discovery

## Goal

Understand the schema and dataset structure.

## Dataset Level

Check:

- [ ] Total Rows
- [ ] Total Columns
- [ ] Duplicate Rows
- [ ] Duplicate Column Names
- [ ] Memory Usage

---

## Column Level

For every column check:

- [ ] Column Name
- [ ] Data Type
- [ ] Nullable?
- [ ] Numeric?
- [ ] Categorical?
- [ ] Datetime?
- [ ] Constant Column?

Example

| Column         | Type   |
| -------------- | ------ |
| customer_id    | string |
| customer_city  | string |
| customer_state | string |

---

# Phase 3 — Content Discovery

## Goal

Understand the values inside every column.

---

## Completeness

Check

- [ ] Null Count
- [ ] Null Percentage
- [ ] Empty String Count

Reason

Measure data completeness.

---

## Cardinality

Check

- [ ] Unique Values
- [ ] Duplicate Values

Reason

Understand uniqueness.

Example

```
customer_state

SP
RJ
MG
```

Only 27 unique values.

---

## Sample Values

Check

- [ ] First 3 values
- [ ] Random 3 values

Reason

Quickly understand the data.

---

## Distribution

### Numeric Columns

Check

- [ ] Minimum
- [ ] Maximum
- [ ] Mean
- [ ] Median
- [ ] Standard Deviation

---

### Categorical Columns

Check

- [ ] Top 10 Values
- [ ] Frequency

---

## Text Quality

Check

- [ ] Leading Spaces
- [ ] Trailing Spaces
- [ ] Empty Strings
- [ ] Unexpected Characters
- [ ] Minimum Length
- [ ] Maximum Length

Example

```
" SP"

"SP "

"SP"
```

---

## Date Quality

Check

- [ ] Earliest Date
- [ ] Latest Date
- [ ] Future Dates
- [ ] Invalid Dates

---

# Phase 4 — Data Quality Rules

## Goal

Determine whether the data can be trusted.

---

## 1. Completeness

Question

Is any required data missing?

Example Rule

```
customer_id cannot be NULL
```

---

## 2. Validity

Question

Are values allowed?

Example Rule

```
customer_state must be one of Brazil's official state codes.
```

---

## 3. Consistency

Question

Are values stored consistently?

Example

```
SP
sp
Sp
```

Rule

```
Always uppercase.
```

---

## 4. Uniqueness

Question

Should duplicate values exist?

Example

```
customer_id must be unique.
```

---

## 5. Accuracy

Question

Does the data reflect reality?

Example

```
ZIP Code should correspond to the customer's city.
```

---

## 6. Timeliness

Question

Is the data current?

Example

```
Order date cannot be in the future.
```

---

# Phase 5 — Relationship Discovery

## Goal

Validate relationships between tables.

Check

- [ ] Primary Key uniqueness
- [ ] Foreign Key integrity
- [ ] Missing Foreign Keys
- [ ] Orphan Records
- [ ] One-to-One Relationship
- [ ] One-to-Many Relationship
- [ ] Many-to-Many Relationship

Example

```
customers.customer_id

↓

orders.customer_id
```

Every customer_id in Orders should exist in Customers.

---

# Phase 6 — Business Validation

## Goal

Ensure data satisfies business requirements.

Example

### customer_state

Allowed

```
SP
RJ
MG
PR
```

Not Allowed

```
123
ABC
??
NULL
```

---

### payment_value

Allowed

```
>= 0
```

Not Allowed

```
-100
```

---

# Phase 7 — Generate Data Profiling Report

## Dataset Summary

| Metric         | Value |
| -------------- | ----: |
| Rows           |       |
| Columns        |       |
| Duplicate Rows |       |
| Memory Usage   |       |

---

## Column Summary

| Column | Type | Null % | Unique | Sample |
| ------ | ---- | ------ | ------ | ------ |

---

## Data Quality Issues

| Severity    | Issue |
| ----------- | ----- |
| 🔴 Critical |       |
| 🟡 Warning  |       |
| 🟢 Good     |       |

---

## Recommendations

Example

- Convert ZIP Code to string
- Trim whitespace
- Validate state codes
- Remove empty strings
- Standardize text format

---

# Data Quality Dimensions

| Dimension    | Question                       |
| ------------ | ------------------------------ |
| Completeness | Is data missing?               |
| Validity     | Are values allowed?            |
| Consistency  | Is the format consistent?      |
| Uniqueness   | Should duplicates exist?       |
| Accuracy     | Does the data reflect reality? |
| Timeliness   | Is the data up-to-date?        |

---

# Data Profiling vs Data Cleaning

| Data Profiling   | Data Cleaning          |
| ---------------- | ---------------------- |
| Analyze data     | Modify data            |
| Read-only        | Changes data           |
| Finds problems   | Fixes problems         |
| Generates report | Produces clean dataset |

---

# Five Questions Every Data Engineer Asks

Whenever you receive a new dataset, ask these questions:

## 1. What is this table?

Business understanding.

---

## 2. What does the structure look like?

Rows, columns, schema, data types.

---

## 3. What is inside the data?

Nulls, unique values, statistics, samples.

---

## 4. Can I trust this data?

Business rules and data quality checks.

---

## 5. How does this table connect to others?

Relationships, foreign keys, and referential integrity.

---

# Recommended Python Project Structure

```
data_profiler/
│
├── profiler.py
├── structure.py
├── content.py
├── quality.py
├── relationship.py
├── report.py
└── utils.py
```

---

# Olist Learning Roadmap

| Step | Dataset                | Focus                        |
| ---- | ---------------------- | ---------------------------- |
| ✅ 1 | customers              | Basic profiling              |
| 2    | orders                 | Date profiling               |
| 3    | order_items            | Composite keys               |
| 4    | products               | Missing values               |
| 5    | sellers                | Geographic validation        |
| 6    | payments               | Numeric validation           |
| 7    | reviews                | Text profiling               |
| 8    | geolocation            | Coordinate quality           |
| 9    | Relationship Profiling | Foreign keys                 |
| 10   | Final Report           | Complete profiling dashboard |

---

# Senior Data Engineer Mindset

Before writing any ETL code, always ask:

> **Can I trust this data?**

If the answer is **No**, investigate first.

Remember:

> **Profile → Understand → Validate → Clean → Load**

Never clean data before understanding it.
