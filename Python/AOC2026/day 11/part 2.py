from pathlib import Path

# Finds the exact folder where part1.py is located
script_dir = Path(__file__).parent
file_path = script_dir / "day11input.txt"

with open(file_path, "r") as file:
	for line in file:
		pass


def combineRanges(ranges):
	# since it's working backwards and giving ranges, we can combine the ranges
	# to avoid computing numbers in a range we have already computed by combining to one range
	startRanges = sorted(ranges, key=lambda i:i[0])
	# sorts the ranges, lambda is an anonymous function, here making i = i[0] so we dont have to assign one earlier
	outRanges = []
	for i in startRanges:
		if len(outRanges) == 0:
			outRanges.append(i) # init the list with the smallest number
		else:
			lastRange = outRanges[-1] # assign lastRange to the most recent addition to the list
			if i[0] <= lastRange[1] +1:
				outRanges[-1] = (lastRange[0], max(lastRange[1], i[1]))
			else:
				outRanges.append(i)
	return outRanges
