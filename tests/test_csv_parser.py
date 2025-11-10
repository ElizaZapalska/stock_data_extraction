import csv
import os
import random
import string
import tempfile
from pathlib import Path

import pytest

from stock_data_extraction.company_stock import CompanyStock
from stock_data_extraction.csv_parser import CSVParser


def get_random_string(length: int):
    return "".join(random.choices(string.ascii_letters + string.digits, k=length))


@pytest.fixture
def create_temp_csv():
    def _callback(rows):
        tmp = tempfile.NamedTemporaryFile(
            mode="w", suffix=".csv", newline="", delete=False
        )
        writer = csv.writer(tmp)
        writer.writerows(rows)
        tmp.close()
        return tmp.name

    return _callback


def test_extract_companies_from_csv(create_temp_csv):
    rows = []
    headers = [["company name", "stock code", "timestamp", "value"]]
    companies = [
        CompanyStock(get_random_string(10), get_random_string(4), {"": ""})
        for _ in range(10)
    ]
    companies_rows = [
        [company.company_name, company.stock_code, None, None] for company in companies
    ]

    rows.extend(headers)
    rows.extend(companies_rows)
    csv_file_path = Path(create_temp_csv(rows))

    parser = CSVParser(csv_file_path)
    extracted_companies = parser.extract_companies()
    assert extracted_companies == companies


def test_create_output_csv(create_temp_csv):
    data = [
        {
            "company name": "Company1",
            "stock code": "COM",
            "timestamp": "2025-02-03T01:02:22",
            "value": 21,
        },
        {
            "company name": "Company2",
            "stock code": "COM2",
            "timestamp": "2025-02-03T01:02:22",
            "value": 22,
        },
        {
            "company name": "Company3",
            "stock code": "COM3",
            "timestamp": "2025-02-03T01:02:22",
            "value": 119,
        },
    ]

    parser = CSVParser(Path("csv_output.csv"))
    csv_file_path = parser.create_output_csv(data)
    assert os.path.isfile(csv_file_path)

    with open(csv_file_path) as csv_file:
        lines = csv_file.readlines()
        for line in lines:
            print(line)


def test_extract_companies_missing_fields():
    """Ensure it raises ValueError when required columns are missing."""
    bad_csv = Path(tempfile.NamedTemporaryFile().name)
    with open(bad_csv, "w", newline="") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=["timestamp", "value"])
        writer.writeheader()
        writer.writerow({"timestamp": "2025-11-10", "value": 200})

    parser = CSVParser(bad_csv)

    with pytest.raises(ValueError, match="incorrect fields"):
        parser.extract_companies()
