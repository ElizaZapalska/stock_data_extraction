import json
from urllib import parse

import requests

from stock_data_extraction.stock_values_collector import StockValuesCollector


class LSEValuesCollector(StockValuesCollector):
    def __init__(self):
        super().__init__()
        self.search_url = (
            "https://api.londonstockexchange.com/api/gw/lse/instruments/alldata/"
        )

    def get_stock_values_for_company(self, company_name: str, stock_code: str) -> dict:
        latest_stock_value = self.get_latest_stock_value(stock_code)
        return {
            "company_name": company_name,
            "stock_code": stock_code,
            "values": latest_stock_value,
        }

    def get_latest_stock_value(self, stock_code: str):
        response = self._send_request_for_company(stock_code)
        company_attrs = self._parse_response(response.text)

        value = company_attrs.get("lastprice")
        if not value:
            raise ValueError(f"Cannot get last_price from {company_attrs}")

        timestamp_string = company_attrs.get("lastclosedate")
        if not timestamp_string:
            raise ValueError(f"Cannot get date from {company_attrs}")

        return {timestamp_string: value}

    def _send_request_for_company(self, stock_code: str):
        company_url = parse.urljoin(self.search_url, stock_code)
        return requests.get(company_url)

    def _parse_response(self, response_text):
        try:
            return json.loads(response_text)
        except Exception:
            raise ValueError(f"Cannot parse response: {response_text}")
