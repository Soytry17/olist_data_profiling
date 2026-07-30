import logging
from pathlib import Path

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)
LOG_FILE = LOG_DIR / "data_pipeline.log"
def setup_logging():
    # formatter message
    formatter = logging.Formatter("%(asctime)s | %(levelname)-8s | %(name)s | %(message)s")
    # define file handler
    file_handler = logging.FileHandler(LOG_FILE, encoding='utf-8')
    file_handler.setFormatter(formatter)
    # define console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    # set manager for logging
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)  # accept level equal or higher than INFO
    if logger.handlers:
        return logger
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    return logger
