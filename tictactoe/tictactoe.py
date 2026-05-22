"""
Tic Tac Toe Player
"""

import math
import copy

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
    empty_count = sum(row.count(EMPTY) for row in board)
    return X if empty_count % 2 == 1 else O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    ret = set()
    for i, row in enumerate(board):
        for j, cell in enumerate(row):
            if cell == EMPTY:
                ret.add((i, j))
    return ret


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    i, j = action
    if i < 0 or j < 0 or i > 2 or j > 2 or board[i][j] != EMPTY:
        raise ValueError(f"action is not valid i:{i}, j:{j}")
    new_board = copy.deepcopy(board)
    new_board[i][j] = player(board)
    return new_board


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    # 检查行是否有胜者
    for i in range(3):
        if board[i][0] != EMPTY and all(board[i][j] == board[i][0] for j in range(3)):
            return board[i][0]
    # 检查列是否有胜者
    for j in range(3):
        if board[0][j] != EMPTY and all(board[i][j] == board[0][j] for i in range(3)):
            return board[0][j]
    # 检查对角线是否有胜者
    if board[0][0] != EMPTY and all(board[i][i] == board[0][0] for i in range(3)):
        return board[0][0]
    if board[0][2] != EMPTY and all(board[i][2-i] == board[0][2] for i in range(3)):
        return board[0][2]
    return None


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board):
        return True
    return True if sum(row.count(EMPTY) for row in board) == 0 else False

def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    win = winner(board)
    if win == X:
        return 1
    if win == O:
        return -1
    return 0


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if terminal(board):
        return None
    best_action = None
    best_value = None
    play = player(board)
    if play == X:
        best_value = -2
    else:
        best_value = 2
    for action in actions(board):
        if play == X:
            value = minvalue(result(board, action), -2, 2)
            if best_value < value:
                best_value = value
                best_action = action
        else:
            value = maxvalue(result(board, action), -2, 2)
            if best_value > value:
                best_value = value
                best_action = action
    return best_action


def maxvalue(board, alpha, beta):
    """
    迭代返回所有结果中的最大值
    """
    v = -2
    if terminal(board):
        return utility(board)
    for action in actions(board):
        v = max(v, minvalue(result(board, action), alpha, beta))
        if v >= beta:
            return v
        alpha = max(alpha, v)
    return v


def minvalue(board, alpha, beta):
    """
    迭代返回所有结果中的最小值
    """
    v = 2
    if terminal(board):
        return utility(board)
    for action in actions(board):
        v = min(v, maxvalue(result(board, action), alpha, beta))
        if v <= alpha:
            return v
        beta = min(v, beta)
    return v