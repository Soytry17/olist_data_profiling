from programs.open_aq_air.src.extract.qa_extractor import QAExtractor
from programs.open_aq_air.src.config import config
from programs.open_aq_air.src.logger import setup_logging


def main():

    extractor = QAExtractor()
    setup_logging()
    for record in extractor.extract(config.API_URL):
        print(len(record))

if __name__ == "__main__":
    main()