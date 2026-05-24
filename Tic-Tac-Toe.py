# Tic Tac Toe Game in Python

# Function to print the board
def print_board(board):
    print("\n")
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

# Function to check winner
def check_winner(board, player):

    # Check rows
    for row in board:
        if all(cell == player for cell in row):
            return True

    # Check columns
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True

    # Check diagonals
    if all(board[i][i] == player for i in range(3)):
        return True

    if all(board[i][2 - i] == player for i in range(3)):
        return True

    return False

# Function to check draw
def check_draw(board):
    for row in board:
        if " " in row:
            return False
    return True

# Main game function
def tic_tac_toe():

    # Create empty board
    board = [[" " for _ in range(3)] for _ in range(3)]

    # First player
    current_player = "X"

    while True:
        print_board(board)

        print(f"Player {current_player}'s turn")

        try:
            row = int(input("Enter row (0, 1, 2): "))
            col = int(input("Enter column (0, 1, 2): "))

            # Check valid move
            if board[row][col] != " ":
                print("Cell already occupied! Try again.")
                continue

            # Place move
            board[row][col] = current_player

            # Check winner
            if check_winner(board, current_player):
                print_board(board)
                print(f"Player {current_player} wins!")
                break

            # Check draw
            if check_draw(board):
                print_board(board)
                print("It's a draw!")
                break

            # Switch player
            current_player = "O" if current_player == "X" else "X"

        except (ValueError, IndexError):
            print("Invalid input! Enter numbers between 0 and 2.")

# Start the game
tic_tac_toe()
