import pandas as pd
from utils import Utils
from profilers.base_profiler import BaseProfiler


class StructureProfiler(BaseProfiler):
    def __init__(self):
        super().__init__()
        self.utils = Utils()

    def run(self, df: pd.DataFrame, table_name: str, nullable: list = None) -> dict:
        self.logger.info(f"Running structure profiler for table: {table_name}")
        self.utils.show_header(f"LAYER 1 — STRUCTURE  |  table: {table_name}")

        nullable = nullable or []
        n_rows, n_cols = df.shape

        self.utils.show_row("Total rows",    n_rows)
        self.utils.show_row("Total columns", n_cols)
        self.utils.show_row("Total cells",   n_rows * n_cols)

        total_nulls      = int(df.isnull().sum().sum())
        overall_null_pct = round(total_nulls / (n_rows * n_cols) * 100, 2)
        self.utils.show_row("Total nulls (all columns)", f"{total_nulls}  ({overall_null_pct}%)")

        columns = []
        self.logger.info(f"  {'COLUMN':<25} {'DTYPE':<12} {'NULLS':<14} {'UNIQUE':<12}")

        for col in df.columns:
            dtype      = str(df[col].dtype)
            null_count = int(df[col].isnull().sum())
            null_pct   = round(null_count / n_rows * 100, 1)
            unique     = int(df[col].nunique(dropna=True))

            if col in nullable:
                flag = "expected null"
            elif null_pct > 20:
                flag = "HIGH NULL"
            elif null_pct > 0:
                flag = "has nulls"
            else:
                flag = ""

            self.logger.info(
                f"  {col:<25} {dtype:<12} {null_count} ({null_pct}%){'':6} {unique}"
                + (f"  [{flag}]" if flag else "")
            )

            columns.append({
                "name":       col,
                "dtype":      dtype,
                "null_count": null_count,
                "null_pct":   null_pct,
                "unique":     unique,
                "flag":       flag,
            })

        return {
            "table_name":       table_name,
            "n_rows":           n_rows,
            "n_cols":           n_cols,
            "total_cells":      n_rows * n_cols,
            "total_nulls":      total_nulls,
            "overall_null_pct": overall_null_pct,
            "columns":          columns,
        }
