from PIL import Image, ImageDraw
from typing import List, Set, Tuple

from .warehouse import Warehouse


def render(warehouse: Warehouse, path: List[Tuple[int, int]], explored: Set[Tuple[int, int]] , output_path: str = "warehouse_path.png") -> None:
    # Visualize the grid with simple color coding:
    # Walls: black
    # Explored but not on path: light blue
    # Path: green
    # Start A: orange
    # Goal B: red
    cell = 20
    w = warehouse.width
    h = warehouse.height
    img = Image.new("RGB", (w * cell, h * cell), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)

    # draw walls
    for (r, c) in warehouse.walls:
        x0, y0 = c * cell, r * cell
        x1, y1 = x0 + cell, y0 + cell
        draw.rectangle([x0, y0, x1, y1], fill=(0, 0, 0))

    # draw explored states
    for (r, c) in explored:
        if (r, c) in warehouse.walls:
            continue
        if path and (r, c) in path:
            continue
        x0, y0 = c * cell, r * cell
        x1, y1 = x0 + cell, y0 + cell
        draw.rectangle([x0, y0, x1, y1], fill=(173, 216, 230))  # light blue

    # draw path
    for (r, c) in path:
        if (r, c) in warehouse.walls:
            continue
        x0, y0 = c * cell, r * cell
        x1, y1 = x0 + cell, y0 + cell
        draw.rectangle([x0, y0, x1, y1], fill=(0, 128, 0))  # green

    # start and goal colors
    if warehouse.start:
        r, c = warehouse.start
        x0, y0 = c * cell, r * cell
        x1, y1 = x0 + cell, y0 + cell
        draw.rectangle([x0, y0, x1, y1], fill=(255, 165, 0))  # orange
    if warehouse.goal:
        r, c = warehouse.goal
        x0, y0 = c * cell, r * cell
        x1, y1 = x0 + cell, y0 + cell
        draw.rectangle([x0, y0, x1, y1], fill=(255, 0, 0))  # red

    img.save(output_path)
