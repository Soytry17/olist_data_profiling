"""
profilers/relationship.py
--------------------------
LAYER 4 — Relationship Profiling

Questions it answers:
  - For a FK column: what % of values exist in the reference table?
  - Are there orphan records (FK values with no match in the ref table)?

Join rate thresholds:
  >= 95%  → PASS
  >= 80%  → WARN
  <  80%  → FAIL
"""

import pandas as pd
from utils import Utils
from profilers.base_profiler import BaseProfiler


class RelationshipProfiler(BaseProfiler):
    def __init__(self):
        super().__init__()
        self.utils = Utils()

    def _check_fk(
        self,
        df: pd.DataFrame,
        fk_col: str,
        ref_df: pd.DataFrame,
        ref_col: str,
        table_name: str,
        ref_table: str,
    ) -> dict:
        ref_values = set(ref_df[ref_col].dropna().unique())
        non_null   = int(df[fk_col].notna().sum())
        matched    = int(df[fk_col].isin(ref_values).sum())
        orphans    = non_null - matched
        join_rate  = round(matched / non_null * 100, 1) if non_null > 0 else 0.0

        orphan_vals = (
            df.loc[~df[fk_col].isin(ref_values) & df[fk_col].notna(), fk_col]
            .unique()[:5]
            .tolist()
        )

        if join_rate >= 95:
            status = "PASS"
        elif join_rate >= 80:
            status = "WARN"
        else:
            status = "FAIL"

        self.logger.info(f"\n  Checking: {table_name}.{fk_col} → {ref_table}.{ref_col}")
        self.utils.show_row(f"[{fk_col}] join rate  [{status}]", f"{join_rate}%")
        self.utils.show_row(f"[{fk_col}] matched rows",          matched)
        self.utils.show_row(f"[{fk_col}] orphan rows",           orphans)
        if orphan_vals:
            self.utils.show_row(f"[{fk_col}] orphan samples", orphan_vals)

        return {
            "fk_col":       fk_col,
            "ref_table":    ref_table,
            "ref_col":      ref_col,
            "join_rate":    join_rate,
            "matched":      matched,
            "orphans":      orphans,
            "orphan_vals":  orphan_vals,
            "status":       status,
        }

    def run(
        self,
        df: pd.DataFrame,
        table_name: str,
        relationships: list,
        all_dataframes: dict,
    ) -> dict:
        self.logger.info(f"Running relationship profiler for table: {table_name}")
        self.utils.show_header(f"LAYER 4 — RELATIONSHIPS  |  table: {table_name}")

        results = []

        if not relationships:
            self.logger.info("  No relationships defined for this table.")
            return {"table_name": table_name, "relationships": results}

        for rel in relationships:
            fk_col    = rel["fk_col"]
            ref_table = rel["ref_table"]
            ref_col   = rel["ref_col"]

            if fk_col not in df.columns:
                self.logger.warning(f"  [SKIP] Column '{fk_col}' not found in DataFrame")
                continue

            if ref_table not in all_dataframes:
                self.logger.warning(f"  [SKIP] Reference table '{ref_table}' not loaded")
                continue

            result = self._check_fk(
                df, fk_col, all_dataframes[ref_table], ref_col, table_name, ref_table
            )
            results.append(result)

        return {"table_name": table_name, "relationships": results}
