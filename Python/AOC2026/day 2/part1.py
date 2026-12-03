from pathlib import Path

# Finds the exact folder where part1.py is located
script_dir = Path(__file__).parent
file_path = script_dir / "day2input.txt"




colors = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}
inputList = []
totalout = 0

with open(file_path, "r") as file:
	fileString = file.read().strip()

for ch in fileString:
	inputList.append(ch)

for i in range(len(inputList)):
	if inputList[i-1] == inputList[i]:
		totalout += 6
	elif inputList[i] > inputList[i-1]:
		totalout += inputList[i] - inputList[i-1]
	else:
		temp = inputList[i] - inputList[i-1]
		totalout += 6 + temp

print(totalout)
