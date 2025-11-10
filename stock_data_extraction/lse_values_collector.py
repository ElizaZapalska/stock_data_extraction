import json
from urllib import parse

import requests

from stock_data_extraction.stock_values_collector import StockValuesCollector


class LSEValuesCollector(StockValuesCollector):
    BASE_URL = "https://api.londonstockexchange.com/api/gw/lse/instruments/alldata/"

    def __init__(self):
        super().__init__()

    def get_latest_stock_value(self, stock_code: str):
        try:
            company_attrs = self._get_company_attrs(stock_code)
            timestamp_string = self._get_last_close_date_from_attrs(company_attrs)
            value = self._get_lastprice_from_attrs(company_attrs)
        except ConnectionError as exc:
            # TODO: logging module should be used
            print(f"Cannot get stock value for stock code: {stock_code}. {exc}")
            return {}

        return {timestamp_string: value}

    def _get_company_attrs(self, stock_code):
        response = self._send_request_for_company(stock_code)
        return self._parse_response(response.text)

    @staticmethod
    def _get_lastprice_from_attrs(company_attrs):
        if "lastprice" not in company_attrs:
            raise KeyError("Missing 'lastprice' in response")
        return company_attrs.get("lastprice")

    @staticmethod
    def _get_last_close_date_from_attrs(company_attrs) -> str:
        if "lastclosedate" not in company_attrs:
            raise KeyError("Missing 'lastclosedate' in response")
        return company_attrs.get("lastclosedate")


    def _send_request_for_company(self, stock_code: str) -> requests.Response:
        company_url = parse.urljoin(LSEValuesCollector.BASE_URL, stock_code)
        response = requests.get(company_url)
        if not response.ok:
            raise ConnectionError(
                f"Failed to fetch data for {stock_code}: {response.status_code} {response.text}"
            )
        return response

    @staticmethod
    def _parse_response(response_text):
        try:
            return json.loads(response_text)
        except json.JSONDecodeError:
            raise ValueError(f"Cannot parse response: {response_text}")
