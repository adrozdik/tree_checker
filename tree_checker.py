"""
This program checks if your graph is a tree.
It retruns its leaves and its root (if available).
"""

__author__ = "8145354, Drozdik"

import tree_functions as f


def main():
    print("--- TREE CHECKER ---\n")
    print("Enter your graph the following way:")
    print("Node : [child, child], Node : [...]\n")
    print("Example:")
    print("{1 : [2, 3], 2 : [4, 5]}\n")
    print("If a Node has no children, leave brackets empty []\n")
    while True:
        try:
            # Input of users graph
            graph = eval(input("Please enter your graph as shown above: "))
            break
        except:
            print("The input was in an incorrect format.")
            continue
    # Is it a tree
    if f.is_tree(graph) == True:
        print("This graph is a tree!\n")
        # Return leaves
        print("This trees leaves are:")
        print(f.return_leaves(graph))
        # Return root
        print("\nThe trees root is:")
        print(f.search_root(graph))
    else:
        print("This graph is not a tree.\n")
    

if __name__ == "__main__":
    main()