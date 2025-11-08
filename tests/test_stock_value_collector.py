import datetime

from stock_data_extraction.stock_values_collector import StockValuesCollector


def test_get_stock_values():
    stock_values_collector = StockValuesCollector()
    company_name = "Company1"
    stock_code = "COM"
    values = stock_values_collector.get_stock_values_for_company(
        company_name=company_name, stock_code=stock_code
    )
    assert company_name == values["company name"]
    assert stock_code in values["stock code"]
    assert values["value"]


def test_get_latest_stock_value():
    stock_values_collector = StockValuesCollector()
    stock_code = "COM"
    stock_attrs = stock_values_collector.get_latest_stock_value(stock_code)
    value = stock_attrs["value"]
    timestamp = stock_attrs["timestamp"]
    assert value, "No stock value."
    assert datetime.datetime.fromisoformat(
        timestamp
    ), f"{timestamp} is not a valid date"
