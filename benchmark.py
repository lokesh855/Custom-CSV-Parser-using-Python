import csv
import timeit
from custom_csv import CustomCSVReader, CustomCSVWriter


def generate_data(rows=10000, cols=5):
    """Generate synthetic CSV data."""
    return [
        [f'value_{i}_{j}, "test"' for j in range(cols)]
        for i in range(rows)
    ]


def write_csv_std(path, data):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(data)


def write_csv_custom(path, data):
    writer = CustomCSVWriter(path)
    writer.write_all(data)


def read_csv_std(path):
    with open(path, newline="", encoding="utf-8") as f:
        for _ in csv.reader(f):
            pass


def read_csv_custom(path):
    with CustomCSVReader(path) as reader:
        for _ in reader:
            pass


if __name__ == "__main__":
    data = generate_data()
    write_csv_std("test.csv", data)

    runs = 5

    std_read_time = timeit.timeit(
        lambda: read_csv_std("test.csv"),
        number=runs
    ) / runs

    custom_read_time = timeit.timeit(
        lambda: read_csv_custom("test.csv"),
        number=runs
    ) / runs

    std_write_time = timeit.timeit(
        lambda: write_csv_std("std_out.csv", data),
        number=runs
    ) / runs

    custom_write_time = timeit.timeit(
        lambda: write_csv_custom("custom_out.csv", data),
        number=runs
    ) / runs

    print(f"Average Read Time (csv): {std_read_time:.4f}s")
    print(f"Average Read Time (custom): {custom_read_time:.4f}s")
    print(f"Average Write Time (csv): {std_write_time:.4f}s")
    print(f"Average Write Time (custom): {custom_write_time:.4f}s")
