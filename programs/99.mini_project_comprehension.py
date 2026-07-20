# create pipeline for clean data and load cleaned data into cleaned folder

# 1 read csv file from raw folder

import csv
from datetime import datetime
path: str = "./programs/datasets/raw/students.csv"
path_cleaned: str = "./programs/datasets/cleaned/students_cleaned.csv"

def load_csv(file_path: str):
    total_row = 0
    with open(file_path, 'r', encoding='utf-8') as file:
        csv_reader = csv.reader(file)
        header = next(csv_reader)  # Skip the header row
        yield header  # Yield the header row
        for  row in csv_reader:
            total_row += 1    
            yield row

def clean_data(rows):
    for row in rows:
        yield clean_row(row)

def clean_row(row: list):
    row = [item.strip() for item in row]
    row = [ "Empty" if item == '' else item for item in row]
    if row[2] is not None:
        row[2] = row[2].upper()
    return row

def save_cleaned_data(rows, output_file: str):
    with open(output_file, 'w', newline='', encoding='utf-8') as file:
        csv_writer = csv.writer(file)
        for row in rows:
            csv_writer.writerow(row)

def decorator(func):
    def wrapper(*args, **kwargs):
        start_time = datetime.now()
        duration: float = 0.0
        print("Starting the pipeline...")
        func(*args, **kwargs)
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        print(f"Total rows processed: {total_row}")
        print(f"End time: {end_time}")
        print(f"Duration: {duration} seconds")
        print("end of the pipeline.")
    return wrapper

@decorator
def main():
    rows = load_csv(path)
    cleaned_rows = clean_data(rows)
    save_cleaned_data(cleaned_rows, path_cleaned)
    

if __name__ == "__main__":
    main()