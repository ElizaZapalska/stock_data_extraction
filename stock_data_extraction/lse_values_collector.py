import json
from urllib import parse

import requests

from stock_data_extraction.company_stock import CompanyStock
from stock_data_extraction.stock_values_collector import StockValuesCollector


class LSEValuesCollector(StockValuesCollector):
    def __init__(self):
        super().__init__()
        self.search_url = (
            "https://api.londonstockexchange.com/api/gw/lse/instruments/alldata/"
        )

    def get_stock_values_for_company(self, company: CompanyStock) -> dict:
        stock_code = company.stock_code
        latest_stock_value = self.get_latest_stock_value(stock_code)
        timestamp = latest_stock_value["timestamp"]
        value = latest_stock_value["value"]
        return {
            "company name": company.company_name,
            "stock code": stock_code,
            "timestamp": timestamp,
            "value": value,
        }

    def get_latest_stock_value(self, stock_code: str):
        company_attrs = self._get_company_attrs(stock_code)
        timestamp_string = self._get_last_close_date_from_attrs(company_attrs)
        value = self._get_lastprice_from_attrs(company_attrs)

        return {"timestamp": timestamp_string, "value": value}

    def _get_company_attrs(self, stock_code):
        response = self._send_request_for_company(stock_code)
        return self._parse_response(response.text)

    def _get_lastprice_from_attrs(self, company_attrs):
        return company_attrs.get("lastprice")

    def _get_last_close_date_from_attrs(self, company_attrs):
        return company_attrs.get("lastclosedate")

    def _send_request_for_company(self, stock_code: str):
        company_url = parse.urljoin(self.search_url, stock_code)
        return requests.get(company_url)

    def _parse_response(self, response_text):
        try:
            return json.loads(response_text)
        except Exception:
            raise ValueError(f"Cannot parse response: {response_text}")
