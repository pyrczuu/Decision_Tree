from collections import Counter
from Node import Node
from entropy import get_entropy, get_info, get_gain, get_gain_ratio, get_split_info
from load_data import get_value_counts

EPS = 1e-9


def split_by(data: list[list[str]], col: int) -> dict[str, list[list[str]]]:
    groups: dict[str, list[list[str]]] = {}
    for row in data:
        groups.setdefault(row[col], []).append(row)
    return groups


def majority_class(data: list[list[str]]) -> str:
    return Counter(row[-1] for row in data).most_common(1)[0][0]


def best_split(data: list[list[str]], attributes: set[int]) -> tuple[int | None, float]:
    entropy = get_entropy(get_value_counts(data)[-1])
    best_col, best_ratio = None, 0.0
    for col in sorted(attributes):
        gain = get_gain(entropy, get_info(data, col))
        ratio = get_gain_ratio(gain, get_split_info(data, col))
        if ratio > best_ratio + EPS:
            best_col, best_ratio = col, ratio
    return best_col, best_ratio


def build_tree(data: list[list[str]], attributes: set[int]) -> Node:
    col, _ = best_split(data, attributes)
    if col is None:
        return Node(label=majority_class(data))

    node = Node(attribute=col)
    remaining = attributes - {col}
    for value, subset in split_by(data, col).items():
        node.children[value] = build_tree(subset, remaining)
    return node