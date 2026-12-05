
# ============================================================
# WEIGHTED GRAPH: DFS + UNIFORM COST SEARCH (UCS)
# ============================================================
#DFS UCS weighted graph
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

    print("Enter directed edges: source destination cost")

    for i in range(m):

        u, v, cost = input(f"Edge {i+1}: ").split()

        if u not in graph or v not in graph:
            raise ValueError("Unknown vertex")

        cost = float(cost)

        if cost < 0:
            raise ValueError("UCS requires non-negative costs")

        graph[u].append((v, cost))

    return graph


# ---------------- DISPLAY GRAPH ----------------

def display_graph(graph):

    print("\nDIRECTED WEIGHTED GRAPH")

    for u in graph:

        print(u, ":", end=" ")

        for v, cost in graph[u]:
            print(f"--{cost:g}--> {v}", end="  ")

        print()


# ---------------- PATH RECONSTRUCTION ----------------

def get_path(parent, goal):

    path = []
    current = goal

    while current is not None:

        path.append(current)
        current = parent[current]

    return path[::-1]


# ---------------- DFS ----------------

def dfs(graph, start, goal):

    stack = [start]

    visited = set()

    parent = {start: None}

    expanded = []

    while stack:

        current = stack.pop()

        if current in visited:
            continue

        visited.add(current)
        expanded.append(current)

        print("Expanded:", current)

        if current == goal:

            path = get_path(parent, goal)

            # Calculate cost of the selected DFS path
            total_cost = 0

            for i in range(len(path) - 1):

                u = path[i]
                v = path[i + 1]

                for neighbor, cost in graph[u]:

                    if neighbor == v:
                        total_cost += cost
                        break

            print("\nDFS Expanded Nodes:", expanded)
            print("DFS Solution Path:", path)
            print("Total Path Cost:", total_cost)

            return

        # Reverse insertion to visit leftmost child first
        for neighbor, cost in reversed(graph[current]):

            if neighbor not in visited:
                if neighbor not in parent:
                    parent[neighbor] = current

                stack.append(neighbor)

    print("Goal not found")


# ---------------- UCS ----------------

def ucs(graph, start, goal):

    # Priority queue: (path cost, node)
    pq = [(0, start)]

    parent = {start: None}

    best_cost = {start: 0}

    visited = set()

    expanded = []

    while pq:

        current_cost, current = heapq.heappop(pq)

        # Ignore outdated queue entries
        if current_cost != best_cost[current]:
            continue

        if current in visited:
            continue

        visited.add(current)
        expanded.append(current)

        print("Expanded:", current,
              "Cost:", current_cost)

        # Goal test when removed from priority queue
        if current == goal:

            path = get_path(parent, goal)

            print("\nUCS Expanded Nodes:", expanded)
            print("UCS Solution Path:", path)
            print("Total Path Cost:", current_cost)

            return

        # Expand neighbours
        for neighbor, weight in graph[current]:

            new_cost = current_cost + weight

            if new_cost < best_cost.get(neighbor, float("inf")):

                best_cost[neighbor] = new_cost

                parent[neighbor] = current

                heapq.heappush(
                    pq, (new_cost, neighbor)
                )

    print("Goal not found")


# ---------------- MAIN ----------------

def main():

    try:

        graph = create_graph()

        display_graph(graph)

        start = input("\nEnter start node: ")
        goal = input("Enter goal node: ")

        if start not in graph or goal not in graph:
            print("Invalid start/goal")
            return

        print("\n1. Depth First Search (DFS)")
        print("2. Uniform Cost Search (UCS)")

        choice = input("Enter choice: ")

        if choice == "1":
            dfs(graph, start, goal)

        elif choice == "2":
            ucs(graph, start, goal)

        else:
            print("Invalid choice")

    except ValueError as e:
        print("Input Error:", e)


if __name__ == "__main__":
    main()
