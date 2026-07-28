from src.extract.qa_extractor import QAExtractor
from src.logger import setup_logging
from src.config import config
from src.transform.cleaner import QACleaner
from src.load.loader import QALoader
from src.pipeline import QAPipeline


def main():

    setup_logging()
   
    pipeline = QAPipeline(
        extractor=QAExtractor(),
        cleaner=QACleaner(),
        loader=QALoader()
    )
    pipeline.run_pipeline(
        config.API_URL,
        config.OUTPUT_PATH
    )
    
if __name__ == "__main__":
    main()