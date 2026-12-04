from pathlib import Path

# Finds the exact folder where part1.py is located
script_dir = Path(__file__).parent
file_path = script_dir / "day2input.txt"




colors = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}
totalout = 0

with open(file_path, "r") as file:
	fileString = file.read().strip()

datadict = {}
for ch in fileString:
    if ch in datadict:
        datadict[ch] += 1
    else:
        datadict[ch] = 1

prev_color = "r"
for ch in ["r", "v", "b", "g", "y", "o"]:
    count = datadict.get(ch, 0)
    if count == 0:
        continue

    if colors[ch] == colors[prev_color]:
        totalout += 6
    elif colors[ch] > colors[prev_color]:
        totalout += colors[ch] - colors[prev_color]
    else:
        totalout += 6 + (colors[ch] - colors[prev_color])

    totalout += (count - 1) * 6
    prev_color = ch

print(totalout)
