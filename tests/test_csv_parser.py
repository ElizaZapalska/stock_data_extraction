import csv
import os
import random
import string
import tempfile

import pytest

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
    headers = [["company_name", "stock_code", "timestamp", "value"]]
    companies = [(get_random_string(10), get_random_string(4)) for _ in range(10)]
    companies_rows = [[company[0], company[1], None, None] for company in companies]

    rows.extend(headers)
    rows.extend(companies_rows)
    csv_file_path = create_temp_csv(rows)

    parser = CSVParser()
    extracted_companies = parser.extract_companies(path=csv_file_path)
    assert extracted_companies == companies


def test_create_output_csv(create_temp_csv):
    data = [
        {
            "company_name": "Company1",
            "stock_code": "COM",
            "timestamp": "2025-02-03T01:02:22",
            "value": 21,
        },
        {
            "company_name": "Company2",
            "stock_code": "COM2",
            "timestamp": "2025-02-03T01:02:22",
            "value": 22,
        },
        {
            "company_name": "Company3",
            "stock_code": "COM3",
            "timestamp": "2025-02-03T01:02:22",
            "value": 119,
        },
    ]

    parser = CSVParser()
    csv_file_path = parser.create_output_csv(data, "csv_output.csv")
    assert os.path.isfile(csv_file_path)

    with open(csv_file_path) as csv_file:
        lines = csv_file.readlines()
        for line in lines:
            print(line)
