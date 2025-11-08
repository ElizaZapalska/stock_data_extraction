import random
from datetime import datetime


class StockValuesCollector:
    def __init__(self):
        pass

    def get_stock_values_for_company(self, company_name: str, stock_code: str):
        stock_attrs = self.get_latest_stock_value(stock_code=stock_code)
        timestamp = stock_attrs["timestamp"]
        value = stock_attrs["value"]
        return {
            "company name": company_name,
            "stock code": stock_code,
            "timestamp": timestamp,
            "value": value,
        }

    def get_latest_stock_value(self, stock_code: str):
        timestamp: datetime = random.choice(
            [datetime(2025, 2, 3, 1, 2, 22), datetime(2025, 2, 5, 4, 1, 22)]
        )
        value = random.randint(1, 1000)
        return {"timestamp": timestamp.isoformat(), "value": value}
