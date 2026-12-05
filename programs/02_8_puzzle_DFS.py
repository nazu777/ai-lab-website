
# ============================================================
# LAB PROGRAM 2: SOLVE 8 PUZZLE DFS
#
# ALGORITHM: Depth First Search (DFS)
#
# INPUT:
# Enter 9 numbers separated by spaces.
# Use 0 to represent the empty space.
# Enter both initial state and goal state.
#
# OUTPUT:
# Displays the initial state, moves taken, and final solution.
# DFS does not guarantee the shortest solution.
# ============================================================

# Display the puzzle as a 3x3 board
def display_board(state):
    print("+---+---+---+")
    for i in range(0, 9, 3):
        row = ""
        for j in range(i, i + 3):
            value = state[j]

            # Display blank space instead of 0
            if value == 0:
                row += "|   "
            else:
                row += f"| {value} "

        print(row + "|")
        print("+---+---+---+")


# Take and validate puzzle input
def take_input(message):
    while True:
        try:
            state = tuple(map(int, input(message).split()))

            # Check whether exactly 9 numbers are entered
            if len(state) != 9:
                print("Enter exactly 9 numbers.")
                continue

            # Check whether numbers 0 to 8 appear exactly once
            if set(state) != set(range(9)):
                print("Enter each number from 0 to 8 exactly once.")
                continue

            return state

        except ValueError:
            print("Invalid input! Enter integers separated by spaces.")


# Check whether the initial state can reach the given goal
def is_solvable(initial, goal):
    # Arrange tiles according to their order in the goal state
    goal_order = {
        tile: index
        for index, tile in enumerate(goal)
        if tile != 0
    }

    # Convert initial state into goal-relative ordering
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

    # For a 3x3 puzzle, inversion parity must match
    return inversions % 2 == 0


# Generate all possible next states by moving the blank tile
def get_neighbors(state):
    neighbors = []

    # Find the position of the blank tile (0)
    zero = state.index(0)
    row = zero // 3
    col = zero % 3

    # Possible blank movements: Up, Down, Left, Right
    moves = [
        (-1, 0, "Up"),
        (1, 0, "Down"),
        (0, -1, "Left"),
        (0, 1, "Right")
    ]

    for dr, dc, move_name in moves:
        new_row = row + dr
        new_col = col + dc

        # Check whether the new position is inside the board
        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_position = new_row * 3 + new_col

            # Swap blank tile with the adjacent tile
            new_state = list(state)
            new_state[zero], new_state[new_position] = (
                new_state[new_position], new_state[zero]
            )

            neighbors.append((tuple(new_state), move_name))

    return neighbors


# Reconstruct the solution path using parent information
def reconstruct_path(goal, parent):
    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = parent[current][0]

    # Reverse to get initial state to goal state
    path.reverse()
    return path


# Perform Depth First Search
def dfs(initial, goal):
    # Stack follows LIFO: Last In, First Out
    stack = [initial]

    # Store visited states to prevent repeated exploration
    visited = {initial}

    # Store parent state and move used to reach each state
    parent = {initial: (None, None)}

    nodes_explored = 0

    while stack:
        # Remove the most recently added state
        current = stack.pop()
        nodes_explored += 1

        # Check whether goal state is reached
        if current == goal:
            path = reconstruct_path(goal, parent)
            return path, nodes_explored

        # Generate all possible neighboring states
        for next_state, move in get_neighbors(current):

            if next_state not in visited:
                visited.add(next_state)

                # Save parent and movement information
                parent[next_state] = (current, move)

                # Add new state to DFS stack
                stack.append(next_state)

    # No solution found
    return None, nodes_explored


# Main function
def main():
    print("========== 8 PUZZLE USING DFS ==========")
    print("Enter numbers 0 to 8, separated by spaces.")
    print("0 represents the blank space.\n")

    # Get initial and goal configurations
    initial = take_input("Enter initial state: ")
    goal = take_input("Enter goal state: ")

    print("\nInitial State:")
    display_board(initial)

    print("Goal State:")
    display_board(goal)

    # Check whether the puzzle is solvable
    if not is_solvable(initial, goal):
        print("This puzzle is NOT solvable.")
        return

    print("Searching for solution using DFS...\n")

    # Execute DFS
    path, nodes_explored = dfs(initial, goal)

    if path is None:
        print("No solution found.")
        print("Nodes explored:", nodes_explored)
        return

    # Display solution
    print("SOLUTION FOUND!")
    print("Number of moves:", len(path) - 1)
    print("Nodes explored:", nodes_explored)

    print("\nSolution Path:")

    for step, state in enumerate(path):
        print(f"\nStep {step}:")
        display_board(state)

        if step < len(path) - 1:
            next_state = path[step + 1]
            move = dfs_move_name(state, next_state)
            print("Blank moved:", move)


# Find the direction of blank movement between two states
def dfs_move_name(current, next_state):
    zero = current.index(0)
    new_zero = next_state.index(0)

    difference = new_zero - zero

    directions = {
        -3: "Up",
        3: "Down",
        -1: "Left",
        1: "Right"
    }

    return directions[difference]


# Program execution starts here
if __name__ == "__main__":
    main()
