from pathlib import Path
from warehouse_nav.warehouse import Warehouse
from warehouse_nav.search import solve

MAZE_DIR = Path(__file__).resolve().parent.parent / "maze"


def test_greedy_small():
    wh = Warehouse(str(MAZE_DIR / "warehouse_small.txt"))
    path, explored = solve(wh, algorithm="greedy")
    assert len(path) > 0
    assert path[0] == wh.start
    assert path[-1] == wh.goal


def test_astar_small():
    wh = Warehouse(str(MAZE_DIR / "warehouse_small.txt"))
    path, explored = solve(wh, algorithm="astar")
    assert len(path) > 0
    assert path[0] == wh.start
    assert path[-1] == wh.goal


def test_astar_optimal_vs_greedy():
    """A* should find a path no longer than greedy on the same layout."""
    wh = Warehouse(str(MAZE_DIR / "warehouse_hard.txt"))
    greedy_path, _ = solve(wh, algorithm="greedy")
    astar_path, _ = solve(wh, algorithm="astar")
    assert len(astar_path) <= len(greedy_path)


def test_hard_layout_solvable():
    wh = Warehouse(str(MAZE_DIR / "warehouse_hard.txt"))
    path, explored = solve(wh, algorithm="astar")
    assert len(path) > 0
    assert path[-1] == wh.goal
