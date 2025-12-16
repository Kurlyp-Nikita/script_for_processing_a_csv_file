import argparse
from tabulate import tabulate

from csv_reader import read_csv_files
from reports import generate_report


def main():
    parser = argparse.ArgumentParser(description="CSV reports")
    parser.add_argument("--files", nargs="+", required=True)
    parser.add_argument("--report", required=True)

    args = parser.parse_args()

    try:
        rows = read_csv_files(args.files)
        report_data = generate_report(args.report, rows)
    except Exception as e:
        print(f"Error: {e}")
        return

    print(tabulate(report_data, headers=["Position", "Avg performance"]))


if __name__ == "__main__":
    main()
