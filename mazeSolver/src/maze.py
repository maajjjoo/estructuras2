

class Stack:

    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            return None
        return self._items.pop()

    def is_empty(self):
        return len(self._items) == 0


class Maze:

    def __init__(self, grid):
        self._grid = grid
        self._rows = len(grid)
        self._cols = len(grid[0])

    def find_start(self):
        for row in range(self._rows):
            for col in range(self._cols):
                if self._grid[row][col] == "S":
                    return row, col
        return None

    def is_exit(self, row, col):
        return self._grid[row][col] == "E"

    def is_valid_move(self, row, col):
        if row < 0 or row >= self._rows:
            return False
        if col < 0 or col >= self._cols:
            return False
        return self._grid[row][col] in ("0", "E")

    def mark_visited(self, row, col):
        if self._grid[row][col] == "0":
            self._grid[row][col] = "V"

    def display(self):
        for row in self._grid:
            print(" ".join(row))
        print()


class MazeSolver:

    def __init__(self, maze):
        self._maze = maze
        self._stack = Stack()

    def solve(self):
        start = self._maze.find_start()
        if start is None:
            return False

        self._stack.push(start)

        while not self._stack.is_empty():
            row, col = self._stack.pop()

            if self._maze.is_exit(row, col):
                self._stack.push((row, col))
                return True

            self._maze.mark_visited(row, col)

            # Possible moves: up, right, down, left
            directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]

            for dr, dc in directions:
                new_row = row + dr
                new_col = col + dc

                if self._maze.is_valid_move(new_row, new_col):
                    self._stack.push((row, col))
                    self._stack.push((new_row, new_col))
                    break

        return False

    def get_path(self):
        return self._stack._items