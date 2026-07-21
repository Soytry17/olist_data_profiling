import logging
from pathlib import Path


LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "etl.log"

def setup_loggin():
    
    #  formatter massage
    formattter = logging.Formatter( "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s")

    # define file
    file_handler = logging.FileHandler(LOG_FILE, encoding='utf-8')
    # Aplly format
    file_handler.setFormatter(formattter)

    #  console handler
    console_handler = logging.StreamHandler()
    # apply format
    console_handler.setFormatter(formattter)

    #  set manager for logging
    logger = logging.getLogger()

    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO) # accept level equal or higher than INFO

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)