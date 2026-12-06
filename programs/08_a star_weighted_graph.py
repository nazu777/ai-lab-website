
import heapq


# Heuristic function: estimates the remaining cost from a node to the goal.
# Input: Current node and goal node.
# Output: Estimated cost (heuristic value).
def heuristic(node, goal, h):
    return h[node]


# A* Search: finds the least-cost path from start to goal.
# Input:
#   graph  - adjacency list containing neighbours and edge costs
#   start  - starting node
#   goal   - destination node
#   h      - dictionary containing heuristic values
# Output:
#   Returns the optimal path and its total cost, or failure.
def a_star(graph, start, goal, h):

    # OPEN is a priority queue storing (f(n), node).
    # heapq automatically removes the entry with the smallest f(n).
    OPEN = []

    # CLOSED stores nodes that have already been explored.
    CLOSED = set()

    # gn stores the actual cost from start to each node.
    gn = {start: 0}

    # Parent dictionary helps reconstruct the final path.
    parent = {start: None}

    # Calculate initial heuristic and evaluation function.
    hn = heuristic(start, goal, h)
    fn = gn[start] + hn

    # Insert starting node into OPEN using fn as priority.
    heapq.heappush(OPEN, (fn, start))

    while OPEN:

        # Remove the node having the smallest fn.
        fn, current = heapq.heappop(OPEN)

        # Ignore outdated entries in the priority queue.
        if fn != gn[current] + heuristic(current, goal, h):
            continue

        # If goal is reached, reconstruct the solution path.
        if current == goal:

            path = []
            node = goal

            # Trace parent links backwards from goal to start.
            while node is not None:
                path.append(node)
                node = parent[node]

            # Reverse the path to obtain start-to-goal order.
            path.reverse()

            # Display the final solution.
            print("Optimal Path:", " -> ".join(path))
            print("Total Cost:", gn[goal])

            return path, gn[goal]

        # Mark current node as explored.
        CLOSED.add(current)

        # Explore every neighbour of the current node.
        for neighbour, cost in graph[current]:

            # Calculate actual cost of reaching the neighbour.
            new_gn = gn[current] + cost

            # Update only if this is a new or cheaper path.
            if neighbour not in gn or new_gn < gn[neighbour]:

                # Store improved actual cost.
                gn[neighbour] = new_gn

                # Store the predecessor of the neighbour.
                parent[neighbour] = current

                # Calculate heuristic and evaluation function.
                hn = heuristic(neighbour, goal, h)
                fn = new_gn + hn

                # Reopen the node if it was previously explored.
                CLOSED.discard(neighbour)

                # Insert neighbour with fn as priority.
                heapq.heappush(OPEN, (fn, neighbour))

    # If OPEN becomes empty, no path exists.
    print("No solution found.")
    return None, float("inf")


# MAIN: Takes graph, heuristic values, start and goal as input.
if __name__ == "__main__":

    # Enter the number of nodes.
    n = int(input("Enter number of nodes: "))

    # Enter the number of edges.
    m = int(input("Enter number of edges: "))

    # Create an empty adjacency list.
    graph = {}

    # Initialize every node with an empty neighbour list.
    for i in range(n):
        node = input("Enter node name: ")
        graph[node] = []

    # Enter edges in the format: source destination cost.
    # Example: S A 2
    print("Enter edges (source destination cost):")

    for i in range(m):
        u, v, cost = input().split()
        cost = int(cost)

        # Add an undirected edge.
        graph[u].append((v, cost))
        graph[v].append((u, cost))

    # Enter heuristic values for every node.
    h = {}

    print("Enter heuristic values for each node:")

    for node in graph:
        h[node] = int(input(f"h({node}): "))

    # Enter starting and goal nodes.
    start = input("Enter start node: ")
    goal = input("Enter goal node: ")

    # Execute A* Search.
    a_star(graph, start, goal, h)
