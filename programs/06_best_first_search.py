
# ============================================================
# GREEDY BEST FIRST SEARCH
# OPEN LIST + CLOSED LIST + PARENT
# ============================================================

import heapq


# ---------------- GRAPH INPUT ----------------

def create_graph():

    graph = {}

    n = int(input("Enter number of vertices: "))
    m = int(input("Enter number of edges: "))

    vertices = input("Enter vertices: ").split()

    if len(vertices) != n or len(set(vertices)) != n:
        raise ValueError("Invalid vertex list")

    for v in vertices:
        graph[v] = []

    # Heuristic values
    heuristic = {}

    print("\nEnter heuristic values:")

    for v in vertices:

        heuristic[v] = float(
            input(f"h({v}): ")
        )

    print("\nEnter directed edges: source destination")

    for i in range(m):

        u, v = input(f"Edge {i+1}: ").split()

        if u not in graph or v not in graph:
            raise ValueError("Unknown vertex")

        graph[u].append(v)

    return graph, heuristic


# ---------------- DISPLAY OPEN/CLOSED ----------------

def display_lists(open_nodes, open_h, open_order,
                  closed, parent):

    print("\nOPEN LIST")
    print("Node\tH(n)")

    ordered = sorted(
        open_nodes,
        key=lambda node: (open_h[node], open_order[node])
    )

    for node in ordered:

        print(node, "\t", open_h[node])

    print("\nCLOSED LIST")
    print("Node\tParent")

    for node in closed:

        print(node, "\t", parent[node])


# ---------------- PATH ----------------

def get_path(parent, goal):

    path = []

    current = goal

    while current is not None:

        path.append(current)

        current = parent[current]

    return path[::-1]


# ---------------- GREEDY BEST FIRST SEARCH ----------------

def greedy_best_first_search(graph, heuristic, start, goal):

    # Priority queue: (heuristic, insertion order, node)
    pq = []

    counter = 0

    heapq.heappush(
        pq, (heuristic[start], counter, start)
    )

    open_nodes = {start}

    open_h = {start: heuristic[start]}

    open_order = {start: counter}

    closed = []

    parent = {start: None}

    while pq:

        h, order, current = heapq.heappop(pq)

        if current not in open_nodes:
            continue

        open_nodes.remove(current)

        del open_h[current]
        del open_order[current]

        # Move selected node to CLOSED
        closed.append(current)

        print("\nExpanded Node:", current)

        # Goal test
        if current == goal:

            print("\nGoal found!")

            display_lists(
                open_nodes, open_h, open_order,
                closed, parent
            )

            path = get_path(parent, goal)

            print("\nSolution Path:")
            print(" -> ".join(path))

            return

        # Expand children
        for neighbor in graph[current]:

            if neighbor not in closed and neighbor not in open_nodes:

                counter += 1

                parent[neighbor] = current

                open_nodes.add(neighbor)

                open_h[neighbor] = heuristic[neighbor]

                open_order[neighbor] = counter

                heapq.heappush(
                    pq,
                    (heuristic[neighbor], counter, neighbor)
                )

        # Display lists after expansion
        display_lists(
            open_nodes, open_h, open_order,
            closed, parent
        )

    print("Goal not found")


# ---------------- MAIN ----------------

def main():

    try:

        graph, heuristic = create_graph()

        start = input("\nEnter start node: ")
        goal = input("Enter goal node: ")

        if start not in graph or goal not in graph:
            print("Invalid start/goal")
            return

        print("\n========== GREEDY BEST FIRST SEARCH ==========")

        greedy_best_first_search(
            graph, heuristic, start, goal
        )

    except ValueError as e:
        print("Input Error:", e)


if __name__ == "__main__":
    main()
