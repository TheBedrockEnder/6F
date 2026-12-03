from pathlib import Path

# Finds the exact folder where part1.py is located
script_dir = Path(__file__).parent
file_path = script_dir / "day2input.txt"




colors = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}
totalout = 0

with open(file_path, "r") as file:
	fileString = file.read().strip()

prev_color = "r"
for ch in fileString:
	if colors[ch] == colors[prev_color]:
		totalout += 6
	elif colors[ch] > colors[prev_color]:
		totalout += colors[ch] - colors[prev_color]
	else:
		temp = colors[ch] - colors[prev_color]
		totalout += 6 + temp
	prev_color = ch

#im a sturpid idiot and instead of adding numbers I was adding strings the input list was unnececary and broke it ahhh

print(totalout)
