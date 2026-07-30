import json
import logging
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

OUTPUT_JSON  = Path("output") / "summary_report.json"
OUTPUT_EXCEL = Path("output") / "summary_report.xlsx"

_HEADERS = [
    "Table", "Overall", "Rows", "Columns",
    "Null %", "Quality Score %", "Checks Passed", "Checks Failed",
    "FK Relationships", "FK Issues",
]

_HEADER_FILL = PatternFill("solid", fgColor="1E3A5F")
_PASS_FILL   = PatternFill("solid", fgColor="D1FAE5")
_FAIL_FILL   = PatternFill("solid", fgColor="FEE2E2")
_ALT_FILL    = PatternFill("solid", fgColor="F8FAFC")

_TITLE_FONT  = Font(name="Calibri", bold=True, color="FFFFFF", size=11)
_BODY_FONT   = Font(name="Calibri", size=10)
_BOLD_FONT   = Font(name="Calibri", bold=True, size=10)

_THIN   = Side(style="thin", color="E2E8F0")
_BORDER = Border(left=_THIN, right=_THIN, top=_THIN, bottom=_THIN)
_CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
_LEFT   = Alignment(horizontal="left",   vertical="center", wrap_text=True)


class SummaryReporter:
    """
    Builds summary_report.json and summary_report.xlsx — one row per table.
    Call append() after each table is profiled, then finalise() at the end.
    """

    def __init__(self):
        self.logger  = logging.getLogger(__name__)
        self._tables = []
        Path("output").mkdir(exist_ok=True)

    def append(self, summary: dict):
        structure    = summary.get("structure", {})
        quality      = summary.get("quality", {})
        relationship = summary.get("relationship", {})

        rels      = relationship.get("relationships", [])
        fk_issues = [r for r in rels if r.get("status") in ("FAIL", "WARN")]
        failed    = quality.get("failed", 0)
        overall   = "PASS" if failed == 0 and not fk_issues else "FAIL"

        self._tables.append({
            "table":         summary.get("table_name", ""),
            "overall":       overall,
            "rows":          structure.get("n_rows"),
            "columns":       structure.get("n_cols"),
            "null_pct":      structure.get("overall_null_pct"),
            "quality_score": quality.get("score", 0),
            "checks_passed": quality.get("passed"),
            "checks_failed": failed,
            "fk_total":      len(rels),
            "fk_issues":     len(fk_issues),
        })

    def finalise(self):
        total  = len(self._tables)
        passed = sum(1 for t in self._tables if t["overall"] == "PASS")

        report = {
            "overall_status": "PASS" if passed == total else "FAIL",
            "tables_total":   total,
            "tables_passed":  passed,
            "tables_failed":  total - passed,
            "tables":         self._tables,
        }

        self._write_json(report)
        self._write_excel(report)

    # ── JSON ──────────────────────────────────────────────────────────────────

    def _write_json(self, report: dict):
        with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2, default=str)
        self.logger.info(f"Summary JSON  saved → {OUTPUT_JSON}")

    # ── Excel ─────────────────────────────────────────────────────────────────

    def _write_excel(self, report: dict):
        wb = Workbook()
        ws = wb.active
        ws.title = "Summary"

        n = len(_HEADERS)

        # Title row
        ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=n)
        overall = report["overall_status"]
        title   = f"Data Profiler — Quality Summary  |  Overall: {overall}"
        c = ws.cell(row=1, column=1, value=title)
        c.font      = Font(name="Calibri", bold=True, size=13, color="FFFFFF")
        c.fill      = PatternFill("solid", fgColor="0F172A")
        c.alignment = _CENTER
        ws.row_dimensions[1].height = 28

        # Stats row
        ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=n)
        stats = (
            f"Tables: {report['tables_total']}  |  "
            f"Passed: {report['tables_passed']}  |  "
            f"Failed: {report['tables_failed']}"
        )
        c = ws.cell(row=2, column=1, value=stats)
        c.font      = _BOLD_FONT
        c.fill      = _PASS_FILL if report["tables_failed"] == 0 else _FAIL_FILL
        c.alignment = _CENTER
        ws.row_dimensions[2].height = 18

        # Header row
        for ci, h in enumerate(_HEADERS, 1):
            c = ws.cell(row=3, column=ci, value=h)
            c.font      = _TITLE_FONT
            c.fill      = _HEADER_FILL
            c.border    = _BORDER
            c.alignment = _CENTER
        ws.row_dimensions[3].height = 20

        # Data rows
        for i, t in enumerate(report["tables"], 4):
            is_fail = t["overall"] == "FAIL"
            fill    = _FAIL_FILL if is_fail else (_ALT_FILL if i % 2 == 0 else PatternFill())
            values  = [
                t["table"], t["overall"], t["rows"], t["columns"],
                t["null_pct"], t["quality_score"], t["checks_passed"],
                t["checks_failed"], t["fk_total"], t["fk_issues"],
            ]
            for ci, val in enumerate(values, 1):
                c = ws.cell(row=i, column=ci, value=val)
                c.font      = _BOLD_FONT if ci == 2 else _BODY_FONT
                c.fill      = fill
                c.border    = _BORDER
                c.alignment = _LEFT if ci == 1 else _CENTER

        # Auto-fit columns
        for col_cells in ws.columns:
            length = max(
                len(str(c.value)) if c.value is not None else 0
                for c in col_cells
            )
            ws.column_dimensions[
                get_column_letter(col_cells[0].column)
            ].width = min(max(length + 3, 14), 45)

        wb.save(OUTPUT_EXCEL)
        self.logger.info(f"Summary Excel saved → {OUTPUT_EXCEL}")
