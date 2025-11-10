from abc import ABC, abstractmethod


class StockValuesCollector(ABC):
    def __init__(self):
        pass

    @abstractmethod
    def get_latest_stock_value(self, stock_code: str):
        pass
