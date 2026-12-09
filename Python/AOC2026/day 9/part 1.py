# go line by line, if top left then it's got to be F, top right then 7, bottem left L, bottem right J
# Around an obstruction there can not be any traces going into it
# A F can't have a trace going to the left of it, 7 cant have something going into on above or right etc

from pathlib import Path

# Finds the exact folder where part1.py is located
script_dir = Path(__file__).parent
file_path = script_dir / "day9input.txt"

grid = []
with open(file_path, "r") as file:
	grid = [list(line.strip()) for line in file]

rows = len(grid)
cols = len(grid[0])

# init grid and set known corners
grid[0][0] = "F"
grid[0][-1] = "7"
grid[-1][0] = "L"
grid[-1][-1] = "J"

inLeft = ["-", "7", "J"]
inRight = ["-", "F", "L"]
inUp = ["|", "F", "7"]
inDown = ["|", "L", "J"]

for row in range(rows):
	for col in range(cols):
		if grid[row][col] == ".":
			if grid[row][col+1] in inRight
