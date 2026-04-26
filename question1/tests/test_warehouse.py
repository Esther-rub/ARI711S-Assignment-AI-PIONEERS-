import os
from question1.warehouse_nav.warehouse import Warehouse


def test_parse_basic_layout():
    # Create a tiny layout in memory-like fashion using a temporary file
    layout = """A . B\n# # .\n. . ."""
    path = 'tests_tmp_layout.txt'
    with open(path, 'w', encoding='utf-8') as f:
        f.write(layout)
    wh = Warehouse(path)
    assert wh.start == (0, 0)
    assert wh.goal == (0, 2)
    os.remove(path)
