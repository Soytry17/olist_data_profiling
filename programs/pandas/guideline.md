# Article Notes — "What is Data Profiling: Examples, Techniques, & Steps" (Airbyte)

Source: <https://airbyte.com/data-engineering-resources/data-profiling> (July 20, 2025)
Companion to [`LESSON.md`](LESSON.md) — that file teaches you _how_ to profile with Pandas.
This file captures _what the industry says about it_ and _what you should actually learn from it_.

---

## 1. The one-sentence version

## Data profiling is the systematic examination of a dataset's **structure**, **content**, and **relationships** to decide whether it is fit for use — and modern practice moves it from a one-off pre-check into a continuous, automated part of the pipeline itself.

## 2. Key points from the article

### The definition worth memorizing

Profiling has three analytical dimensions. The article calls them "types of discovery," and this is the same 3-category framing already used in `LESSON.md`:
| Type | What it inspects | Concrete example |
|---|---|---|
| **Structure discovery** | Schema, data types, primary/foreign keys, schema evolution | Does `Students.StudentID` stay unique across academic terms? |
| **Content discovery** | Individual values: nulls, formats, outliers, corruption | Is a missing `GPA` a legitimate null or a failed data collection? |
| **Relationship discovery** | Dependencies between columns, tables, and systems | Do enrollment records in `Courses` respect prerequisite business rules? |

### The four techniques

- **Column profiling** — one column at a time: type consistency, distinct counts, null %, distribution
- **Cross-column profiling** — dependencies _within_ a table: key analysis (which column is truly unique), functional dependencies between attributes
- **Pattern profiling** — recurring formats and deviations from them; the go-to for emails, phone numbers, postal codes
- **Distribution profiling** — frequency, mean/standard deviation, outliers; also how you detect **data drift over time**

### The 7-step process

1. **Define objectives and scope** — which datasets, which quality metrics, how deep
2. **Select tools** — Great Expectations (Python), Talend (enterprise governance), Airbyte (profiling attached to movement)
3. **Connect to sources** — secure access, permissions for metadata + sampling, documented and reproducible
4. **Structural analysis** — schema, types, keys, schema-evolution anomalies
5. **Content quality checks** — nulls, duplicates, formats, completeness ratios, distributions
6. **Relationships and dependencies** — referential integrity, embedded business rules, lineage
7. **Document findings** — quality report with issues ranked by severity + business impact, and a **baseline** for ongoing monitoring
   Step 7 is the one juniors skip. A profiling run that produces no written baseline can't detect regression next month.

### Profiling vs. cleansing vs. mining

These three get conflated in interviews. The distinction is sequential:
| | Data profiling | Data cleansing | Data mining |
|---|---|---|---|
| **Purpose** | Understand and measure quality | Fix the issues profiling found | Extract patterns and insight |
| **Output** | Metrics, issue list, baseline | A corrected dataset | Models, trends, predictions |
| **Typical tools** | Great Expectations, Deequ, Talend, IBM InfoSphere | Pandas, OpenRefine, Trifacta | Spark MLlib, scikit-learn, TensorFlow |
Related: **data analysis** answers business questions; **data profiling** decides whether the data deserves to be analyzed at all.

### Modern best practices (the part that actually changes how you work)

- **Strategic scoping** — do not profile everything. Tier your assets by business criticality; revenue-critical and compliance-sensitive tables get frequent deep profiling, low-value tables get light checks. Profiling budget is finite.
- **Automation-driven** — Great Expectations and Deequ for continuous monitoring instead of manual notebook runs; ML/NLP is extending profiling into unstructured text.
- **Collaborative governance** — embed quality tests into the transformation pipeline with dbt. Generic tests cover `unique`/`not_null`; singular tests express business-specific rules in SQL. Domain experts define the rules, engineers implement them.
- **Continuous improvement loop** — baseline, compare against history to detect drift, alert on threshold breach, refine the rules.

### Where the industry is heading

- **AI/ML integration** — learned anomaly detection beats static rules on subtle issues; generative AI now writes validation rules from plain-English descriptions
- **Real-time streaming profiling** — statistics and anomaly detection on data in motion (Kafka), including stateful checks across event sequences
- **Privacy-preserving profiling** — federated profiling (compute local summaries, combine results, never move raw data) and differential privacy (inject noise, keep statistical validity)
- **Edge-based profiling** — validate at the point of collection so bad IoT data never reaches the warehouse

### How profiling fits ETL

Traditional view: profiling is a preprocessing step before transformation. Modern view (the article calls it **ELTT — Extract, Load, Transform, Trust**): profiling is embedded throughout the pipeline, so quality is monitored continuously rather than audited periodically.

### Vendor angle (read with a grain of salt)

The last third is an Airbyte pitch: 600+ connectors, CDC-driven schema-evolution tracking that auto-updates profiling rules, column-level metrics (null ratios, distributions, pattern compliance) captured during ingestion and landed in Snowflake/BigQuery for SQL-based analysis, plus unified lineage so an anomaly can be traced back to its source.
The genuinely useful idea underneath the marketing: **schema drift breaks profiling rules**, so your validation logic needs to evolve with the source, and **lineage is what turns "there's a problem" into "here's where it started."**

---

## 3. What you should learn from this as a data engineer

### Mindset shifts

1. **Profiling is a gate, not a report.** Its purpose is a decision: load, reject, quarantine, or transform. If a profiling run doesn't change a pipeline's behavior, it was a notebook exercise.
2. **Every finding must become a permanent rule.** You profile once manually; the rule you derive runs forever. Exploratory finding → codified expectation → automated test → alert.
3. **Quality has an owner and a severity.** Rank issues by business impact, not by how interesting they are technically. A 0.1% null rate in `payment_amount` outranks a 40% null rate in a column nobody queries.
4. **Prioritize ruthlessly.** Tiering datasets by criticality is a senior-level instinct that the article makes explicit.
5. **Baselines are the whole point of documentation.** Drift detection is impossible without a recorded "normal."

### Concrete skills to build, in order

| Priority    | Skill                                                                 | Why                                                                  | Where in your plan            |
| ----------- | --------------------------------------------------------------------- | -------------------------------------------------------------------- | ----------------------------- |
| 🔴 Core     | Manual profiling in Pandas (the 10 cases)                             | You must be able to do it without a tool before you trust one        | `LESSON.md` + Week 2 Day 6    |
| 🔴 Core     | Pandera / Great Expectations schema contracts                         | Turns findings into enforced rules — the profiling→production bridge | Week 2 Day 6                  |
| 🔴 Core     | dbt tests (`unique`, `not_null`, `relationships`, singular SQL tests) | Where profiling actually lives in modern warehouses                  | Week 3 Day 6, Week 7 Day 4    |
| 🔴 Core     | Quality-gate placement in ETL (fail, skip, or quarantine)             | The ELTT "Trust" layer, implemented                                  | Week 3 Day 7                  |
| 🔴 Core     | Writing a quality report with severity + baseline metrics             | The deliverable that makes profiling visible to the business         | Week 2 mini project           |
| 🟡 Exposure | Deequ / Spark-scale profiling                                         | Same ideas, distributed; know it exists                              | Week 6                        |
| 🟡 Exposure | Streaming profiling concepts (Kafka, stateful checks)                 | Interview topic more than a day-one task                             | Week 4 Day 5 (CDC)            |
| 🟡 Exposure | Schema-drift handling and lineage                                     | Explains _why_ pipelines break, not just _that_ they broke           | Week 4 Day 5, Week 7 dbt docs |
| 🟡 Exposure | Privacy-preserving and edge profiling                                 | Awareness only; specialist territory                                 | Reading, not exercises        |

### How this maps onto your existing roadmap

You already have the right slots for this in [`../tracker/python-de-roadmap.md`](../tracker/python-de-roadmap.md):

- **Week 2 · Day 6 (Pandera + profiling)** and the **Olist Data Profiler** mini project — the article's steps 4–7. Your DoD already requires null %, row counts, cardinality, an HTML report, and 3+ documented issues. Add one thing: a **baseline metrics file** you can re-compare against later, since that's the step the article stresses and your DoD doesn't cover yet.
- **Week 3 · Day 7 (idempotency + DQ checks)** — this is your quality gate. Decide explicitly per rule: hard fail, log-and-skip, or quarantine table.
- **Week 7 · Day 4 (dbt schema tests)** — profiling as governance, executed inside the transformation layer. Generic tests for structure, singular tests for business rules.
- **`components/profiler.py`** in your reusable-components tracker — build it around the three discovery types rather than as an ad-hoc script, so it transfers to both capstones.

### Interview answers this article gives you

- _"What is data profiling?"_ → structure, content, relationship discovery; the goal is fitness-for-use, and the output is a decision plus a baseline.
- _"Is profiling part of ETL?"_ → traditionally preprocessing, now embedded throughout (ELTT); quality validation runs continuously, not once.
- _"Profiling vs. cleansing vs. analysis?"_ → measure, then fix, then interpret.
- _"How would you profile a new source?"_ → walk the 7 steps, and mention that you'd scope by business criticality first rather than profiling everything.

---

## 4. Practical next step

The highest-value thing you can add to what you already built: extend `data-profiling-lesson` with a **rules artifact**. After running the 10 cases on `messy_orders.csv`, write out the findings as a machine-checkable contract (a Pandera schema, or a small YAML of expectations) and a baseline stats file. That single addition turns the lesson from "profiling exercise" into the profiling-to-production loop the article is really about.
