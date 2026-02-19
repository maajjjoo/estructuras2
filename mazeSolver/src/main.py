
from maze import Maze, MazeSolver


def main():
    maze_grid = [
        ["1", "1", "1", "1", "1"],
        ["1", "S", "0", "0", "1"],
        ["1", "1", "0", "1", "1"],
        ["1", "0", "0", "E", "1"],
        ["1", "1", "1", "1", "1"]
    ]

    maze = Maze(maze_grid)
    solver = MazeSolver(maze)

    print("Initial maze:")
    maze.display()

    if solver.solve():
        print("Exit found!")
        print("Path taken:")
        print(solver.get_path())
    else:
        print("No exit found.")


if __name__ == "__main__":
    main()