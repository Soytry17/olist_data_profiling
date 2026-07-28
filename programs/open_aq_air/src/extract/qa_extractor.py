import logging
from abc import ABC, abstractmethod
import requests
from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    before_sleep_log
)

from ..config import config
class BaseExtractor(ABC):
    def __init__(self):
        self.logger = logging.getLogger(__name__)

    @abstractmethod
    def extract(self, url):
        pass


class QAExtractor(BaseExtractor):
    def __init__(self):
        super().__init__()

    @retry(stop=stop_after_attempt  (config.API_MAX_RETRIES), wait=wait_exponential(multiplier=1, min=1, max=10), before_sleep=before_sleep_log(logging.getLogger(__name__), logging.WARNING))
    def fetch_data(self, url, page):
        headers = {
            "X-API-Key": config.API_KEY 
        }
        params = {
            "page": page,
            "limit": config.API_LIMIT
        }
        try:
            response = requests.get(url, headers=headers, params=params, timeout=config.API_TIMEOUT)
            response.raise_for_status()
            return response.json().get("results", [])
        except requests.exceptions.RequestException as e:
            self.logger.error(f"Error occurred while fetching data from {url} on page {page}: {e}")
            return []

    def extract(self, url):
        try:
            page = 1
            max_page = config.MAX_PAGES
            self.logger.info(f"Extracting data from {url}")

            while page <= max_page:             
                result = self.fetch_data(url, page)
                if not result:
                    break
                self.logger.info(f"Extracted data from page {page}")

                needed_data = []
                for record in result:
                    needed_record: dict = {
                    "id": record.get("id"),
                    "name": record.get("name"),
                    "country": record.get("country"),
                    "coordinates": record.get("coordinates"),
                    "timezone": record.get("timezone"),
                    "isMobile": record.get("isMobile"),
                    "isMonitor": record.get("isMonitor")
                    }
                    needed_data.append(needed_record)
                for item in needed_data:
                    yield item
                page += 1
            

        except requests.exceptions.RequestException as e:
            self.logger.error(f"Error occurred while extracting from {url}: {e}")
