import csv
import os


class CSVParser:
    def __init__(self):
        pass

    def extract_companies(self, path):
        companies = []
        with open(path) as csv_file:
            csv_reader = csv.DictReader(csv_file)
            headers = csv_reader.fieldnames
            if not "company name" or not "stock code" in headers:
                raise ValueError(f"The provided csv has an incorrect fields: {headers}")

            for row in csv_reader:
                company_name = row["company name"]
                stock_code = row["stock code"]
                companies.append((company_name, stock_code))

        return companies

    def create_output_csv(self, data, file_name):
        fieldnames = ["company name", "stock code", "timestamp", "value"]
        with open(file_name, "w") as csv_file:
            csv_writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
            csv_writer.writeheader()
            for row in data:
                csv_writer.writerow(row)
        return file_name
