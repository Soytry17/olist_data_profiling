import logging
from abc import ABC, abstractmethod
import requests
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

    def extract(self, url):
        try:
            page = 1
            max_page = 10
            self.logger.info(f"Extracting data from {url}")
            headers = {
                "X-API-Key": config.API_KEY 
            }
            while page <= max_page:
                params = {
                    "page": page,
                    "limit": config.API_LIMIT
                }
                response = requests.get(url, headers=headers, params=params, timeout=config.API_TIMEOUT)
                response.raise_for_status()
                data = response.json()
                result = data.get("results", [])
                if not result:
                    break
                self.logger.info(f"Extracted data from page {page}")
                yield result

                page += 1

        except requests.exceptions.RequestException as e:
            self.logger.error(f"Error occurred while extracting from {url}: {e}")
