
# ============================================================
# LAB PROGRAM 5: IMPLEMENT VACUUM CLEANER AGENT
#
# ALGORITHM: Simple Reflex Agent
#
# INPUT:
# Enter number of rooms.
# Enter CLEAN or DIRTY status of each room.
# Enter starting position of the agent.
#
# OUTPUT:
# Displays environment, agent position and actions.
# Continues cleaning until all rooms are clean.
#
# ACTIONS:
# SUCK  - Clean the current room.
# RIGHT - Move to the right room.
# LEFT  - Move to the left room.
# NO-OP - Stop when all rooms are clean.
# ============================================================


# ---------------- CREATE ENVIRONMENT ----------------

def create_environment():

    n = int(input("Enter number of rooms: "))

    if n <= 0:
        raise ValueError("Number of rooms must be positive.")

    rooms = []

    print("\nEnter room status (CLEAN / DIRTY):")

    for i in range(n):

        while True:

            status = input(f"Room {i + 1}: ").strip().upper()

            if status in ["CLEAN", "DIRTY"]:
                rooms.append(status)
                break

            print("Invalid status! Enter CLEAN or DIRTY.")

    return rooms


# ---------------- DISPLAY ENVIRONMENT ----------------

def display_environment(rooms, position):

    print("\n========== VACUUM ENVIRONMENT ==========")

    for i in range(len(rooms)):

        # Show agent position
        if i == position:
            print(f"| AGENT ({rooms[i]}) |", end=" ")
        else:
            print(f"| {rooms[i]} |", end=" ")

    print("\n========================================")


# ---------------- CHECK ENVIRONMENT ----------------

def all_clean(rooms):

    # Return True if every room is clean
    return all(status == "CLEAN" for status in rooms)


# ---------------- SUCK ACTION ----------------

def suck(rooms, position):

    print("Current room is DIRTY.")
    print("Action: SUCK")

    # Clean the current room
    rooms[position] = "CLEAN"


# ---------------- MOVEMENT ACTION ----------------

def move_agent(position, direction, n):

    # Move right if possible
    if direction == "RIGHT":

        if position < n - 1:
            position += 1
        else:
            direction = "LEFT"
            position -= 1

    # Move left if possible
    else:

        if position > 0:
            position -= 1
        else:
            direction = "RIGHT"
            position += 1

    return position, direction


# ---------------- VACUUM CLEANER AGENT ----------------

def vacuum_agent(rooms, position):

    direction = "RIGHT"

    steps = 0

    print("\nInitial Environment:")
    display_environment(rooms, position)

    # Continue until all rooms are clean
    while not all_clean(rooms):

        steps += 1

        print(f"\nStep {steps}:")

        # If current room is dirty, clean it
        if rooms[position] == "DIRTY":

            suck(rooms, position)

        # Otherwise move to another room
        else:

            print("Current room is CLEAN.")

            old_position = position

            position, direction = move_agent(
                position, direction, len(rooms)
            )

            if position > old_position:
                print("Action: RIGHT")
            else:
                print("Action: LEFT")

        # Display environment after every action
        display_environment(rooms, position)

    # Stop when all rooms are clean
    print("\nAll rooms are CLEAN!")
    print("Action: NO-OP")

    print("\n========== FINAL RESULT ==========")

    display_environment(rooms, position)

    print("Total actions performed:", steps)
    print("Environment cleaned successfully!")


# ---------------- MAIN FUNCTION ----------------

def main():

    print("========== VACUUM CLEANER AGENT ==========")

    try:

        # Create environment
        rooms = create_environment()

        # Take starting position
        n = len(rooms)

        while True:

            try:

                position = int(
                    input(f"\nEnter starting room (1-{n}): ")
                )

                if 1 <= position <= n:
                    position -= 1
                    break

                print("Invalid position!")

            except ValueError:
                print("Enter a valid integer.")

        # Run vacuum cleaner agent
        vacuum_agent(rooms, position)

    except ValueError as e:

        print("Input Error:", e)


# Program execution starts here
if __name__ == "__main__":
    main()
