
winning_combinations = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],
    [0, 3, 6], [1, 4, 7], [2, 5, 8],
    [0, 4, 8], [2, 4, 6]
]

minimax_count = 0
alpha_beta_count = 0


# Evaluate the board
def evaluate(board):

    for combination in winning_combinations:

        a, b, c = combination

        if board[a] == board[b] == board[c] == "O":
            return 1

        if board[a] == board[b] == board[c] == "X":
            return -1

    return 0


# Minimax Algorithm
def minimax(board, is_maximizing):

    global minimax_count
    minimax_count += 1

    score = evaluate(board)

    if score != 0:
        return score

    if " " not in board:
        return 0

    if is_maximizing:

        best_score = -float("inf")

        for i in range(9):

            if board[i] == " ":

                board[i] = "O"

                score = minimax(board, False)

                board[i] = " "

                best_score = max(best_score, score)

        return best_score

    else:

        best_score = float("inf")

        for i in range(9):

            if board[i] == " ":

                board[i] = "X"

                score = minimax(board, True)

                board[i] = " "

                best_score = min(best_score, score)

        return best_score


# Find the best move using Minimax
def best_move(board):

    best_score = -float("inf")
    move = None

    for i in range(9):

        if board[i] == " ":

            board[i] = "O"

            score = minimax(board, False)

            board[i] = " "

            if score > best_score:
                best_score = score
                move = i + 1

    return move


# Alpha-Beta Pruning Algorithm
def alpha_beta(board, is_maximizing, alpha, beta):

    global alpha_beta_count
    alpha_beta_count += 1

    score = evaluate(board)

    if score != 0:
        return score

    if " " not in board:
        return 0

    if is_maximizing:

        best_score = -float("inf")

        for i in range(9):

            if board[i] == " ":

                board[i] = "O"

                score = alpha_beta(
                    board, False, alpha, beta
                )

                board[i] = " "

                best_score = max(best_score, score)

                alpha = max(alpha, best_score)

                if alpha >= beta:
                    break

        return best_score

    else:

        best_score = float("inf")

        for i in range(9):

            if board[i] == " ":

                board[i] = "X"

                score = alpha_beta(
                    board, True, alpha, beta
                )

                board[i] = " "

                best_score = min(best_score, score)

                beta = min(beta, best_score)

                if alpha >= beta:
                    break

        return best_score


# Find the best move using Alpha-Beta
def best_move_alpha_beta(board):

    best_score = -float("inf")
    move = None

    alpha = -float("inf")
    beta = float("inf")

    for i in range(9):

        if board[i] == " ":

            board[i] = "O"

            score = alpha_beta(
                board, False, alpha, beta
            )

            board[i] = " "

            if score > best_score:
                best_score = score
                move = i + 1

            alpha = max(alpha, best_score)

    return move
