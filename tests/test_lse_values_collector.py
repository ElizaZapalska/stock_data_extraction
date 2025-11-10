from stock_data_extraction.lse_values_collector import LSEValuesCollector


def test_get_latest_stock_values():
    stock_values_collector = LSEValuesCollector()
    stock_code = "VOD"

    stock_values = stock_values_collector.get_latest_stock_value(stock_code)
    assert stock_values
