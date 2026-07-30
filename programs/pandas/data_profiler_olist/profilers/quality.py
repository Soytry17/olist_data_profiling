"""
profilers/quality.py
---------------------
LAYER 3 — Quality / Business Rule Checks

Questions it answers:
  - Is the primary key unique? (no duplicates)
  - Are enum columns using only allowed values?
  - Are numeric columns non-negative?
  - Are date columns not in the future?
  - Are required columns free of nulls?
  - Does the table meet the minimum row count?

Each check is logged as PASS or FAIL with a count of bad rows.
"""

import pandas as pd
from utils import Utils
from profilers.base_profiler import BaseProfiler


class QualityProfiler(BaseProfiler):
    def __init__(self):
        super().__init__()
        self.utils = Utils()

    # ── Individual checks ─────────────────────────────────────────────────────

    def _check_row_count(self, df: pd.DataFrame, min_count: int) -> dict:
        actual = len(df)
        passed = actual >= min_count
        detail = f"{actual} rows (min required: {min_count})"
        status = "PASS" if passed else "FAIL"
        self.utils.show_row(f"minimum row count  [{status}]", detail)
        return {"check": "row_count", "status": status, "detail": detail}

    def _check_unique(self, df: pd.DataFrame, col: str) -> dict:
        dupes  = int(df[col].duplicated().sum())
        passed = dupes == 0
        detail = "no duplicates" if passed else f"{dupes} duplicate rows found"
        status = "PASS" if passed else "FAIL"
        self.utils.show_row(f"[{col}] unique  [{status}]", detail)
        return {"check": "unique", "column": col, "status": status, "detail": detail}

    def _check_composite_key(self, df: pd.DataFrame, cols: list) -> dict:
        key_label = " + ".join(cols)
        dupes     = int(df.duplicated(subset=cols).sum())
        passed    = dupes == 0
        detail    = "no duplicates" if passed else f"{dupes} duplicate rows found"
        status    = "PASS" if passed else "FAIL"
        self.utils.show_row(f"[{key_label}] composite key  [{status}]", detail)
        return {"check": "composite_key", "column": key_label, "status": status, "detail": detail}

    def _check_not_null(self, df: pd.DataFrame, col: str) -> dict:
        nulls  = int(df[col].isnull().sum())
        passed = nulls == 0
        detail = "no nulls" if passed else f"{nulls} null values found"
        status = "PASS" if passed else "FAIL"
        self.utils.show_row(f"[{col}] no nulls  [{status}]", detail)
        return {"check": "not_null", "column": col, "status": status, "detail": detail}

    def _check_not_negative(self, df: pd.DataFrame, col: str) -> dict:
        negs   = int((pd.to_numeric(df[col], errors="coerce") < 0).sum())
        passed = negs == 0
        detail = "no negatives" if passed else f"{negs} negative values found"
        status = "PASS" if passed else "FAIL"
        self.utils.show_row(f"[{col}] no negatives  [{status}]", detail)
        return {"check": "not_negative", "column": col, "status": status, "detail": detail}

    def _check_not_future(self, df: pd.DataFrame, col: str) -> dict:
        parsed = pd.to_datetime(df[col], errors="coerce")
        future = int((parsed > pd.Timestamp.now()).sum())
        passed = future == 0
        detail = "no future dates" if passed else f"{future} future dates found"
        status = "PASS" if passed else "FAIL"
        self.utils.show_row(f"[{col}] no future dates  [{status}]", detail)
        return {"check": "not_future", "column": col, "status": status, "detail": detail}

    def _check_allowed_values(self, df: pd.DataFrame, col: str, allowed: list) -> dict:
        invalid_mask = ~df[col].isin(allowed) & df[col].notna()
        bad_count    = int(invalid_mask.sum())
        bad_values   = df.loc[invalid_mask, col].unique().tolist()
        passed       = bad_count == 0
        detail       = "all values valid" if passed else f"{bad_count} invalid → {bad_values}"
        status       = "PASS" if passed else "FAIL"
        self.utils.show_row(f"[{col}] allowed values  [{status}]", detail)
        return {"check": "allowed_values", "column": col, "status": status, "detail": detail}

    # ── Main runner ────────────────────────────────────────────────────────────

    def run(self, df: pd.DataFrame, table_name: str, rules: dict) -> dict:
        self.logger.info(f"Running quality profiler for table: {table_name}")
        self.utils.show_header(f"LAYER 3 — QUALITY  |  table: {table_name}")

        checks = []

        checks.append(self._check_row_count(df, rules.get("row_count_min", 0)))

        pk = rules.get("primary_key")
        if pk and pk in df.columns:
            checks.append(self._check_unique(df, pk))

        ck = rules.get("composite_key", [])
        if ck and all(c in df.columns for c in ck):
            checks.append(self._check_composite_key(df, ck))

        for col in rules.get("not_null", []):
            if col in df.columns:
                checks.append(self._check_not_null(df, col))

        for col in rules.get("not_negative", []):
            if col in df.columns:
                checks.append(self._check_not_negative(df, col))

        for col in rules.get("not_future", []):
            if col in df.columns:
                checks.append(self._check_not_future(df, col))

        for col, allowed in rules.get("allowed_values", {}).items():
            if col in df.columns:
                checks.append(self._check_allowed_values(df, col, allowed))

        passed = sum(1 for c in checks if c["status"] == "PASS")
        failed = sum(1 for c in checks if c["status"] == "FAIL")
        total  = passed + failed
        score  = round(passed / total * 100, 1) if total > 0 else 0.0

        self.logger.info(f"\n  Score: {passed}/{total} checks passed  →  {score}%\n")

        return {
            "table_name": table_name,
            "passed":     passed,
            "failed":     failed,
            "total":      total,
            "score":      score,
            "checks":     checks,
        }
