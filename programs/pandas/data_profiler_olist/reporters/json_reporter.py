import json
import logging
from pathlib import Path


class JsonReporter:
    """
    Writes a full profiling summary for one table to a fixed JSON file
    inside the output/ directory. Each run overwrites the previous report.
    """

    OUTPUT_DIR = Path("output")

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.OUTPUT_DIR.mkdir(exist_ok=True)

    def write(self, summary: dict, table_name: str) -> Path:
        filename = self.OUTPUT_DIR / f"report_{table_name}.json"

        with open(filename, "w", encoding="utf-8") as f:
            json.dump(summary, f, indent=2, default=str)

        self.logger.info(f"JSON report saved → {filename}")
        return filename
