import math

from load_data import get_value_counts


def get_entropy(counts: dict[str, int]) -> float:
    total = sum(counts.values())
    return -sum((c / total) * math.log2(c / total) for c in counts.values())


def get_info(data: list[list[str]], col: int) -> float:
    total = len(data)
    result = 0.0
    for value in set(row[col] for row in data):
        subset = [row for row in data if row[col] == value]
        class_counts = get_value_counts(subset)[-1]
        result += len(subset) / total * get_entropy(class_counts)
    return result


def get_gain(entropy: float, info: float) -> float:
    return entropy - info


def get_split_info(data: list[list[str]], col: int) -> float:
    return get_entropy(get_value_counts(data)[col])


def get_gain_ratio(gain: float, split_info: float) -> float:
    if split_info == 0:   
        return 0.0
    return gain / split_info
