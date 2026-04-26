from question1.warehouse_nav.warehouse import Warehouse
from question1.warehouse_nav.search import solve


def _build_sample_path_layout(tmp_path):
    layout = (
        "A..#..\n"
        "..#..B\n"
        "#####."
    )
    f = tmp_path / "layout.txt"
    f.write_text(layout)
    return str(f)


def test_greedy_small_grid(tmp_path):
    layout_file = _build_sample_path_layout(tmp_path)
    wh = Warehouse(layout_file)
    path, explored = solve(wh, algorithm="greedy")
    assert len(path) > 0

def test_astar_small_grid(tmp_path):
    layout_file = _build_sample_path_layout(tmp_path)
    wh = Warehouse(layout_file)
    path, explored = solve(wh, algorithm="astar")
    assert len(path) > 0
