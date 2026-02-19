# Maze Solver Explanation

## Problem Overview
The problem consists of finding a valid path inside a maze from a **start position (S)** to an **exit (E)**.  
The maze contains walls that cannot be crossed and free paths that can be explored.

The challenge is to solve this problem **without using recursion**, applying a **stack (LIFO)** instead.

## Maze Representation
The maze is represented as a 2D grid with the following symbols:
- `1` : Wall
- `0` : Free path
- `S` : Start
- `E` : Exit
- `V` : Visited cell

## Stack-Based Solution
A custom stack is used to store the positions visited in the maze.

- Each valid move is pushed onto the stack.
- When no further moves are possible, the algorithm backtracks by popping positions from the stack.
- This behavior follows the **Last In, First Out (LIFO)** principle.

## Algorithm Behavior
1. The start position is located and pushed onto the stack.
2. The algorithm explores neighboring cells.
3. Visited cells are marked to avoid revisiting them.
4. If a dead end is reached, backtracking occurs using `pop()`.
5. The process ends when the exit is found or the stack becomes empty.

## Program Output Explanation
- The **initial maze** is printed before solving begins.
- A message indicates whether the exit was found.
- If successful, the **path taken** is printed as a list of `(row, column)` coordinates.

The printed path corresponds to the **final content of the stack**, representing the valid route from start to exit.

## Conclusion
This project demonstrates how stacks can be applied to solve backtracking problems in a clean and iterative way, reinforcing core concepts of data structures and algorithm design.