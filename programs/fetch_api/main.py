from logger import setup_logging
from pipeline import Pipeline
from extract import APIExtractor
from transform import UserTransformer
from load import CSVLoader
from router import get_users_url
import logging
def main():
    setup_logging()

    try:
        pipeline = Pipeline(
            api_extractor=APIExtractor(get_users_url()),
            transformer=UserTransformer(),
            loader=CSVLoader(),
        )
        pipeline.run_pipeline()

    except Exception:
        logging.getLogger(__name__).exception(
            "Application terminated unexpectedly."
        )
        raise

if __name__ == "__main__":
    main()