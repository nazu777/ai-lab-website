
# ============================================================
# LAB PROGRAM: GRAPH TRAVERSAL USING BFS, DFS, DLS AND IDS
#
# SEARCH MODES:
# 1. Goal-Based Search
# 2. Full Graph Traversal
#
# ALGORITHMS:
# BFS - Breadth First Search
# DFS - Depth First Search
# DLS - Depth Limited Search
# IDS - Iterative Deepening Search
#
# INPUT:
# Enter vertices and directed edges.
# Enter starting node.
# Enter goal node only for goal-based search.
#
# OUTPUT:
# Displays graph, traversal order and solution path
# wherever applicable.
#
# GRAPH TYPE: Unweighted Directed Graph
# ============================================================

from collections import deque


# ---------------- GRAPH INPUT ----------------

def create_graph():

    graph = {}

    n = int(input("Enter number of vertices: "))
    m = int(input("Enter number of edges: "))

    vertices = input(
        "Enter vertices separated by spaces: "
    ).split()

    if len(vertices) != n or len(set(vertices)) != n:
        raise ValueError("Invalid vertex list.")

    # Initialize adjacency list
    for v in vertices:
        graph[v] = []

    print("\nEnter directed edges: source destination")

    for i in range(m):

        u, v = input(f"Edge {i+1}: ").split()

        if u not in graph or v not in graph:
            raise ValueError("Unknown vertex.")

        graph[u].append(v)

    return graph


# ---------------- DISPLAY GRAPH ----------------

def display_graph(graph):

    print("\n========== GRAPH VISUALIZATION ==========")

    for vertex in graph:

        print(f"{vertex}:")

        if graph[vertex]:

            for neighbor in graph[vertex]:
                print(f"  |----> {neighbor}")

        else:
            print("  No children")

    print("=========================================")


# ---------------- PATH RECONSTRUCTION ----------------

def reconstruct_path(parent, goal):

    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = parent[current]

    return path[::-1]


# ---------------- BFS ----------------

def bfs(graph, start, goal=None):

    queue = deque([start])

    visited = {start}

    parent = {start: None}

    traversal = []

    while queue:

        current = queue.popleft()

        traversal.append(current)

        # Stop if goal is reached
        if goal is not None and current == goal:
            return traversal, reconstruct_path(parent, goal)

        for neighbor in graph[current]:

            if neighbor not in visited:

                visited.add(neighbor)

                parent[neighbor] = current

                queue.append(neighbor)

    return traversal, None


# ---------------- DFS ----------------

def dfs(graph, start, goal=None):

    stack = [start]

    visited = {start}

    parent = {start: None}

    traversal = []

    while stack:

        current = stack.pop()

        traversal.append(current)

        # Stop if goal is reached
        if goal is not None and current == goal:
            return traversal, reconstruct_path(parent, goal)

        # Reverse insertion to visit leftmost child first
        for neighbor in reversed(graph[current]):

            if neighbor not in visited:

                visited.add(neighbor)

                parent[neighbor] = current

                stack.append(neighbor)

    return traversal, None


# ---------------- DLS: GOAL-BASED ----------------

def dls_goal(graph, current, goal, limit,
             depth, path, traversal):

    traversal.append(current)

    # Goal test
    if current == goal:
        return True

    # Stop expansion at depth limit
    if depth == limit:
        return False

    for neighbor in graph[current]:

        # Avoid cycles in current path
        if neighbor not in path:

            path.append(neighbor)

            if dls_goal(
                graph, neighbor, goal, limit,
                depth + 1, path, traversal
            ):
                return True

            # Backtracking
            path.pop()

    return False


# ---------------- DLS: FULL TRAVERSAL ----------------

def dls_full(graph, current, limit, depth,
             best_depth, traversal):

    traversal.append(current)

    if depth == limit:
        return

    for neighbor in graph[current]:

        new_depth = depth + 1

        # Visit a node if it is new or reached at
        # a smaller depth than before
        if new_depth < best_depth.get(neighbor, float("inf")):

            best_depth[neighbor] = new_depth

            dls_full(
                graph, neighbor, limit, new_depth,
                best_depth, traversal
            )


# ---------------- IDS ----------------

def ids(graph, start, goal=None):

    total_visits = 0

    max_depth = len(graph) - 1

    # Increase depth limit after every iteration
    for limit in range(max_depth + 1):

        traversal = []

        print(f"\nIteration: {limit + 1}")
        print("Depth Limit:", limit)

        if goal is not None:

            # Goal-based IDS
            path = [start]

            found = dls_goal(
                graph, start, goal, limit,
                0, path, traversal
            )

            total_visits += len(traversal)

            print("Traversal:", " -> ".join(traversal))

            if found:

                print("\nGoal found!")
                print("Solution Path:", " -> ".join(path))
                print("Goal Depth:", limit)
                print("Total IDS Iterations:", limit + 1)
                print("Total Node Visits:", total_visits)

                return

        else:

            # Full graph IDS
            best_depth = {start: 0}

            dls_full(
                graph, start, limit, 0,
                best_depth, traversal
            )

            total_visits += len(traversal)

            print("Traversal:", " -> ".join(traversal))

    if goal is None:

        print("\nFull Graph Traversal Completed!")
        print("Final Traversal:",
              " -> ".join(traversal))
        print("Total IDS Iterations:", max_depth + 1)
        print("Total Node Visits:", total_visits)

    else:

        print("\nGoal not found within the search limits.")


# ---------------- MAIN ----------------

def main():

    try:

        print("========== GRAPH TRAVERSAL ==========")

        graph = create_graph()

        # Display graph
        display_graph(graph)

        start = input("\nEnter starting node: ").strip()

        if start not in graph:
            print("Invalid starting node.")
            return

        # Select search mode
        print("\n========== SELECT SEARCH MODE ==========")
        print("1. Goal-Based Search")
        print("2. Full Graph Traversal")

        mode = input("Enter choice (1 or 2): ")

        if mode not in ["1", "2"]:
            print("Invalid search mode.")
            return

        goal = None

        # Goal is required only in goal-based mode
        if mode == "1":

            goal = input("Enter goal node: ").strip()

            if goal not in graph:
                print("Invalid goal node.")
                return

        # Select algorithm
        print("\n========== SELECT ALGORITHM ==========")
        print("1. Breadth First Search (BFS)")
        print("2. Depth First Search (DFS)")
        print("3. Depth Limited Search (DLS)")
        print("4. Iterative Deepening Search (IDS)")

        choice = input("Enter choice (1-4): ")

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid algorithm choice.")
            return

        # BFS
        if choice == "1":

            print("\n========== BFS ==========")

            traversal, path = bfs(graph, start, goal)

            print("BFS Traversal:",
                  " -> ".join(traversal))

            if goal is not None:

                if path:
                    print("Solution Path:",
                          " -> ".join(path))
                else:
                    print("Goal not reachable.")

            else:
                print("Full graph traversal completed.")

        # DFS
        elif choice == "2":

            print("\n========== DFS ==========")

            traversal, path = dfs(graph, start, goal)

            print("DFS Traversal:",
                  " -> ".join(traversal))

            if goal is not None:

                if path:
                    print("Solution Path:",
                          " -> ".join(path))
                else:
                    print("Goal not reachable.")

            else:
                print("Full graph traversal completed.")

        # DLS
        elif choice == "3":

            limit = int(input("Enter depth limit: "))

            if limit < 0:
                print("Depth limit cannot be negative.")
                return

            print("\n========== DLS ==========")

            traversal = []

            if goal is not None:

                path = [start]

                found = dls_goal(
                    graph, start, goal, limit,
                    0, path, traversal
                )

                print("DLS Traversal:",
                      " -> ".join(traversal))

                if found:
                    print("Solution Path:",
                          " -> ".join(path))
                else:
                    print("Goal not found within depth limit.")

            else:

                best_depth = {start: 0}

                dls_full(
                    graph, start, limit, 0,
                    best_depth, traversal
                )

                print("Full DLS Traversal:",
                      " -> ".join(traversal))

                print("Full traversal up to depth",
                      limit, "completed.")

        # IDS
        elif choice == "4":

            print("\n========== IDS ==========")

            ids(graph, start, goal)

    except ValueError as e:
        print("Input Error:", e)


# Program execution starts here
if __name__ == "__main__":
    main()
