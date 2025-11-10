from abc import ABC, abstractmethod

from stock_data_extraction.company_stock import CompanyStock


class StockValuesCollector(ABC):
    def __init__(self):
        pass

    @abstractmethod
    def get_stock_values_for_company(self, company: CompanyStock):
        pass

    @abstractmethod
    def get_latest_stock_value(self, stock_code: str):
        pass
