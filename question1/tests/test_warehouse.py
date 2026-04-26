from pathlib import Path
from warehouse_nav.warehouse import Warehouse

MAZE_DIR = Path(__file__).resolve().parent.parent / "maze"


def test_parse_small_layout():
    wh = Warehouse(str(MAZE_DIR / "warehouse_small.txt"))
    assert wh.start == (1, 1)
    assert wh.goal == (3, 7)
    assert (0, 0) in wh.walls  # top-left corner is a wall
    assert wh.height == 5
    assert wh.width == 10


def test_parse_medium_layout():
    wh = Warehouse(str(MAZE_DIR / "warehouse_medium.txt"))
    assert wh.start is not None
    assert wh.goal is not None
    assert wh.height == 9
    assert wh.width == 16
