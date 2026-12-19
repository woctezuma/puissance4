from __future__ import annotations

from collections.abc import Hashable


class Node:
    """
    Tree structure

    Reference: http://stackoverflow.com/questions/3753665/python-tree-structure-and-numerical-codes/3753796#3753796
    """

    def __init__(self, name: Hashable, parent: Node | None = None) -> None:
        self.name: Hashable = name
        self.parent: Node | None = parent
        self.children: list[Node] = []
        if parent is None:  # root pseudo-node
            self.code: int = 0
        else:  # all normal nodes
            self.parent.children.append(self)
            self.code = len(self.parent.children)
