import logging
import requests
from tenacity import before_sleep_log, retry, stop_after_attempt, wait_exponential
from abc import ABC, abstractmethod
logger = logging.getLogger(__name__)
class BaseExtractor(ABC):
    def __init__(self):
        self.logger = logging.getLogger(f"{self.__class__.__module__}.{self.__class__.__name__}")
    @abstractmethod
    def extract(self):
        pass

class APIExtractor(BaseExtractor):
    def __init__(self, api_url):
        super().__init__()
        self.api_url = api_url
    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10), before_sleep=before_sleep_log(logger, logging.warning))
    def extract(self) -> list[dict]:
        try:
            self.logger.info(f"Starting data extraction from API: {self.api_url}")
            response = requests.get(self.api_url)
            response.raise_for_status()  # Raise an exception for HTTP errors
            data = response.json()
            if data:
                self.logger.info(f"Successfully extracted {len(data)} records from API: {self.api_url}")
            return data
        except Exception as e:
            self.logger.error(f"Error occurred while extracting data from API: {self.api_url} - {str(e)}")
            return []