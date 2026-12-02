WINNING_COMBINATIONS = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
]


def print_board(board):
    print()
    for i in range(3):
        print(" " + " | ".join(board[i * 3:i * 3 + 3]))
        if i < 2:
            print("---+---+---")
    print()


def is_valid_move(board, move):
    if not move or not move.isdigit():
        return False

    position = int(move) - 1
    if position < 0 or position > 8:
        return False

    return board[position] == str(position + 1)


def check_winner(board, player):
    for combo in WINNING_COMBINATIONS:
        if all(board[i] == player for i in combo):
            return True
    return False


def play_game():
    board = [str(i) for i in range(1, 10)]
    current_player = "X"

    print("=== TIC-TAC-TOE ===")
    print("Choose a number from 1 to 9 to place your mark.")

    while True:
        print_board(board)

        move = input(f"Player {current_player}, enter your move: ")

        if not is_valid_move(board, move):
            print("Invalid move! Choose an available number.")
            continue

        position = int(move) - 1
        board[position] = current_player

        if check_winner(board, current_player):
            print_board(board)
            print(f"Player {current_player} wins! 🎉")
            break

        if all(cell in ["X", "O"] for cell in board):
            print_board(board)
            print("It's a draw! 🤝")
            break

        current_player = "O" if current_player == "X" else "X"


if __name__ == "__main__":
    play_game()
    