
class TicTacToe:

    def __init__(self):
        self.board = [" " for i in range(9)]

    def display_board(self):
        print()

        for i in range(0, 9, 3):
            print(" " + " | ".join(self.board[i:i+3]))

            if i < 6:
                print("---+---+---")

        print()

    def make_move(self, position, player):

        if 1 <= position <= 9:

            if self.board[position - 1] == " ":
                self.board[position - 1] = player
                return True

        return False

    def check_winner(self):

        winning_combinations = [
            [0, 1, 2],
            [3, 4, 5],
            [6, 7, 8],
            [0, 3, 6],
            [1, 4, 7],
            [2, 5, 8],
            [0, 4, 8],
            [2, 4, 6]
        ]

        for combination in winning_combinations:

            a, b, c = combination

            if (self.board[a] == self.board[b] == self.board[c]
                    and self.board[a] != " "):

                return self.board[a]

        return None

    def check_draw(self):
        return " " not in self.board

    def reset_board(self):
        self.board = [" " for i in range(9)]
