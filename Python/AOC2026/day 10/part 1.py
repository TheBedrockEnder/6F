import os
from collections import deque


def read_lines_from_file(filepath):
	with open(os.path.join(os.path.dirname(__file__), filepath), 'r') as f:
		return [line.strip() for line in f]


class DestinationNotFoundError(Exception):
	# literally just here to make my lang server happy
	pass

def read_regions(filepath):
	lines = read_lines_from_file(filepath)
	regions = []
	region = []
	for line in lines:
		if not line:
			regions.append(region)
			region = []
		else:
			region.append(line)
	regions.append(region)
	return regions
# get the regions of each individual region in the file as a 2d list

def find(region, char):
	results = []
	for y, line in enumerate(region):
		for x in range (len(line)):
			if line[x] == char:
				results.append((x, y))
	return results
# finds coordinates of every place the input character shows up, IE S

def bfs(region, start, dest_char):
	nodes = deque()
	visited = set()
# breadth first search

	# queue of nodes to visit and the number of steps taken so far
	nodes.append((start, 0))

	while len(nodes) > 0:
		this_node, this_dist = nodes.popleft()
		visited.add(this_node)
		for dir in [[1, 0], [0, 1], [-1, 0], [0, -1]]:
			next_node = (this_node[0] + dir[0], this_node[1] + dir[1])
			next_char = region[next_node[1]][next_node[0]]
			if next_char == dest_char:
				return this_dist+1
			if next_char == '.' and next_node not in visited:
				nodes.append((next_node, this_dist+1))
	raise DestinationNotFoundError("awa")


regions = read_regions("day10input.txt")
#print(f"Read {len(regions)} regions")
total = 1
for region in regions:
	starts = find(region, '@')
	#print(starts)
	total_dist = 0
	for start in starts:
		dist = bfs(region, start, 'S')
		#print(dist)
		total_dist += dist
	total *= total_dist
print(total)


#use breadth first search like a simple dijkstra to find the distance between each robot and the end by spreading from the start point, like gas diffusing one step at a time