"""
Abstract base for stock values collectors.

This module defines StockValuesCollector, an abstract base class that specifies
the interface for concrete collectors which fetch the latest stock value for a
given instrument code (e.g. from an exchange API).

Contract:
- Concrete subclasses must implement get_latest_stock_value(stock_code: str).
- Implementations are expected to return a mapping with a single entry where
  the key is a timestamp string (ISO 8601 recommended) and the value is the
  reported price (numeric). Implementations may return an empty mapping to
  indicate that the value could not be retrieved.
- Implementations may raise exceptions (ConnectionError, ValueError, KeyError,
  etc.) to signal error conditions; callers should handle these as appropriate.

Example:
    class MyCollector(StockValuesCollector):
        def get_latest_stock_value(self, stock_code: str) -> dict:
            # fetch and return {"2025-11-10T00:00:00Z": 123.45}
            ...
"""
from abc import ABC, abstractmethod


class StockValuesCollector(ABC):
    """Interface for objects that can fetch the latest stock value for a code.

    Subclasses implement get_latest_stock_value to query a data source (HTTP API,
    local cache, etc.) and return the latest observed price keyed by a timestamp.

    Methods:
        get_latest_stock_value(stock_code: str) -> dict:
            Return a single-entry mapping {timestamp: value} or an empty dict if
            no value could be obtained.
    """
    def __init__(self):
        pass

    @abstractmethod
    def get_latest_stock_value(self, stock_code: str):
        """Fetch the latest stock value for the provided stock code.

        Args:
            stock_code (str): Instrument identifier to query.

        Returns:
            dict: Single-entry mapping {timestamp_string: numeric_value} or an
                  empty dict if the value cannot be retrieved.

        Raises:
            Implementations may raise exceptions such as ConnectionError,
            ValueError, or KeyError to indicate different failure modes.
        """
        pass
