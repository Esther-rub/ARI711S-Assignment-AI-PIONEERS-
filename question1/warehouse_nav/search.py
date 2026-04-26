import math
import itertools
import heapq
from typing import List, Tuple, Set

from .warehouse import Warehouse
from .node import Node


def _heuristic(a: Tuple[int, int], b: Tuple[int, int]) -> float:
    # Euclidean distance
    return math.hypot(a[0] - b[0], a[1] - b[1])


def reconstruct_path(node: Node) -> List[Tuple[int, int]]:
    path: List[Tuple[int, int]] = []
    cur = node
    while cur is not None:
        path.append(cur.state)
        cur = cur.parent
    path.reverse()
    return path


def solve(warehouse: Warehouse, algorithm: str = "greedy") -> (List[Tuple[int, int]], Set[Tuple[int, int]]):
    if algorithm not in {"greedy", "astar"}:
        raise ValueError("algorithm must be 'greedy' or 'astar'")

    start = warehouse.start
    goal = warehouse.goal
    if start is None or goal is None:
        raise ValueError("Warehouse must have start and goal defined.")

    # Frontier as a priority queue: (priority, count, node)
    frontier: List[Tuple[float, int, Node]] = []
    counter = itertools.count()

    start_node = Node(state=start, parent=None, g=0.0)
    start_priority = 0.0 if algorithm == "greedy" else _heuristic(start, goal)
    heapq.heappush(frontier, (start_priority, next(counter), start_node))
    explored: Set[Tuple[int, int]] = set()

    while frontier:
        priority, _, current = heapq.heappop(frontier)
        if current.state == goal:
            return reconstruct_path(current), explored
        if current.state in explored:
            continue
        explored.add(current.state)

        for nb in warehouse.neighbors(current.state):
            if nb in explored:
                continue
            g = current.g + 1.0  # uniform cost per move
            child = Node(state=nb, parent=current, g=g)
            h = _heuristic(nb, goal)
            if algorithm == "greedy":
                prio = h
            else:  # astar
                prio = g + h
            heapq.heappush(frontier, (prio, next(counter), child))

    # No path found
    return [], explored
