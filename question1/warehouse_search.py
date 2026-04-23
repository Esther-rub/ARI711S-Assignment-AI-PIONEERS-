class Node:
    def __init__(self, state, parent=None, action=None, g=0):
        self.state = state
        self.parent = parent
        self.action = action
        self.g = g 

class Warehouse:
    class Warehouse:
 
        ACTIONS = {
            "forward": (-1,  0),
            "down":    ( 1,  0),
            "left":    ( 0, -1),
            "right":   ( 0,  1),
        }
 
    def __init__(self, filepath: str):
        self.walls:  set[tuple] = set()
        self.start:  tuple | None = None
        self.goal:   tuple | None = None
        self.height: int = 0
        self.width:  int = 0
        self._parse(filepath)