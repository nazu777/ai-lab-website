
# ============================================================
# LAB PROGRAM 1: IMPLEMENT TIC TAC TOE GAME
# Supports:
# 1. Player vs Player
# 2. Player vs Robot (using Minimax Algorithm)
#
# INPUT:
# Select game mode (1 or 2).
# Enter cell numbers from 1 to 9 to make a move.
#
# OUTPUT:
# Displays the board after every move and announces
# the winner or draw.
# ============================================================


# Display the board with cell numbers for empty positions
def display_board(board):
    print()
    print(" {} | {} | {} ".format(board[0], board[1], board[2]))
    print("---+---+---")
    print(" {} | {} | {} ".format(board[3], board[4], board[5]))
    print("---+---+---")
    print(" {} | {} | {} ".format(board[6], board[7], board[8]))
    print()


# Check whether a player has won
def check_winner(board, player):
    winning_positions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Columns
        (0, 4, 8), (2, 4, 6)              # Diagonals
    ]

    for a, b, c in winning_positions:
        if board[a] == board[b] == board[c] == player:
            return True

    return False


# Check whether all cells are occupied
def check_draw(board):
    return all(cell in ["X", "O"] for cell in board)


# Take a valid move from a human player
def player_move(board, player):
    while True:
        try:
            position = int(input(f"Player {player}, enter position (1-9): "))

            if position < 1 or position > 9:
                print("Invalid position! Enter a number from 1 to 9.")
            elif board[position - 1] in ["X", "O"]:
                print("Cell already occupied! Choose another.")
            else:
                board[position - 1] = player
                break

        except ValueError:
            print("Please enter a valid integer.")


# Minimax algorithm: finds the best possible move for the robot
def minimax(board, is_robot_turn):
    if check_winner(board, "O"):
        return 1

    if check_winner(board, "X"):
        return -1

    if check_draw(board):
        return 0

    if is_robot_turn:
        best_score = -float("inf")

        for i in range(9):
            if board[i] not in ["X", "O"]:
                board[i] = "O"

                score = minimax(board, False)

                board[i] = str(i + 1)  # Undo the move
                best_score = max(best_score, score)

        return best_score

    else:
        best_score = float("inf")

        for i in range(9):
            if board[i] not in ["X", "O"]:
                board[i] = "X"

                score = minimax(board, True)

                board[i] = str(i + 1)  # Undo the move
                best_score = min(best_score, score)

        return best_score


# Robot selects the move with the highest Minimax score
def robot_move(board):
    best_score = -float("inf")
    best_move = -1

    for i in range(9):
        if board[i] not in ["X", "O"]:
            board[i] = "O"

            score = minimax(board, False)

            board[i] = str(i + 1)  # Restore the board

            if score > best_score:
                best_score = score
                best_move = i

    if best_move != -1:
        board[best_move] = "O"
        print(f"Robot chooses position {best_move + 1}")


# Main function: controls both game modes
def main():
    print("========== TIC-TAC-TOE ==========")
    print("1. Player vs Player")
    print("2. Player vs Robot")

    while True:
        try:
            mode = int(input("Choose game mode (1 or 2): "))

            if mode in [1, 2]:
                break

            print("Please choose 1 or 2.")

        except ValueError:
            print("Enter a valid number.")

    # Initialize board with positions 1 to 9
    board = [str(i) for i in range(1, 10)]

    current_player = "X"

    display_board(board)

    # Continue until someone wins or the board is full
    while True:

        # Human move
        if current_player == "X" or mode == 1:
            player_move(board, current_player)

        # Robot move
        else:
            robot_move(board)

        display_board(board)

        # Check winner
        if check_winner(board, current_player):
            if mode == 2 and current_player == "O":
                print("Robot wins!")
            else:
                print(f"Player {current_player} wins!")
            break

        # Check draw
        if check_draw(board):
            print("Game Draw!")
            break

        # Switch turns
        current_player = "O" if current_player == "X" else "X"


# Program execution starts here
if __name__ == "__main__":
    main()
