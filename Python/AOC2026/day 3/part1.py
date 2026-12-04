from pathlib import Path

# Finds the exact folder where part1.py is located
script_dir = Path(__file__).parent
file_path = script_dir / "day3input.txt"

grid = []
with open(file_path, "r") as file:
    for line in file:
        line = line.strip()
        if line:
            grid.append(line)

rows = len(grid)
cols = len(grid[0])
squares = 0

for r in range(rows):
    for c in range(cols):
        if grid[r][c] != "#":
            continue
        for size in range(1, min(rows - r, cols - c)):
            if grid[r][c + size] == "#" and grid[r + size][c] == "#" and grid[r + size][c + size] == "#":
                squares += 1

print(squares)
