#thanks to dad for helping a "little"

import os


def read_lines_from_file(filepath):
    with open(os.path.join(os.path.dirname(__file__), filepath), 'r') as f:
        return [line.strip() for line in f.readlines()]

class Node:
    def __init__(self, id):
        self.nodes = dict()
        self.id = id
        self.xCoord = 0
        self.yCoord = 0

        #self.nodes is the LIST of nodes each one is attached to, will be 0-4, ID is the ID of the specific node

    def add(self, x):
        if x.id not in self.nodes:
            self.nodes[x.id] = x
        # if the node being added isn't in self's list of nodes that it is connected to, add the node to the dict

    def remove(self,x):
        if x.id in self.nodes:
            del(self.nodes[x.id])
        # same as add but remove

    def destruct(self):
        for node in self.nodes.values():
            node.remove(self)
        self.nodes.clear()
        # nuke the node, remove it and all links to it in the other nodes

    def is_corner(self):
        return len(self.nodes) == 2

    def is_edge(self):
        return len(self.nodes) == 3

    def find_child_edges(self):
        return [node for node in iter(self.nodes.values()) if node.is_edge()]
        # node for node - list comprehension, iterates through all the child nodes and sees if they are an edge

    def find_child_edges_or_corners(self, exclusions):
        full_list =  [node for node in iter(self.nodes.values()) if node.is_edge() or node.is_corner()]
        return [n for n in full_list if n not in exclusions]
        # same as find child edges, but also finds corners. Only returns if the item is not in the exclusion list


    def __repr__(self):
        return f"<Node {self.id}, num_children={len(self.nodes)}>"



def construct_graph(edges):
    nodes = dict()
    for edge in edges:
        from_to = edge.split('-')
        # for the inputs, the from node is always on the left hand side of a dash and to on the right hand side, maybe with commas

        from_id = from_to[0]
        if from_id not in nodes:
            nodes[from_id] = Node(from_id)
        from_node = nodes[from_id]
        for to_id in from_to[1].split(','):
        # then do it for each to node if there is multiple
            if to_id not in nodes:
                nodes[to_id] = Node(to_id)
            to_node = nodes[to_id]
            to_node.add(from_node)
            from_node.add(to_node)

    return nodes

def remove_edges(graph):

	currentLevel = 0
	while len(graph) > 1:
		if currentLevel == 0:
			corners = [node for node in iter(graph.values()) if node.is_corner()]
			#print(f"Corners = {corners}\n")
			corner = corners[0]
			#print(f"starting from node {corner.id}")
			edge = corner.find_child_edges()[0]

		# square - each level inside will increase x and y by 1
		x = currentLevel
		y = currentLevel
		layersX = 1
		layersY = 0
		corner.xCoord = x
		corner.yCoord = y

		# we can't delete as we're traversing because it will mess up the logic
		nodes_to_delete = [corner]

		#print(f"proceeding via edge {edge.id}")
		# loop around the perimiter.
		while len(edge.find_child_edges_or_corners(nodes_to_delete)) > 0:

			x += layersX
			y += layersY
			edge.xCoord = x
			edge.yCoord = y
			if edge.is_corner():
				layersX, layersY = -layersY, layersX

			next = edge.find_child_edges_or_corners(nodes_to_delete)[0]
			nodes_to_delete.append(edge)
			edge = next
		x += layersX
		y += layersY
		edge.xCoord = x
		edge.yCoord = y
		#assign them coords

		nodes_to_delete.append(edge)

		if len(graph) - len(nodes_to_delete) > 1:
			next_corner = [n for n in iter(nodes_to_delete[1].nodes.values()) if n in nodes_to_delete[-1].nodes.values() and n not in nodes_to_delete][0]
			next_edge = [n for n in iter(nodes_to_delete[2].nodes.values()) if n not in nodes_to_delete][0]

		for n in nodes_to_delete:
			n.destruct()
			del(graph[n.id])

		currentLevel += 1
		if len(graph) > 1:
			corner = next_corner
			edge = next_edge
		# make it be all in the same direction so it does not get shifted around layer to layer

	print(graph)


# graph = construct_graph(read_lines_from_file('../inputs/day6_example.txt'))
# remove_edges(graph)

graph = construct_graph(read_lines_from_file('day6input.txt'))
all_nodes = dict(graph)
remove_edges(graph)

for id in ['1', '2', '3', '2026']:
	print(id, all_nodes[id].xCoord, all_nodes[id].yCoord)
