"""Find a shortest path through a fixed maze using breadth-first search."""
from collections import deque

MAZE = [
    "#########",
    "#       #",
    "# ## ## #",
    "# #   # #",
    "# # # # #",
    "# # # # #",
    "# # # ###",
    "#       #",
    "#######X#",
]
START = (0, 1)  # row, column
GOAL_MARKER = "X"

def find_goal(maze: list[str]) -> tuple[int, int]:
    for row, line in enumerate(maze):
        if GOAL_MARKER in line:
            return row, line.index(GOAL_MARKER)
    raise ValueError("Maze has no goal marker X.")

def shortest_path(maze: list[str], start: tuple[int, int]) -> list[tuple[int, int]] | None:
    goal = find_goal(maze)
    queue = deque([(start, [start])])
    visited = {start}
    rows, cols = len(maze), len(maze[0])

    while queue:
        (row, col), path = queue.popleft()
        if (row, col) == goal:
            return path

        for nr, nc in ((row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)):
            if (0 <= nr < rows and 0 <= nc < cols
                    and maze[nr][nc] != "#" and (nr, nc) not in visited):
                visited.add((nr, nc))
                queue.append(((nr, nc), path + [(nr, nc)]))
    return None

def main() -> None:
    path = shortest_path(MAZE, START)
    if path is None:
        print("No route found.")
        return
    display = [list(row) for row in MAZE]
    for row, col in path[1:-1]:
        display[row][col] = "."
    print("\n".join("".join(row) for row in display))
    print(f"\nPath length: {len(path) - 1} moves")

if __name__ == "__main__":
    main()
