

class Day3:
    def __init__(self):
        self.grid = []
        self.gridx = 0
        self.gridy = 0
        self.read_grid()

    def read_grid(self) -> None:
        with open("day3input.txt", 'r') as input:
            for line in input:
                self.grid.append(line.rstrip())
        self.gridx = len(self.grid)
        self.gridy = len(self.grid[0])

    def search(self) -> int:
        squares = 0
        for i in range(self.gridx):
            for j in range(self.gridy):
                if self.grid[i][j] == '#':
                    squares += self.check_squares(i, j)
        return squares

    def check_squares(self, x, y)  -> int:
        squares = 0
        for d in range(1, min(self.gridx - x, self.gridy - y)):
            if self.grid[x+d][y] == '#' and self.grid[x][y+d] == '#' and self.grid[x+d][y+d] == '#':
                squares += 1
        return squares

if __name__ == '__main__':
    day3 = Day3()
    count = day3.search()
    print(count)
