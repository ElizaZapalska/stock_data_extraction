import datetime
import random
from datetime import datetime

from stock_data_extraction.company_stock import CompanyStock
from stock_data_extraction.stock_values_collector import StockValuesCollector


class MockValuesCollector(StockValuesCollector):
    def __init__(self):
        super().__init__()

    def get_latest_stock_value(self, stock_code: str):
        timestamp = random.choice(
            [datetime(2025, 2, 3, 1, 2, 22), datetime(2025, 2, 5, 4, 1, 22)]
        )
        value = random.randint(1, 1000)
        return {timestamp.isoformat(): value}


def test_get_latest_stock_value():
    stock_values_collector = MockValuesCollector()
    stock_code = "COM"
    values = stock_values_collector.get_latest_stock_value(stock_code)
    timestamp = list(values.keys())[0]
    assert datetime.fromisoformat(timestamp)
    assert type(values[timestamp]) == int
