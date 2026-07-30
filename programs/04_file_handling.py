import csv
import json
import logging

class Extractor:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.raw_data = []
        self.keyfields = []

    def extract_csv(self, file_path):
        try:
            self.logger.info(f"Extracting data from CSV file: {file_path}")
            with open(file_path, mode='r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                return list(reader)
        except FileNotFoundError as e:
            self.logger.error(f"Error occurred while extracting CSV: {e}")

    def extract_json(self, file_path):
        try:
            self.logger.info(f"Extracting data from JSON file: {file_path}")
            with open(file_path, mode='r', encoding='utf-8') as file:
                data = json.load(file)
                return data
        except FileNotFoundError as e:
            self.logger.error(f"Error occurred while extracting JSON: {e}")

    def extract_jsonL(self, file_path):
        data = []
        try:
            self.logger.info(f"Extracting data from JSONL file: {file_path}")
            with open(file_path, mode='r', encoding='utf-8') as file:
                jsonl_data = list(file)
                for line in jsonl_data:
                    item = json.loads(line)
                    data.append(item)
            return data
        except FileNotFoundError as e:
            self.logger.error(f"Error occurred while extracting JSONL: {e}")
    

def main():
    file_path = 'programs/datasets/raw/patients.csv'  # Update with your CSV file path
    json_path = 'programs/datasets/raw/patients.json'  # Update with your JSON file path
    jsonL_path = 'programs/datasets/raw/patients.jsonl'  # Update with your JSONL file path
    extractor = Extractor()
    raw = []
    csv_data =  extractor.extract_csv(file_path)
    json_data =  extractor.extract_json(json_path)
    josnL_data = extractor.extract_jsonL(jsonL_path)
    raw.extend(csv_data)
    raw.extend(json_data)
    raw.extend(josnL_data)

if __name__ == "__main__":
    main()