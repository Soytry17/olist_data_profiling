"""
profilers/content.py
---------------------
LAYER 2 — Content Profiling

Questions it answers:
  - For number columns : what is the min, max, mean, median, negatives, zeros?
  - For text columns   : what are the top 5 most common values?
  - For date columns   : what is the earliest and latest date, any future dates?
"""

import pandas as pd
from utils import Utils
from profilers.base_profiler import BaseProfiler


def _is_date_column(col_name: str) -> bool:
    name = col_name.lower()
    return any(word in name for word in ["date", "_at", "time"])


class ContentProfiler(BaseProfiler):
    def __init__(self):
        super().__init__()
        self.utils = Utils()

    def _profile_numeric(self, col: str, series: pd.Series) -> dict:
        clean     = series.dropna()
        neg_count = int((clean < 0).sum())
        result = {
            "type":      "numeric",
            "min":       round(float(clean.min()), 4) if len(clean) else None,
            "max":       round(float(clean.max()), 4) if len(clean) else None,
            "mean":      round(float(clean.mean()), 4) if len(clean) else None,
            "median":    round(float(clean.median()), 4) if len(clean) else None,
            "negatives": neg_count,
            "zeros":     int((clean == 0).sum()),
        }
        self.logger.info(f"\n  [{col}]  numeric")
        self.utils.show_row("  min",       result["min"])
        self.utils.show_row("  max",       result["max"])
        self.utils.show_row("  mean",      result["mean"])
        self.utils.show_row("  median",    result["median"])
        self.utils.show_row("  negatives", neg_count)
        self.utils.show_row("  zeros",     result["zeros"])
        return result

    def _profile_text(self, col: str, series: pd.Series) -> dict:
        top = series.value_counts(dropna=False).head(5)
        top_values = [
            {"value": str(v) if pd.notna(v) else "(null)", "count": int(c)}
            for v, c in top.items()
        ]
        self.logger.info(f"\n  [{col}]  text")
        for item in top_values:
            self.logger.info(f"    {item['value']:<25} {item['count']} rows")
        return {"type": "text", "top_values": top_values}

    def _profile_date(self, col: str, series: pd.Series) -> dict:
        parsed = pd.to_datetime(series, errors="coerce")
        future = int((parsed > pd.Timestamp.now()).sum())
        earliest = str(parsed.min().date()) if pd.notna(parsed.min()) else "N/A"
        latest   = str(parsed.max().date()) if pd.notna(parsed.max()) else "N/A"
        result = {
            "type":     "date",
            "earliest": earliest,
            "latest":   latest,
            "future":   future,
        }
        self.logger.info(f"\n  [{col}]  date")
        self.utils.show_row("  earliest",     earliest)
        self.utils.show_row("  latest",       latest)
        self.utils.show_row("  future dates", future)
        return result

    def run(self, df: pd.DataFrame, table_name: str) -> dict:
        self.logger.info(f"Running content profiler for table: {table_name}")
        self.utils.show_header(f"LAYER 2 — CONTENT  |  table: {table_name}")

        columns = {}
        for col in df.columns:
            series = df[col]
            if _is_date_column(col):
                columns[col] = self._profile_date(col, series)
            elif pd.api.types.is_numeric_dtype(series):
                columns[col] = self._profile_numeric(col, series)
            else:
                columns[col] = self._profile_text(col, series)

        return {"table_name": table_name, "columns": columns}
