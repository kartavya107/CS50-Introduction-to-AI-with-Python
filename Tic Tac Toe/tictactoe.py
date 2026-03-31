"""
Tic Tac Toe Player
"""

import math, copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    countX, countO = 0, 0
    for i in range(3):
        for j in range(3):
            if board[i][j] == X:
                countX += 1
            elif board[i][j] == O:
                countO += 1
    
    if countX == countO:
        return X
    
    return O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    possible_moves = set()
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                possible_moves.add((i, j))
    
    return possible_moves


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    if action not in actions(board):
        raise Exception("Invalid Move")
    
    row, col = action
    new_board = copy.deepcopy(board)
    new_board[row][col] = player(board)
    
    return new_board


def checkRow(board, player):
    for i in range(3):
        if board[i][0] == player and board[i][1] == player and board[i][2] == player:
            return True
    
    return False


def checkCol(board, player):
    for i in range(3):
        if board[0][i] == player and board[1][i] == player and board[2][i] == player:
            return True
    
    return False


def checkLeftDiagonal(board, player):
    count = 0
    for i in range(3):
        for j in range(3):
            if i == j and board[i][j] == player:
                count += 1
    
    if count == 3:
        return True
    
    return False


def checkRightDiagonal(board, player):
    count = 0
    for i in range(3):
        for j in range(3):
            if 2-i == j and board[i][j] == player:
                count += 1
    
    if count == 3:
        return True

    return False


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    if checkRow(board, X) or checkCol(board, X) or checkLeftDiagonal(board, X) or checkRightDiagonal(board, X):
        return X
    if checkRow(board, O) or checkCol(board, O) or checkLeftDiagonal(board, O) or checkRightDiagonal(board, O):
        return O

    return None

def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board) is not None:
        return True
    
    for i in range(3):
        for j in range(3):
            if board[i][j] is EMPTY:
                return False
    
    return True


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    _winner = winner(board)
    if _winner == X:
        return 1
    if _winner == O:
        return -1
    
    return 0


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """

    # Check if the board is terminal
    if terminal(board) is True:
        return None
    
    _player = player(board)
    if _player == X:
        tmp = list()
        for move in actions(board):
            tmp.append((mini(result(board, move)), move))
        
        tmp.sort(key=lambda x: x[0])
        return tmp[-1][1]
    elif _player == O:
        tmp = list()
        for move in actions(board):
            tmp.append((maxi(result(board, move)), move))
        
        tmp.sort(key=lambda x: x[0])
        return tmp[0][1]


def maxi(board):
    if terminal(board) is True:
        return utility(board)
    ans = -math.inf

    possible_moves = actions(board)
    for move in possible_moves:
        ans = max(ans, mini(result(board, move)))
    
    return ans


def mini(board):
    if terminal(board) is True:
        return utility(board)
    ans = math.inf

    possible_moves = actions(board)
    for move in possible_moves:
        ans = min(ans, maxi(result(board, move)))
    
    return ans