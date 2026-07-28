from abc import ABC, abstractmethod
import logging
class BasePipeline(ABC):
    def __init__(self):
        self.logger = logging.getLogger(__name__)

    @abstractmethod
    def run_pipeline(self, extractor, cleaner, loader, url, output_path):
        pass

class QAPipeline(BasePipeline):
    def __init__(self):
        super().__init__()

    def run_pipeline(self, extractor, cleaner, loader, url, output_path):
        self.logger.info("Starting QA Pipeline")
        extracted_data = extractor.extract(url)
        cleaned_data = cleaner.clean_data(extracted_data)
        loader.load(cleaned_data, output_path)
        self.logger.info("QA Pipeline Finished")