from pathlib import Path

# Finds the exact folder where part1.py is located
script_dir = Path(__file__).parent
file_path = script_dir / "day11input.txt"
instructions = []
with open(file_path, "r") as file:
	for line in file:
		words = line.strip().split()
		if words:
			instructions.append(words[2:])

# initalise the instructions, removing the unnececary acc = at the begining so each is in the format of:
# acc + x, acc - x, x - acc etc
# stored as a list, each instruction on each line
#
# each being split into a 2d list lets me just do a chunk without worring about its length, ie the "chunk" for the instruction, the "chunk" for number and acc etc

def executeInstruction(parts, acc):
	# check for if
	if "if" in parts:
		if_index = parts.index("if")
		operator = parts[if_index + 2]       # more than and less than
		threshold = int(parts[if_index + 3])

		condition_met = False
		if operator == "<":
			condition_met = acc < threshold
		elif operator == ">":
			condition_met = acc > threshold
		if not condition_met:
			return acc
			# break if not meeting condition

		# if it does meet condition, remove condition statement so I can treat it like any other
		parts = parts[:if_index]

	if parts[1] == "+":
		val = int(parts[2])
		acc = acc + val
	elif parts[1] == "-" and parts[0] == "acc":
		val = int(parts[2])
		acc = acc - val
	elif parts[1] == "-" and parts[2] == "acc":
		val = int(parts[0])
		acc = val - acc

	return acc



accumulator = 2026
for instruction in instructions:
	accumulator = executeInstruction(instruction, accumulator)
print(accumulator)
