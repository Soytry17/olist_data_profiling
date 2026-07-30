import logging
import pandas as pd


class Utils:

    def __init__(self):
        self.logger = logging.getLogger(__name__)

    def load_csv(self, file_path: str) -> pd.DataFrame:
        df = pd.read_csv(file_path)
        return df

    def show_header(self, title: str):
        border = "=" * 60
        self.logger.info(f"\n{border}\n  {title}\n{border}")

    def show_row(self, label: str, value):
        self.logger.info(f"  {label:<30} {value}")
