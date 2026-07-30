import logging
from abc import ABC, abstractmethod
from src.model.location import Location
from pydantic import ValidationError
class BaseCleaner(ABC):
    def __init__(self):
        self.logger = logging.getLogger(__name__)
    @abstractmethod
    def clean_data(self, data):
        pass

class QACleaner(BaseCleaner):   
    def __init__(self):
        super().__init__()

    def clean_data(self, data):
        list_validated_records = []
        list_failed_validation_records = []
        list_cleaned_data = []
        self.logger.info("Validating data") 
        for row in data:
            try:
                validated_record = Location(**row)
                list_validated_records.append(validated_record)
            except ValidationError as e:
                self.logger.error(f"Validation error for record {row}: {e}")
                list_failed_validation_records.append({
                    "row": row,
                    "error": e
                })
        self.logger.info(f"Validated Finish | Record Success {len(list_validated_records)} | Record Failed {len(list_failed_validation_records)}")
        self.logger.info("Cleaning data")

        for row in list_validated_records:
            cleaned_data = {
                "id": row.id,
                "name": row.name.strip(),
                "country": {
                    "code": row.country.code.strip(),
                    "name": row.country.name.strip()
                },
                "coordinates": {
                    "latitude": row.coordinates.latitude if row.coordinates else None,
                    "longitude": row.coordinates.longitude if row.coordinates else None
                } if row.coordinates else None,
                "timezone": row.timezone.strip() if row.timezone else None,
                "isMobile": row.isMobile,
                "isMonitor": row.isMonitor
            }
            list_cleaned_data.append(cleaned_data)
        self.logger.info(f"Cleaning Data Finish")
        list_validated_records.clear()
        list_failed_validation_records.clear()
        for row in list_cleaned_data:
            try:
                validated_record = Location(**row)
                list_validated_records.append(validated_record)
            except ValidationError as e:
                self.logger.error(f"Validation error for record {row}: {e}")
                list_failed_validation_records.append({
                    "row": row,
                    "error": e
                })
        self.logger.info(f"Validated Finish | Record Success {len(list_validated_records)} | Record Failed {len(list_failed_validation_records)}")

        return list_cleaned_data
