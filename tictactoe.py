"""Tic Tac Toe - two player console game."""


def print_board(board):
    print()
    for i in range(3):
        row = board[i * 3 : i * 3 + 3]
        print(" " + " | ".join(row))
        if i < 2:
            print("---+---+---")
    print()


def check_winner(board):
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
        (0, 4, 8), (2, 4, 6),             # diagonals
    ]
    for a, b, c in wins:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None


def get_move(board, player):
    while True:
        choice = input(f"Player {player}, pick a square (1-9): ").strip()
        if not choice.isdigit() or not 1 <= int(choice) <= 9:
            print("Enter a number from 1 to 9.")
            continue
        idx = int(choice) - 1
        if board[idx] != " ":
            print("That square is taken. Try again.")
            continue
        return idx


def main():
    board = [" "] * 9
    print("Squares are numbered 1-9, left to right, top to bottom.")
    print(" 1 | 2 | 3\n---+---+---\n 4 | 5 | 6\n---+---+---\n 7 | 8 | 9")

    player = "X"
    for turn in range(9):
        idx = get_move(board, player)
        board[idx] = player
        print_board(board)

        winner = check_winner(board)
        if winner:
            print(f"Player {winner} wins!")
            return

        player = "O" if player == "X" else "X"

    print("It's a draw!")


if __name__ == "__main__":
    main()