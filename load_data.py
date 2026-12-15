import csv
from collections import defaultdict
from pathlib import Path


def load_data(path: Path) -> list[list[str]]:
    with open(path, 'r') as f:
        return [
            [value.strip() for value in row]
            for row in csv.reader(f)
            if row
        ]


def count_of_unique_values(data: list[list[str]]) -> list[int]:
    num_cols = len(data[0])
    values = [set() for _ in range(num_cols)]
    for row in data:
        for j, value in enumerate(row):
            values[j].add(value)
    return [len(s) for s in values]


def get_value_counts(data: list[list[str]]) -> list[dict[str, int]]:
    num_cols = len(data[0])
    values = [defaultdict(int) for _ in range(num_cols)]
    for row in data:
        for j, value in enumerate(row):
            values[j][value] += 1
    return values
