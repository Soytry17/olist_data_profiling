import logging
from abc import ABC, abstractmethod
class BaseExtractor(ABC):
    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)
    @abstractmethod
    def extract(self):
        pass

class CSVExtractor(BaseExtractor):
    def extract(self):
        self.logger.info("Starting CSV extraction...")
        # Implement CSV extraction logic here
        self.logger.info("CSV extraction completed.")
    