from pathlib import Path

from Node import Node
from load_data import load_data
from tree import build_tree


def predict(node: Node, row: list[str]) -> str:
    while node.label is None:
        node = node.children[row[node.attribute]]
    return node.label


def print_tree(node, indent=0):
    pad = "  " * indent
    if node.label is not None:
        print(f"{pad}-> {node.label}")
        return
    for value, child in node.children.items():
        print(f"{pad}a{node.attribute + 1} = {value}")
        print_tree(child, indent + 1)


def main():
    path = Path("data/gielda.txt")
    data = load_data(path)
    tree = build_tree(data, set(range(len(data[0]) - 1)))

    print_tree(tree)

    assert all(predict(tree, row) == row[-1] for row in data)


if __name__ == "__main__":
    main()