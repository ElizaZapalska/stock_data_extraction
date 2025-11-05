import argparse
import os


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
    input_csv_path = args.csv
    output_csv_path = "output"


if __name__ == "__main__":
    main()
