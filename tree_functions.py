"""
This program contains functions for the tree_checker.
It checks if the graph is a tree by checking two conditions:
If the edges equal the amount of nodes - 1.
If there are no isolated nodes.
These two conditions imply that the graph is not a circle.
This concludes a tree.
If a tree is given, the leaves are returned.
"""

__author__ = "8145354, Drozdik"


def check_edges(graph):
    edges = 0
    for node in graph:
        for leaf in graph[node]:
            edges += 1
    if edges == len(graph) - 1:
        return True
    else:
        return False

def check_isolated(graph):
    edges = []
    for index in graph:
        for value in graph[index]:
            edges.append(value)
    for i in graph:
        if i not in edges:
            if graph[i] == []:
                return False
    else:
        return True

def is_tree(graph):
    if check_edges(graph) == True and check_isolated(graph) == True:
        return True
    else:
        return False

def return_leaves(graph):
    leaves = []
    for node in graph:
        if graph[node] == []:
            leaves.append(node)
    return leaves

def search_root(graph):
    root = []
    edges = []
    for index in graph:
        for value in graph[index]:
            edges.append(value)
    for i in graph:
        if i not in edges:
            if graph[i] != []:
                root.append(i)
    if len(root) == 1:
        return root
    else:
        return "Der Baum hat keine Wurzel!"
