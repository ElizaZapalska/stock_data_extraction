import csv
from os import PathLike

from stock_data_extraction.company_stock import CompanyStock


class CSVParser:
    REQUIRED_FIELDS = ["company name", "stock code", "timestamp", "value"]

    def __init__(self, csv_file: PathLike) -> None:
        self._csv_file_path = csv_file

    def extract_companies(self) -> list[CompanyStock]:
        companies = []
        with open(self._csv_file_path) as csv_file:
            csv_reader = csv.DictReader(csv_file)
            headers = csv_reader.fieldnames

            missing = [field for field in self.REQUIRED_FIELDS if field not in headers]
            if missing:
                raise ValueError(f"The provided csv has an incorrect fields: {missing}")

            for row in csv_reader:
                company_name = row["company name"]
                stock_code = row["stock code"]
                timestamp = row["timestamp"]
                value = row["value"]

                company = CompanyStock(company_name, stock_code, {timestamp: value})
                companies.append(company)

        return companies

    def create_output_csv(self, stock_data: list[dict]) -> PathLike:
        if not stock_data:
            raise ValueError("No data provided to create CSV output.")

        fieldnames = stock_data[0].keys()
        with open(self._csv_file_path, "w") as csv_file:
            csv_writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
            csv_writer.writeheader()
            for row in stock_data:
                csv_writer.writerow(row)
        return self._csv_file_path
