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

for r1 in range(rows):
    for c1 in range(cols):
        if grid[r1][c1] != "#":
            continue
        for r2 in range(rows):
            for c2 in range(cols):
                if (r1, c1) == (r2, c2):
                    continue
                if grid[r2][c2] != "#":
                    continue
                dr = r2 - r1
                dc = c2 - c1

                r3a = r1 - dc
                c3a = c1 + dr
                r4a = r2 - dc
                c4a = c2 + dr

                if 0 <= r3a < rows and 0 <= c3a < cols and 0 <= r4a < rows and 0 <= c4a < cols:
                    if grid[r3a][c3a] == "#" and grid[r4a][c4a] == "#":
                        squares += 1

                r3b = r1 + dc
                c3b = c1 - dr
                r4b = r2 + dc
                c4b = c2 - dr

                if 0 <= r3b < rows and 0 <= c3b < cols and 0 <= r4b < rows and 0 <= c4b < cols:
                    if grid[r3b][c3b] == "#" and grid[r4b][c4b] == "#":
                        squares += 1

print(squares // 8)
# idk why it wants to count 8 times but this is the easiest way to fix it AND IM LAZY
