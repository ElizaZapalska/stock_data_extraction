"""
CSV parser utilities for stock data.

This module provides CSVParser, a small helper to read company stock data from a
CSV file into CompanyStock objects and to write a list of dictionaries back to
a CSV.

Expectations:
- Input CSV must contain the headers: "company name", "stock code", "timestamp", "value".
- CSVParser operates on the file path provided at initialization for both reading
  and writing.
"""
import csv
from os import PathLike

from stock_data_extraction.company_stock import CompanyStock


class CSVParser:
    """
    Parse and write stock data CSV files.

    Attributes:
        REQUIRED_FIELDS (list[str]): Required CSV headers.
    """

    REQUIRED_FIELDS = ["company name", "stock code", "timestamp", "value"]

    def __init__(self, csv_file: PathLike) -> None:
        """
        Create a CSVParser bound to a CSV file path.

        Args:
            csv_file (PathLike): Path to the CSV file to read from or write to.
        """
        self._csv_file_path = csv_file

    def extract_companies(self) -> list[CompanyStock]:
        """
        Read the CSV file and extract CompanyStock objects.

        Each row is expected to include the headers defined in REQUIRED_FIELDS.
        The method maps each row into a CompanyStock instance where the stock
        history is a single-entry dict {timestamp: value}.

        Returns:
            list[CompanyStock]: A list of CompanyStock instances created from the CSV rows.

        Raises:
            ValueError: If the CSV is missing any required headers.
            FileNotFoundError / OSError: Propagated from open() if the file cannot be opened.
        """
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
        """
        Write a list of dictionaries to the bound CSV file.

        The function uses the keys of the first dict as CSV headers and writes
        all rows in order.

        Args:
            stock_data (list[dict]): List of rows to write to CSV. Each dict should
                                     have the same keys.

        Returns:
            PathLike: The path to the CSV file that was written.

        Raises:
            ValueError: If stock_data is empty.
            FileNotFoundError / OSError: Propagated from open() if the file cannot be opened.
        """
        if not stock_data:
            raise ValueError("No data provided to create CSV output.")

        fieldnames = stock_data[0].keys()
        with open(self._csv_file_path, "w") as csv_file:
            csv_writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
            csv_writer.writeheader()
            for row in stock_data:
                csv_writer.writerow(row)
        return self._csv_file_path
