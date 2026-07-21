from dataclasses import asdict, dataclass
from abc import ABC, abstractmethod
import csv
from datetime import datetime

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
    def extract (self):
        with open(self.file_path, 'r', encoding='utf-8') as file:
            reader = csv.reader(file)
            next(reader) 
   
            for row in reader:
                yield row

class BaseCleaner(ABC):
    def __init__(self, rows):
        self.rows = rows
            
    @abstractmethod
    def clean(self):
        pass

class CSVCleaner(BaseCleaner):
    
    def is_valid_row(self, row: list[str]) -> bool:
        return len(row) == 5;

    def clean(self):
        for row in self.rows:
            if not self.is_valid_row(row):
                raise ValueError(f"Invalid row: {row}")
            transaction = Transaction(id=int(row[0].strip()), customer_name = row[1].strip(), amount = float(row[2].strip()) if row[2].strip() else 0.0, transaction_type = row[3].strip(), city = row[4].strip())
            yield transaction

class BaseLoader(ABC):
    def __init__(self, rows):
        self.rows = rows

    @abstractmethod
    def save(self, output_file: str):
        pass

class CSVLoader(BaseLoader):
    def save(self, output_file: str):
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
                csv_writer.writerow(
                    transaction.to_csv_row()
                )
                
def decorator(func):
    def wrapper(*args, **kwargs):
        print("Starting the pipeline...")
        start_time = datetime.now()
        print(f"Start time: {start_time}")
        func(*args, **kwargs)
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        print(f"End time: {end_time}")
        print(f"Duration: {duration} seconds")
        print("End of the pipeline.")
    return wrapper


class Pipeline:
    def __init__(
        self,
        extracter: BaseExtracter,
        cleaner_cls: type[BaseCleaner],
        loader_cls: type[BaseLoader],
    ):
        self.extracter = extracter
        self.cleaner_cls = cleaner_cls
        self.loader_cls = loader_cls
    @decorator
    def run(self, output_file: str) -> None:
        rows = self.extracter.extract()
        cleaned = self.cleaner_cls(rows).clean()
        self.loader_cls(cleaned).save(output_file)



def main():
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