from src.extract.qa_extractor import QAExtractor
from src.logger import setup_logging
from src.config import config
from src.transform.cleaner import QACleaner
from src.load.loader import QALoader
from src.pipeline import QAPipeline


def main():

    setup_logging()
    extractor = QAExtractor()
    cleaner = QACleaner()
    loader = QALoader()
    pipeline = QAPipeline()
    pipeline.run_pipeline(extractor, cleaner, loader, config.API_URL, config.OUTPUT_PATH)

if __name__ == "__main__":
    main()