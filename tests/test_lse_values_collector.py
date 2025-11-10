from stock_data_extraction.company_stock import CompanyStock
from stock_data_extraction.lse_values_collector import LSEValuesCollector


def test_get_stock_values():
    stock_values_collector = LSEValuesCollector()
    company_name = "Company1"
    stock_code = "VOD"
    stock_values = {"2025-11-07": 20}

    company = CompanyStock(company_name, stock_code, stock_values)
    values = stock_values_collector.get_stock_values_for_company(company)
    assert company_name == values["company name"]
    assert stock_code in values["stock code"]
    assert values["value"]
