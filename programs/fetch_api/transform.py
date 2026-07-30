from datetime import date
import logging
from abc import ABC, abstractmethod

from pydantic_core import ValidationError
from model.users import User
class BaseTransformer(ABC):
    def __init__(self):
        self.logger = logging.getLogger(f"{self.__module__}.{self.__class__.__name__}")
    @abstractmethod
    def transform(self, data: list[dict]) -> list[dict]:
        pass
    @abstractmethod
    def validate(self, data: list[dict]) -> bool:
        pass

class UserTransformer(BaseTransformer):
    def __init__(self):
        super().__init__()

    def validate(self, data: list[dict]) -> list[dict]:
        # check null values in the data
        valid_data = []
        check_null_pass = []
        check_null_fail = []
        self.logger.info(f"Check null values in {len(data)} records...")
        for record in data:
            try:
                user = User(**record)
                check_null_pass.append(record)
            except ValidationError as e:
                check_null_fail.append(record)
                self.logger.error(f"Validation error for record {record}: {e}")
        self.logger.info(f"Check null values completed. {len(check_null_pass)} records are valid and {len(check_null_fail)} records failed validation.")

        check_dob_pass = []
        check_dob_fail = [] 
        self.logger.info(f"Check date of birth range in {len(check_null_pass)} records...")
        for record in check_null_pass:
            dob = date.fromisoformat(record["dob"].split("T")[0])
            if dob > date.today():
                check_dob_fail.append(record)
                self.logger.warning(f"Validation error for record {record}: Date of birth {dob} is in the future.")
            else:
                check_dob_pass.append(record)
        self.logger.info(f"Check date of birth range completed. {len(check_dob_pass)} records are valid and {len(check_dob_fail)} records failed validation.")

        valid_data = check_dob_pass
        return valid_data


    def transform(self, data:list[dict]) -> list[dict]:
        cleaned_data = []
        self.logger.info(f"Transforming {len(data)} records...")
        for record in data:
            if record is None:
                self.logger.warning(f"Skipping None record: {record}")
                continue
            cleaned_record: dict = {
                "id": record.get("id", "").strip(),
                "name": record.get("name", "").strip().upper(),
                "phone": record.get("phone", "").strip(),
                "dob": record.get("dob", "").strip().split("T")[0],  # Keep only the date part
                "place_of_birth": record.get("place_of_birth", "").strip(),
                "avatar": record.get("avatar", "").strip().lower(),
                "created_at": record.get("createdAt", "").strip(),
            }
            cleaned_data.append(cleaned_record)
        self.logger.info(f"Transformed {len(cleaned_data)} records.")
        return cleaned_data