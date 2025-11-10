from dataclasses import dataclass


@dataclass
class CompanyStock:
    """Represents company stock."""

    company_name: str
    stock_code: str
    stock_values: dict

    def to_csv_rows(self) -> list[dict[str, str | float]]:
        """Convert stock_values into a list of CSV rows."""
        if not self.stock_values:
            return [
                {
                    "company name": self.company_name,
                    "stock code": self.stock_code,
                    "timestamp": None,
                    "value": None,
                }
            ]
        return [
            {
                "company name": self.company_name,
                "stock code": self.stock_code,
                "timestamp": timestamp,
                "value": value,
            }
            for timestamp, value in self.stock_values.items()
        ]
