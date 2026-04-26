import math
from typing import List, Tuple, Set


class Warehouse:
    """Grid-based warehouse model for path planning.

    Layout file conventions (characters):
      '#': wall / shelving unit (impassable)
      'A': start (Charging Station)
      'B': goal (Product Bin)
      ' ' or '.': free aisle (passable)
    Movements: up, down, left, right (no diagonals)
    """

    def __init__(self, filepath: str):
        self.walls: Set[Tuple[int, int]] = set()
        self.start: Tuple[int, int] | None = None
        self.goal: Tuple[int, int] | None = None
        self.height: int = 0
        self.width: int = 0
        self._parse(filepath)

    def _parse(self, filepath: str) -> None:
        with open(filepath, 'r', encoding='utf-8') as f:
            lines = [line.rstrip('\n') for line in f]

        self.height = len(lines)
        self.width = max((len(line) for line in lines), default=0) if lines else 0

        for r, line in enumerate(lines):
            for c, ch in enumerate(line.ljust(self.width)):
                if ch == '#':
                    self.walls.add((r, c))
                elif ch == 'A':
                    self.start = (r, c)
                elif ch == 'B':
                    self.goal = (r, c)
        if self.start is None or self.goal is None:
            raise ValueError("Layout must contain one start 'A' and one goal 'B'.")

    def in_bounds(self, state: Tuple[int, int]) -> bool:
        r, c = state
        return 0 <= r < self.height and 0 <= c < self.width

    def is_passable(self, state: Tuple[int, int]) -> bool:
        return state not in self.walls

    def neighbors(self, state: Tuple[int, int]) -> List[Tuple[int, int]]:
        r, c = state
        candidates = [
            (r - 1, c),  # up
            (r + 1, c),  # down
            (r, c - 1),  # left
            (r, c + 1),  # right
        ]
        result: List[Tuple[int, int]] = []
        for nr, nc in candidates:
            if self.in_bounds((nr, nc)) and self.is_passable((nr, nc)):
                result.append((nr, nc))
        return result
