from collections import Counter
from pathlib import Path

# Finds the exact folder where part1.py is located
script_dir = Path(__file__).parent
file_path = script_dir / "day1input.txt"

data = []
dataDict = {}

with open(file_path, "r") as file:
    for line in file:
    	data.append(int(line.strip()))

for i in range(len(data)):
	if data[i] in dataDict:
		dataDict[data[i]] += 1
	else:
		dataDict[data[i]] = 1


dataDict = Counter(data)
all = dataDict.most_common()
top3 = all[-3:]
first = int(top3[0][0])
second = int(top3[1][0])
third = int(top3[2][0])
final = first*second*third

print(final)
