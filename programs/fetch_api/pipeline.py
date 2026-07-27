from extract import APIExtractor
from transform import UserTransformer
from load import CSVLoader
from logger import logging
class Pipeline:
    def __init__(self, api_extractor: APIExtractor, transformer: UserTransformer, loader: CSVLoader):
        self.api_extractor = api_extractor
        self.transformer = transformer
        self.loader = loader
        self.logger =  logging.getLogger(f"{self.__class__.__name__}.{self.__class__.__module__}")

    def run_pipeline(self):
        try:
            self.logger.info("Starting the ETL pipeline...")
            raw_data = self.api_extractor.extract()
            validated_data = self.transformer.validate(raw_data)
            transformed_data = self.transformer.transform(validated_data)
            self.loader.load(transformed_data, "programs/fetch_api/datas/cleaned/users_ready.csv")
            self.logger.info("ETL pipeline completed successfully.")
        except Exception as e:
            self.logger.error(f"An error occurred during the ETL pipeline: {e}")
            raise
