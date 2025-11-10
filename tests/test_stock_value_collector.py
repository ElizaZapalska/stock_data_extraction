import datetime
import random
from datetime import datetime

from stock_data_extraction.company_stock import CompanyStock
from stock_data_extraction.stock_values_collector import StockValuesCollector


class MockValuesCollector(StockValuesCollector):
    def __init__(self):
        super().__init__()

    def get_stock_values_for_company(self, company: CompanyStock):
        stock_code = company.stock_code
        stock_attrs = self.get_latest_stock_value(stock_code=stock_code)
        timestamp = stock_attrs["timestamp"]
        value = stock_attrs["value"]
        return {
            "company name": company.company_name,
            "stock code": stock_code,
            "timestamp": timestamp,
            "value": value,
        }

    def get_latest_stock_value(self, stock_code: str):
        timestamp = random.choice(
            [datetime(2025, 2, 3, 1, 2, 22), datetime(2025, 2, 5, 4, 1, 22)]
        )
        value = random.randint(1, 1000)
        return {"timestamp": timestamp.isoformat(), "value": value}


def test_get_stock_values():
    stock_values_collector = MockValuesCollector()
    company_name = "Company1"
    stock_code = "COM"
    company = CompanyStock(
        company_name=company_name, stock_code=stock_code, stock_values={}
    )
    values = stock_values_collector.get_stock_values_for_company(company)
    assert company_name == values["company name"]
    assert stock_code in values["stock code"]
    assert values["value"]


def test_get_latest_stock_value():
    stock_values_collector = MockValuesCollector()
    stock_code = "COM"
    stock_attrs = stock_values_collector.get_latest_stock_value(stock_code)
    value = stock_attrs["value"]
    timestamp = stock_attrs["timestamp"]
    assert value, "No stock value."
    assert datetime.fromisoformat(timestamp), f"{timestamp} is not a valid date"
