from pathlib import Path

# Finds the exact folder where part1.py is located
script_dir = Path(__file__).parent
file_path = script_dir / "day11input.txt"
instructions = []
with open(file_path, "r") as file:
	instructions = [line.strip() for line in file]
for i in range(len(instructions)):
	instructions[i] = instructions[i][6:]
# initalise 
