from stock_data_extraction.lse_values_collector import LSEValuesCollector


def test_get_stock_values():
    stock_values_collector = LSEValuesCollector()
    company_name = "Company1"
    stock_code = "VOD"
    values = stock_values_collector.get_stock_values_for_company(
        company_name=company_name, stock_code=stock_code
    )
    print(values)
    assert company_name == values["company_name"]
    assert stock_code in values["stock_code"]
    assert values["values"]
