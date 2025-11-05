import csv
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


def test_(create_temp_csv):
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
