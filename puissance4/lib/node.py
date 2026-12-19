from __future__ import annotations

from collections.abc import Hashable
from typing import Generic, TypeVar

NameT = TypeVar('NameT', bound=Hashable)


class Node(Generic[NameT]):
    """
    Tree structure

    Reference: http://stackoverflow.com/questions/3753665/python-tree-structure-and-numerical-codes/3753796#3753796
    """

    def __init__(self, name: NameT, parent: Node[NameT] | None = None) -> None:
        self.name: NameT = name
        self.parent: Node[NameT] | None = parent
        self.children: list[Node[NameT]] = []
        if parent is None:  # root pseudo-node
            self.code: int = 0
        else:  # all normal nodes
            parent.children.append(self)
            self.code = len(parent.children)
