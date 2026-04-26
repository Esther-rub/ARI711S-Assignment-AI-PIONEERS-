import sys
from pathlib import Path

from .warehouse import Warehouse
from .search import solve
from .visualize import render


def main():
    if len(sys.argv) < 3:
        print("Usage: python -m warehouse_nav.cli <layout.txt> --algo greedy|astar")
        sys.exit(2)
    layout_path = Path(sys.argv[1])
    algo = sys.argv[2] if len(sys.argv) > 2 else "greedy"
    if not layout_path.exists():
        print(f"Layout file not found: {layout_path}")
        sys.exit(2)

    wh = Warehouse(str(layout_path))
    path, explored = solve(wh, algorithm=algo)
    render(wh, path, explored, output_path="warehouse_path.png")
    print(f"Path length: {len(path)}; explored: {len(explored)}; output: warehouse_path.png")


if __name__ == "__main__":
    main()
