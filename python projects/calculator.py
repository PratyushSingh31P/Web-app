import math
import random

# Constants
HUMAN = 'X'
AI = 'O'
EMPTY = ' '

# Initialize board
def init_board():
    return [[EMPTY for _ in range(3)] for _ in range(3)]

# Display board with coordinates
def print_board(board):
    print("\n   0   1   2")
    for idx, row in enumerate(board):
        print(f"{idx}  " + " | ".join(row))
        if idx < 2:
            print("  ---+---+---")
    print()

# Check if a player has won
def is_winner(board, player):
    for row in board:
        if all(s == player for s in row):
            return True
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2 - i] == player for i in range(3)):
        return True
    return False

# Check if board is full
def is_full(board):
    return all(cell != EMPTY for row in board for cell in row)

# Get available moves
def get_available_moves(board):
    return [(r, c) for r in range(3) for c in range(3) if board[r][c] == EMPTY]

# Minimax algorithm (AI logic)
def minimax(board, depth, is_maximizing):
    if is_winner(board, AI):
        return 10 - depth
    elif is_winner(board, HUMAN):
        return depth - 10
    elif is_full(board):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for r, c in get_available_moves(board):
            board[r][c] = AI
            score = minimax(board, depth + 1, False)
            board[r][c] = EMPTY
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for r, c in get_available_moves(board):
            board[r][c] = HUMAN
            score = minimax(board, depth + 1, True)
            board[r][c] = EMPTY
            best_score = min(score, best_score)
        return best_score

# Best move for AI
def best_move(board):
    best_score = -math.inf
    move = None
    for r, c in get_available_moves(board):
        board[r][c] = AI
        score = minimax(board, 0, False)
        board[r][c] = EMPTY
        if score > best_score:
            best_score = score
            move = (r, c)
    return move

# Game loop
def play_game():
    board = init_board()
    print_board(board)

    first = input("Do you want to go first? (y/n): ").lower() == 'y'
    current_player = HUMAN if first else AI

    while True:
        if current_player == HUMAN:
            try:
                row, col = map(int, input("Enter your move (row col): ").split())
                if board[row][col] != EMPTY:
                    print("Invalid move. Try again.")
                    continue
            except (ValueError, IndexError):
                print("Invalid input. Try again.")
                continue
        else:
            print("AI is making a move...")
            row, col = best_move(board)

        board[row][col] = current_player
        print_board(board)

        if is_winner(board, current_player):
            print("🎉 " + ("You win!" if current_player == HUMAN else "AI wins!"))
            break
        elif is_full(board):
            print("It's a draw!")
            break

        current_player = AI if current_player == HUMAN else HUMAN

# Run the game
if __name__ == "__main__":
    play_game()
