from dataclasses import dataclass


@dataclass
class CompanyStock:
    company_name: str
    stock_code: str
    stock_values: dict
