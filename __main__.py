import argparse
import os
from pathlib import Path

from stock_data_extraction.csv_parser import CSVParser
from stock_data_extraction.lse_values_collector import LSEValuesCollector


def csv_validator(path):
    if os.path.isfile(path):
        return path
    else:
        raise argparse.ArgumentTypeError(f"{path} is not a valid csv path")


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv_input", type=csv_validator)
    parser.add_argument("--csv_output", type=str, default="output.csv")
    return parser.parse_args()


def main():
    args = parse_args()
    input_csv_path = args.csv_input
    output_csv_path = args.csv_output
    input_csv_parser = CSVParser(input_csv_path)
    output_csv_parser = CSVParser(output_csv_path)

    stock_data_collector = LSEValuesCollector()
    companies = input_csv_parser.extract_companies()
    all_stock_data = []
    for company in companies:
        stock_value = stock_data_collector.get_latest_stock_value(company.stock_code)
        company.stock_values = stock_value
        csv_rows = company.to_csv_rows()
        all_stock_data.extend(csv_rows)

    output_csv = output_csv_parser.create_output_csv(all_stock_data)
    print(f"Output csv save to {output_csv} file")


if __name__ == "__main__":
    main()
