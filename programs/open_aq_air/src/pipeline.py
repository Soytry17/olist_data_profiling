import logging
class QAPipeline():
    def __init__(self, extractor, cleaner, loader):
        self.extractor = extractor
        self.cleaner = cleaner
        self.loader = loader
        self.logger = logging.getLogger(__name__)

    def run_pipeline(self,url, output_path):
        self.logger.info("Starting QA Pipeline")

        data = list(self.extractor.extract(url))

        cleaned_data = self.cleaner.clean_data(data)
        
        self.loader.load(cleaned_data, output_path)

        self.logger.info("QA Pipeline Finished")