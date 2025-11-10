"""
Helpers to collect latest stock values from the London Stock Exchange (LSE) API.

This module provides LSEValuesCollector, a concrete StockValuesCollector that
queries the LSE public API for instrument data and extracts the latest close
date and last price for a given stock code.

Usage:
    collector = LSEValuesCollector()
    latest = collector.get_latest_stock_value("VOD")  # -> {"2025-11-10T00:00:00Z": 120.5}

Notes:
- Network errors surface as ConnectionError from requests; this class converts
  non-OK HTTP responses into ConnectionError and raises ValueError for invalid JSON.
"""
import json
from urllib import parse

import requests

from stock_data_extraction.stock_values_collector import StockValuesCollector


class LSEValuesCollector(StockValuesCollector):
    """
    Collector that fetches latest instrument data from the London Stock Exchange API.

    The collector hits the API endpoint defined by BASE_URL combined with a stock
    code, parses the JSON response and returns the most recent close timestamp and
    last price as a single-entry mapping {timestamp: value}.
    """
    BASE_URL = "https://api.londonstockexchange.com/api/gw/lse/instruments/alldata/"

    def __init__(self):
        super().__init__()

    def get_latest_stock_value(self, stock_code: str):
        """
        Retrieve the latest stock value for a given stock code.

        Steps:
        - Request company attributes from the LSE API.
        - Extract the last close date and last price from the returned attributes.
        - Return a single-entry dict mapping timestamp -> value.

        Args:
            stock_code (str): LSE instrument code to query.

        Returns:
            dict: Single-entry mapping {timestamp_string: value}. Returns an empty
                  dict if a ConnectionError occurs while fetching data.

        Raises:
            KeyError: If required keys ('lastclosedate' or 'lastprice') are missing
                      in the API response.
            ValueError: If the API response cannot be parsed as JSON.
            ConnectionError: If an HTTP error occurs when contacting the API.
        """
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
        """
        Fetch and parse company attributes for the given stock code.

        Args:
            stock_code (str): Instrument code to query.

        Returns:
            dict: Parsed JSON attributes returned by the LSE API.

        Raises:
            ConnectionError: If the HTTP request fails or returns a non-OK status.
            ValueError: If the response body is not valid JSON.
        """
        response = self._send_request_for_company(stock_code)
        return self._parse_response(response.text)

    @staticmethod
    def _get_lastprice_from_attrs(company_attrs) -> str | None:
        """
        Extract the 'lastprice' value from company attributes.

        Args:
            company_attrs (dict): Parsed JSON attributes.

        Returns:
            The value associated with 'lastprice'.

        Raises:
            KeyError: If 'lastprice' is not present in company_attrs.
        """
        if "lastprice" not in company_attrs:
            raise KeyError("Missing 'lastprice' in response")
        return company_attrs.get("lastprice")

    @staticmethod
    def _get_last_close_date_from_attrs(company_attrs) ->  str | None:
        """
        Extract the last close date string from company attributes.

        Args:
            company_attrs (dict): Parsed JSON attributes.

        Returns:
            str: The last close date string as provided by the API.

        Raises:
            KeyError: If 'lastclosedate' is not present in company_attrs.
        """
        if "lastclosedate" not in company_attrs:
            raise KeyError("Missing 'lastclosedate' in response")
        return company_attrs.get("lastclosedate")


    def _send_request_for_company(self, stock_code: str) -> requests.Response:
        """
        Send an HTTP GET to the LSE API for the given stock code.

        Args:
            stock_code (str): Instrument code appended to the BASE_URL.

        Returns:
            requests.Response: The HTTP response object.

        Raises:
            ConnectionError: If the response status is not OK (response.ok is False).
        """
        company_url = parse.urljoin(LSEValuesCollector.BASE_URL, stock_code)
        response = requests.get(company_url)
        if not response.ok:
            raise ConnectionError(
                f"Failed to fetch data for {stock_code}: {response.status_code} {response.text}"
            )
        return response

    @staticmethod
    def _parse_response(response_text):
        """
        Parse a JSON response text into a Python object.

        Args:
            response_text (str): The raw JSON string returned by the API.

        Returns:
            dict: Parsed JSON object.

        Raises:
            ValueError: If the response_text is not valid JSON.
        """
        try:
            return json.loads(response_text)
        except json.JSONDecodeError:
            raise ValueError(f"Cannot parse response: {response_text}")
