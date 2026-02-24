import math

X = 'X'
O = 'O'
EMPTY = ' '

def is_terminal(board):
    return get_utility(board) != 0 or all(cell != EMPTY for row in board for cell in row)

def get_utility(board):
    for line in get_lines(board):
        if line.count(X) == 3:
            return 1  # X wins
        elif line.count(O) == 3:
            return -1  # O wins
    return 0  # No winner

def get_lines(board):
    lines = []
    lines.extend(board)  # Rows
    lines.extend([[board[i][j] for i in range(3)] for j in range(3)])  # Columns
    lines.append([board[i][i] for i in range(3)])  # Main diagonal
    lines.append([board[i][2-i] for i in range(3)])  # Anti-diagonal
    return lines

def minimax(board, is_maximizing):
    if is_terminal(board):
        return get_utility(board)

    if is_maximizing:
        max_eval = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == EMPTY:
                    board[i][j] = X
                    eval = minimax(board, False)
                    board[i][j] = EMPTY
                    max_eval = max(max_eval, eval)
        return max_eval
    else:
        min_eval = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == EMPTY:
                    board[i][j] = O
                    eval = minimax(board, True)
                    board[i][j] = EMPTY
                    min_eval = min(min_eval, eval)
        return min_eval

def find_best_move(board):
    best_move = (-1, -1)
    best_value = -math.inf

    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                board[i][j] = X
                move_value = minimax(board, False)
                board[i][j] = EMPTY
                if move_value > best_value:
                    best_value = move_value
                    best_move = (i, j)
    return best_move

def play_game():
    board = [[EMPTY] * 3 for _ in range(3)]
    
    while True:
        print("Current board:")
        for row in board:
            print(' | '.join(row))
            print('-' * 9)

        if is_terminal(board):
            print("Game over!")
            break
        
        # X's turn (AI)
        print("X's turn (AI)")
        move = find_best_move(board)
        if move != (-1, -1):
            board[move[0]][move[1]] = X

        if is_terminal(board):
            print("Current board:")
            for row in board:
                print(' | '.join(row))
                print('-' * 9)
            print("X wins!" if get_utility(board) == 1 else "It's a draw!")
            break
        
        # O's turn (player)
        print("O's turn (player)")
        while True:
            try:
                row, col = map(int, input("Enter your move (row and column 0-2): ").split())
                if board[row][col] == EMPTY:
                    board[row][col] = O
                    break
                else:
                    print("Invalid move. Try again.")
            except (ValueError, IndexError):
                print("Invalid input. Please enter two integers between 0 and 2.")

        if is_terminal(board):
            print("Current board:")
            for row in board:
                print(' | '.join(row))
                print('-' * 9)
            print("O wins!" if get_utility(board) == -1 else "It's a draw!")
            break

play_game()
