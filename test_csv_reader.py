import tempfile
from csv_reader import read_csv_files


def test_read_csv_files():
    content = "name,position,performance\nAlex,Backend,4.8\n"

    with tempfile.NamedTemporaryFile(mode="w+", delete=False) as f:
        f.write(content)
        f.flush()

        rows = read_csv_files([f.name])

    assert rows[0]["name"] == "Alex"
