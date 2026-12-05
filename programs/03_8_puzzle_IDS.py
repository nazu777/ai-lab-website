
# ============================================================
# LAB PROGRAM 3: SOLVE 8 PUZZLE  IDS
#
# ALGORITHM: Iterative Deepening Search (IDS)
#
# INPUT:
# Enter initial state and goal state as 9 numbers.
# Use 0 to represent the blank space.
#
# OUTPUT:
# Displays the solution path, depth limit and nodes explored.
#
# IDS repeatedly performs Depth Limited Search (DLS)
# with increasing depth limits until the goal is found.
# ============================================================


# Display the puzzle as a 3x3 board
def display_board(state):
    print("+---+---+---+")
    for i in range(0, 9, 3):
        row = ""

        for j in range(i, i + 3):
            if state[j] == 0:
                row += "|   "
            else:
                row += f"| {state[j]} "

        print(row + "|")
        print("+---+---+---+")


# Take and validate input from user
def take_input(message):
    while True:
        try:
            state = tuple(map(int, input(message).split()))

            if len(state) != 9:
                print("Enter exactly 9 numbers.")
                continue

            if set(state) != set(range(9)):
                print("Enter each number from 0 to 8 exactly once.")
                continue

            return state

        except ValueError:
            print("Invalid input! Enter integers separated by spaces.")


# Check whether the puzzle is solvable
def is_solvable(initial, goal):

    # Assign each tile its position in the goal state
    goal_order = {
        tile: index
        for index, tile in enumerate(goal)
        if tile != 0
    }

    # Convert initial state into goal-relative order
    sequence = [
        goal_order[tile]
        for tile in initial
        if tile != 0
    ]

    # Count inversions
    inversions = 0

    for i in range(len(sequence)):
        for j in range(i + 1, len(sequence)):
            if sequence[i] > sequence[j]:
                inversions += 1

    # Inversion parity must be even for a 3x3 puzzle
    return inversions % 2 == 0


# Generate all valid neighboring states
def get_neighbors(state):

    neighbors = []

    # Locate blank tile
    zero = state.index(0)

    row = zero // 3
    col = zero % 3

    # Possible movements of blank tile
    moves = [
        (-1, 0, "Up"),
        (1, 0, "Down"),
        (0, -1, "Left"),
        (0, 1, "Right")
    ]

    for dr, dc, direction in moves:

        new_row = row + dr
        new_col = col + dc

        # Check board boundaries
        if 0 <= new_row < 3 and 0 <= new_col < 3:

            new_position = new_row * 3 + new_col

            # Swap blank tile with adjacent tile
            new_state = list(state)

            new_state[zero], new_state[new_position] = (
                new_state[new_position], new_state[zero]
            )

            neighbors.append((tuple(new_state), direction))

    return neighbors


# Depth Limited Search (DLS)
def dls(current, goal, depth_limit, path, visited, counter):

    # Count the current node being explored
    counter[0] += 1

    # Check whether goal is reached
    if current == goal:
        return True

    # Stop expanding when depth limit is reached
    if len(path) - 1 == depth_limit:
        return False

    # Explore neighboring states
    for next_state, direction in get_neighbors(current):

        # Avoid states already present in current path
        if next_state not in visited:

            visited.add(next_state)

            # Store state and movement information
            path.append((next_state, direction))

            # Recursively explore the next state
            if dls(
                next_state, goal, depth_limit,
                path, visited, counter
            ):
                return True

            # Backtrack if solution is not found
            path.pop()
            visited.remove(next_state)

    return False


# Iterative Deepening Search
def ids(initial, goal):

    total_nodes = 0
    depth_limit = 0

    # Increase depth limit after every unsuccessful search
    while True:

        print(f"\nSearching with depth limit: {depth_limit}")

        # Initialize path and visited set for this iteration
        path = [(initial, None)]
        visited = {initial}
        counter = [0]

        # Perform Depth Limited Search
        found = dls(
            initial, goal, depth_limit,
            path, visited, counter
        )

        total_nodes += counter[0]

        print("Nodes explored at this limit:", counter[0])

        if found:
            solution = path.copy()
            return solution, depth_limit, total_nodes

        # If all possible states have been exhausted,
        # there is no solution within the reachable state space.
        if depth_limit >= 31:
            return None, depth_limit, total_nodes

        # Increase depth limit
        depth_limit += 1


# Main function
def main():

    print("========== 8 PUZZLE USING IDS ==========")
    print("Enter numbers 0 to 8 separated by spaces.")
    print("0 represents the blank space.\n")

    # Accept initial and goal states
    initial = take_input("Enter initial state: ")
    goal = take_input("Enter goal state: ")

    print("\nInitial State:")
    display_board(initial)

    print("Goal State:")
    display_board(goal)

    # Check solvability
    if not is_solvable(initial, goal):
        print("Puzzle is NOT solvable.")
        return

    # Handle case where initial state is already the goal
    if initial == goal:
        print("\nInitial state is already the goal state!")
        print("Number of moves: 0")
        display_board(initial)
        return

    print("\nStarting Iterative Deepening Search...")

    # Execute IDS
    solution, depth, total_nodes = ids(initial, goal)

    if solution is None:
        print("No solution found within the search limit.")
        print("Total nodes explored:", total_nodes)
        return

    # Display solution
    print("\n========== SOLUTION FOUND ==========")

    print("Depth at which goal was found:", depth)
    print("Number of moves:", len(solution) - 1)
    print("Total nodes explored:", total_nodes)

    print("\nSolution Path:")

    for step, (state, direction) in enumerate(solution):

        print(f"\nStep {step}:")

        display_board(state)

        if direction is not None:
            print("Blank moved:", direction)


# Program execution starts here
if __name__ == "__main__":
    main()
