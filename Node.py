class Node:
    def __init__(self, attribute: int | None = None, label: str | None = None, children: dict[str, "Node"] | None = None):
        self.attribute = attribute
        self.label = label
        self.children = children if children is not None else {}