# ==================================================
# PROGRAM 12: IMPLEMENT ALPHA-BETA PRUNING
# ==================================================
# Input: Number of leaf nodes (power of 2)
#        Leaf node values separated by spaces.
#
# MAX tries to maximise the value.
# MIN tries to minimise the value.
# Alpha = Best value for MAX
# Beta  = Best value for MIN
# Pruning condition: Alpha >= Beta

import math
import networkx as nx
import matplotlib.pyplot as plt


# Mark all nodes in a pruned subtree
def mark_pruned(i, total, pruned):
    if i >= total:
        return

    pruned.add(i)
    mark_pruned(2*i+1, total, pruned)
    mark_pruned(2*i+2, total, pruned)


# Alpha-Beta Pruning algorithm
def alpha_beta(i, level, alpha, beta):

    # Return leaf node value
    if i >= n-1:
        return tree[i]

    left, right = 2*i+1, 2*i+2

    if level % 2 == 0:       # MAX level
        value = alpha_beta(left, level+1, alpha, beta)
        alpha = max(alpha, value)

        if alpha >= beta:
            mark_pruned(right, len(tree), pruned)
            print("Pruned branch:", right)
        else:
            value = max(value, alpha_beta(right, level+1, alpha, beta))

    else:                    # MIN level
        value = alpha_beta(left, level+1, alpha, beta)
        beta = min(beta, value)

        if beta <= alpha:
            mark_pruned(right, len(tree), pruned)
            print("Pruned branch:", right)
        else:
            value = min(value, alpha_beta(right, level+1, alpha, beta))

    tree[i] = value
    return value


# Display the game tree
def display_tree():
    G = nx.DiGraph()
    total = len(tree)

    for i in range(total):
        G.add_node(i)

        for child in (2*i+1, 2*i+2):
            if child < total:
                G.add_edge(i, child)

    pos = {}
    for i in range(total):
        level = int(math.log2(i+1))
        offset = i - (2**level-1)
        pos[i] = ((offset+0.5)/2**level, -level)

    labels = {
        i: "PRUNED" if i in pruned else str(tree[i])
        for i in range(total)
    }

    colors = [
        'lightcoral' if i in pruned else 'lightgreen'
        for i in G.nodes()
    ]

    nx.draw(G, pos, labels=labels, node_color=colors,
            with_labels=True, node_size=1500,
            font_size=9, arrows=False)

    plt.title("Alpha-Beta Pruning")
    plt.axis('off')
    plt.show()


# Main program
def main():
    global n, tree, pruned

    print("ALPHA-BETA PRUNING")

    n = int(input("Enter number of leaf nodes (power of 2): "))

    if n < 2 or n & (n-1):
        print("Enter a valid power of 2.")
        return

    values = list(map(int, input("Enter leaf values: ").split()))

    if len(values) != n:
        print("Enter exactly", n, "values.")
        return

    tree = [None] * (2*n-1)
    tree[n-1:] = values
    pruned = set()

    result = alpha_beta(0, 0, -math.inf, math.inf)

    print("\nOptimal Minimax Value:", result)
    print("Pruned Nodes:", len(pruned))

    display_tree()


if __name__ == "__main__":
    main()