import argparse
import os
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
    return parser.parse_args()


def main():
    args = parse_args()
    input_csv_path = args.csv_input
    output_csv_path = "output"
    csv_parser = CSVParser()
    stock_data_collector = LSEValuesCollector()
    companies = csv_parser.extract_companies(input_csv_path)
    all_stock_data = []
    for company in companies:
        print(company)
        stock_value = stock_data_collector.get_stock_values_for_company(*company)
        all_stock_data.append(stock_value)

    csv_parser.create_output_csv(all_stock_data, "new_output")


if __name__ == "__main__":
    main()
