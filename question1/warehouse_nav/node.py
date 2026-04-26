from typing import Any, Optional, Tuple


class Node:
    def __init__(self, state: Tuple[int, int], parent: Optional['Node'] = None, action: Optional[str] = None, g: float = 0.0):
        self.state = state
        self.parent = parent
        self.action = action
        self.g = g  # path cost from start to this node

    def __repr__(self) -> str:
        return f"Node(state={self.state}, g={self.g})"
