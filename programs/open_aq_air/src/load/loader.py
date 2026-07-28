from abc import ABC, abstractmethod
import csv
import logging
from pathlib import Path
class BaseLoader(ABC):
    def __init__(self):
        self.logger = logging.getLogger(__name__)

    @abstractmethod
    def load(self, data, file_path):
        pass

class QALoader(BaseLoader):
    def __init__(self):
        super().__init__()

    def load(self, data, file_path):
        self.logger.info(f"Starting Loading Data to File")
        file_path = Path(file_path)
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_exists = file_path.exists()

        flatted_data = []
        if data:
            for row in data:
                extract_data = {
                    "id": row.get("id"),
                    "name": row.get("name"),
                    "country_name": row.get("country", {}).get("name"),
                    "country_code": row.get("country", {}).get("code"),
                    "latitude": row.get("coordinates", {}).get("latitude"),
                    "longitude": row.get("coordinates", {}).get("longitude"),
                    "timezone": row.get("timezone"),
                    "isMobile": row.get("isMobile"),
                    "isMonitoring": row.get("isMonitor"),
                }
                flatted_data.append(extract_data)
        else:
            self.logger.warning("No data to load")
            return None
    
        try:
            with open(file_path, "w", newline="", encoding="utf-8") as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=flatted_data[0].keys())
                if not file_exists:
                    writer.writeheader()
                writer.writerows(flatted_data)
            self.logger.info(f"Data loaded successfully to {file_path}")
        except FileNotFoundError as e:
            self.logger.error(f"File not found: {file_path}")
        except Exception as e:
            self.logger.error(f"Error occurred while loading data: {e}")