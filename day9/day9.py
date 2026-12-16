from dataclasses import dataclass
from typing import Literal

from aoc26 import utils


Position = Literal["above", "below", "right", "left"]

@dataclass
class Neighbor:
    val: str
    position: Position



class Grid:
    def __init__(self):
        self.grid = utils.read_grid("day9input.txt")
        self.height = len(self.grid)
        self.width = len(self.grid[0])

        # pieces that connect back toward the current cell, by neighbor position
        self.connections: dict[Position, set[str]] = {
            "above": {'7', '|', 'F'},
            "below": {'|', 'J', 'L'},
            "left": {'F', '-', 'L'},
            "right": {'J', '-', '7'},
        }

    def get_neighbors(self, r, c):
        neighbors = []
        if r-1<0:
            neighbors.append(Neighbor('#', "above"))
        if c-1<0:
            neighbors.append(Neighbor('#', "left"))
        if r+1>self.height:
            neighbors.append(Neighbor)
        if r != 0: #top row
            neighbors.append(Neighbor(self.grid[r-1][c], "above"))
        if c != 0: #left col
            neighbors.append(Neighbor(self.grid[r][c-1], "left"))
        if r + 1 != self.height: #bottom row
            neighbors.append(Neighbor(self.grid[r+1][c], "below"))
        if c + 1 != self.width: #right col
            neighbors.append(Neighbor(self.grid[r][c+1], "right"))
        return neighbors

    def check_constraints(self, neighbors: list[Neighbor]):
        for neighbor in neighbors:


    def connect(self):



    def propagate(self):
       changed = set()
       while changed:

if __name__ == '__main__':
    pass
