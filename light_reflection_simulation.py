"""Trace a light ray through a grid containing / and \\ mirrors."""
import tkinter as tk

GRID = [
    [" ", " ", "/", " "],
    ["\\", " ", " ", " "],
    [" ", "/", " ", "\\"],
    [" ", " ", " ", " "],
]
CELL = 80
START = (0, 1)
DIRECTION = (1, 0)  # row, column: ray initially travels down

def reflect(direction: tuple[int, int], mirror: str) -> tuple[int, int]:
    dr, dc = direction
    if mirror == "/":
        return (-dc, -dr)
    if mirror == "\\":
        return (dc, dr)
    return direction

def trace(grid: list[list[str]], start: tuple[int, int],
          direction: tuple[int, int]) -> list[tuple[int, int]]:
    rows, cols = len(grid), len(grid[0])
    row, col = start
    path = []
    seen = set()

    while 0 <= row < rows and 0 <= col < cols:
        state = (row, col, direction)
        if state in seen:
            break
        seen.add(state)
        path.append((row, col))
        direction = reflect(direction, grid[row][col])
        row += direction[0]
        col += direction[1]
    return path

def main() -> None:
    path = trace(GRID, START, DIRECTION)
    root = tk.Tk()
    root.title("Light Reflection Simulation")
    canvas = tk.Canvas(root, width=len(GRID[0]) * CELL,
                       height=len(GRID) * CELL, bg="white")
    canvas.pack()

    for row, values in enumerate(GRID):
        for col, value in enumerate(values):
            x1, y1 = col * CELL, row * CELL
            canvas.create_rectangle(x1, y1, x1 + CELL, y1 + CELL, outline="#999")
            if value.strip():
                canvas.create_text(x1 + CELL / 2, y1 + CELL / 2,
                                   text=value, font=("Arial", 24))

    for first, second in zip(path, path[1:]):
        r1, c1 = first
        r2, c2 = second
        canvas.create_line(c1 * CELL + CELL / 2, r1 * CELL + CELL / 2,
                           c2 * CELL + CELL / 2, r2 * CELL + CELL / 2,
                           fill="#e09b24", width=4)
    root.mainloop()

if __name__ == "__main__":
    main()
