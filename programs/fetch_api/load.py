import logging
import csv
from abc import ABC, abstractmethod
class BaseLoader(ABC):
    def __init__(self):
        self.logger = logging.getLogger(f"{self.__class__.__module__}.{self.__class__.__name__}")
    @abstractmethod
    def load(self, data: list[dict], file_path: str):
        pass

class CSVLoader(BaseLoader):
    def __init__(self):
        super().__init__()

    def load(self, data: list[dict], file_path: str):
        try:
            with open(file_path, 'w',newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=data[0].keys())
                writer.writeheader()
                writer.writerows(data)
            self.logger.info(f"Successfully loaded {len(data)} records into CSV file: {file_path}")
        except Exception as e:
            self.logger.error(f"Error occurred while loading data into CSV file: {file_path} - {str(e)}")

