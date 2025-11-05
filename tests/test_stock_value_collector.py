import datetime

from stock_data_extraction.stock_values_collector import StockValuesCollector


def test_get_stock_values():
    stock_values_collector = StockValuesCollector()
    company_name = "Company1"
    stock_code = "COM"
    values = stock_values_collector.get_stock_values_for_company(
        company_name=company_name, stock_code=stock_code
    )
    assert company_name == values["company_name"]
    assert stock_code in values["stock_code"]
    assert values["values"]


def test_get_latest_stock_value():
    stock_values_collector = StockValuesCollector()
    stock_code = "COM"
    value = stock_values_collector.get_latest_stock_value(stock_code)
    assert value, "No stock value."
    keys = list(value.keys())
    assert datetime.datetime.fromisoformat(keys[0]), f"{keys[0]} is not a valid date"
