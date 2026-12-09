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

inLeft = ["-", "F", "L"]
inRight = ["-", "7", "J"]
inUp = ["|", "F", "7"]
inDown = ["|", "L", "J"]

changed = True
while changed:
	changed = False
	for row in range(rows):
		for col in range(cols):
			if grid[row][col] == ".":
				up = None
				down = None
				left = None
				right = None

				if row == 0:
					up = False
				elif grid[row-1][col] in inUp:
					up = True
				elif grid[row-1][col] != ".":
					up = False

				if row == rows - 1:
					down = False
				elif grid[row+1][col] in inDown:
					down = True
				elif grid[row+1][col] != ".":
					down = False

				if col == 0:
					left = False
				elif grid[row][col-1] in inLeft:
					left = True
				elif grid[row][col-1] != ".":
					left = False

				if col == cols - 1:
					right = False
				elif grid[row][col+1] in inRight:
					right = True
				elif grid[row][col+1] != ".":
					right = False

				if (up == True and down == True) or (left == False and right == False):
					grid[row][col] = "|"
					changed = True
				elif (left == True and right == True) or (up == False and down == False):
					grid[row][col] = "-"
					changed = True
				elif (down == True and right == True) or (up == False and left == False):
					grid[row][col] = "F"
					changed = True
				elif (down == True and left == True) or (up == False and right == False):
					grid[row][col] = "7"
					changed = True
				elif (up == True and right == True) or (down == False and left == False):
					grid[row][col] = "L"
					changed = True
				elif (up == True and left == True) or (down == False and right == False):
					grid[row][col] = "J"
					changed = True

times = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
total = 0

for row in range(rows):
	for col in range(cols):
		if grid[row][col] in times:
			total += times[grid[row][col]] * (1 + row + col * 1000)

print(total)
