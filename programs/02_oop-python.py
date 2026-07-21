from dataclasses import asdict, dataclass
from abc import ABC, abstractmethod
import csv
from datetime import datetime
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




@dataclass
class Transaction:
    id: int
    customer_name: str
    amount: float
    transaction_type: str
    city: str

    def to_csv_row(self):
        return [
            self.id,
            self.customer_name,
            self.amount,
            self.transaction_type,
            self.city
        ]

    def to_csv_row(self):
        return [
            self.id,
            self.customer_name,
            self.amount,
            self.transaction_type,
            self.city
        ]


class BaseExtracter(ABC):
    def __init__(self, file_path: str):
        if not file_path.endswith('.csv'):
            raise ValueError("File must be a CSV file.")
        self.file_path = file_path

    @abstractmethod
    def extract(self):
        pass


class CSVExtracter(BaseExtracter):

    logger = logging.getLogger(__name__)

    def extract (self):
        self.logger.info("Starting extraction...")
        try:
            with open(self.file_path, 'r', encoding='utf-8') as file:
                reader = csv.reader(file)
                next(reader) 
                for row in reader:
                    self.logger.debug(f"Extracting row: transaction_id={row[0]}")
                    yield row
        except FileNotFoundError as e:
            self.logger.error(f"File not found: {self.file_path}")
        self.logger.info("Extraction completed successfully.")

class BaseCleaner(ABC):
    def __init__(self, rows):
        self.rows = rows
            
    @abstractmethod
    def clean(self):
        pass

class CSVCleaner(BaseCleaner):

    logger = logging.getLogger(__name__)
    
    def is_valid_row(self, row: list[str]) -> bool:
        return len(row) == 5;

    def clean(self):
        self.logger.info("Starting cleaning...")
        try:
            for row in self.rows:
                self.logger.debug(f"Cleaning row: {row[0]}")
                if not self.is_valid_row(row):
                    raise ValueError(f"Invalid row: {row}")
                transaction = Transaction(id=int(row[0].strip()), customer_name = row[1].strip(), amount = float(row[2].strip()) if row[2].strip() else 0.0, transaction_type = row[3].strip(), city = row[4].strip())
                yield transaction
        except ValueError as e:
            self.logger.error(f"Error occurred while cleaning data: {e}")
        self.logger.info("Cleaning completed successfully.")

class BaseLoader(ABC):
    def __init__(self, rows):
        self.rows = rows

    @abstractmethod
    def save(self, output_file: str):
        pass

class CSVLoader(BaseLoader):
    logger = logging.getLogger(__name__)
    def save(self, output_file: str):
        self.logger.info("Starting saving...")
        try:
            with open(output_file, 'w', newline='', encoding='utf-8') as file:
                csv_writer = csv.writer(file)

                csv_writer.writerow([
                    "id",
                    "customer_name",
                    "amount",
                    "transaction_type",
                    "city"
                ])

                for transaction in self.rows:
                    self.logger.debug(f"Saving transaction: {transaction.id}")
                    csv_writer.writerow(
                        transaction.to_csv_row()
                    )
               
        except FileNotFoundError as e:
            self.logger.error(f"File not found: {output_file}")
        self.logger.info("Saving completed successfully.")
    
                

class Pipeline:
    logger = logging.getLogger(__name__)
    def __init__(
        self,
        extracter: BaseExtracter,
        cleaner_cls: type[BaseCleaner],
        loader_cls: type[BaseLoader],
    ):
        self.extracter = extracter
        self.cleaner_cls = cleaner_cls
        self.loader_cls = loader_cls

    
    def run(self, output_file: str) -> None:
        try:
            self.logger.info("Starting pipeline...")
            rows = self.extracter.extract()
            cleaned = self.cleaner_cls(rows).clean()
            self.loader_cls(cleaned).save(output_file)
            self.logger.info("Pipeline completed successfully.")
        except Exception as e:
            self.logger.error(f"An error occurred: {e}")



def main():

    setup_loggin()

    dataset_path: str = "./programs/datasets/raw/transactions.csv"
    cleaned_path: str = "./programs/datasets/cleaned/transactions_cleaned.csv"

    pipeline = Pipeline(
        extracter=CSVExtracter(dataset_path),
        cleaner_cls=CSVCleaner,
        loader_cls=CSVLoader,
    )
    pipeline.run(cleaned_path)

if __name__ == "__main__":
    main()