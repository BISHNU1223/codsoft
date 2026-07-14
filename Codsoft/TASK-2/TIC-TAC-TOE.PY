import math

# Display board
def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 5)

# Check winner
def check_winner(board):
    # Rows
    for row in board:
        if row[0] == row[1] == row[2] and row[0] != " ":
            return row[0]
    # Columns
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != " ":
            return board[0][col]
    # Diagonals
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != " ":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != " ":
        return board[0][2]
    return None

# Empty cells
def empty_cells(board):
    return [(i, j) for i in range(3) for j in range(3) if board[i][j] == " "]

# Minimax algorithm
def minimax(board, depth, is_maximizing):
    winner = check_winner(board)
    if winner == "O": return 1
    if winner == "X": return -1
    if not empty_cells(board): return 0

    if is_maximizing:
        best_score = -math.inf
        for (i, j) in empty_cells(board):
            board[i][j] = "O"
            score = minimax(board, depth + 1, False)
            board[i][j] = " "
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for (i, j) in empty_cells(board):
            board[i][j] = "X"
            score = minimax(board, depth + 1, True)
            board[i][j] = " "
            best_score = min(score, best_score)
        return best_score

# AI move
def ai_move(board):
    best_score = -math.inf
    move = None
    for (i, j) in empty_cells(board):
        board[i][j] = "O"
        score = minimax(board, 0, False)
        board[i][j] = " "
        if score > best_score:
            best_score = score
            move = (i, j)
    return move

# Main game loop
board = [[" " for _ in range(3)] for _ in range(3)]
print("Tic-Tac-Toe: You are X, AI is O")

while True:
    print_board(board)
    if not empty_cells(board) or check_winner(board):
        break

    # Human move
    x, y = map(int, input("Enter row and column (0-2): ").split())
    if board[x][y] == " ":
        board[x][y] = "X"
    else:
        print("Invalid move, try again.")
        continue

    if check_winner(board) or not empty_cells(board):
        break

    # AI move
    move = ai_move(board)
    if move:
        board[move[0]][move[1]] = "O"

winner = check_winner(board)
print_board(board)
if winner:
    print("Winner:", winner)
else:
    print("It's a draw!")