import os


def read_lines_from_file(filepath):
	with open(os.path.join(os.path.dirname(__file__), "../inputs",filepath), 'r') as f:
		return [line.strip() for line in f]

class Instruction:
	def __init__(self, line):
		parts = line.split('if')
		if (len(parts) > 1):
			self.if_op = parts[1].split()[1]
			self.if_val = int(parts[1].split()[2])
			# check if there is an if operator, otherwise set them to none
		else:
			self.if_op = None
			self.if_val = None
		parts = parts[0].split()
		self.is_add_op = parts[3] == '+'
		if self.is_add_op:
			self.op_val = int(parts[4])
		else:
			self.op_val = int(parts[2])

	def apply(self, acc):
		if self.if_op == '>' and acc <= self.if_val:
			return acc
		if self.if_op == '<' and acc >= self.if_val:
			return acc
		if self.is_add_op:
			return acc + self.op_val
		return self.op_val - acc

def combineRanges(ranges):
	# since it's working backwards and giving ranges, we can combine the ranges (list of tuples)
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

def addRanges(ranges):
	total = 0
	for r in ranges:
		total += r[1] - r[0] + 1
	return total

def intersectionRanges(r1, r2):
	# returns a single tuple of the intersecion between range 1 & 2 or return none
	start = max(r1[0], r2[0])
	end = min(r1[1], r2[1])
	return (start, end) if start <= end else None

# return the ranges of where the condition is satisfied, from the value to pos or neg infinity
def condition_range(if_op, if_val):
	if if_op == '>':
		return (if_val + 1, 'inf')
	if if_op == '<':
		return ('inf', if_val - 1)
	return (None, None)

# What possible range of inputs could trigger the false condition.
def complement_range(if_op, if_val):
	if if_op == '>':
		return (None, if_val)
	if if_op == '<':
		return (if_val, None)
	return None
