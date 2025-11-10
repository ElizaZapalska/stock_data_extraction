from dataclasses import dataclass


@dataclass
class CompanyStock:
    """Represents company stock."""

    company_name: str
    stock_code: str
    stock_values: dict
