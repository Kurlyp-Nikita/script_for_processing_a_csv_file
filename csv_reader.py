import csv
from pathlib import Path


def read_csv_files(files):
    result = []

    for file in files:
        path = Path(file)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file}")

        with path.open(encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                result.append(row)

    return result
