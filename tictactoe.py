import copy
import sys

# --- Constants ---
X = "X"
O = "O"
EMPTY = " "

class InvalidActionException(Exception):
    """
    Custom exception raised when an invalid move is attempted.
    """
    pass

# --- Core Game Logic Functions ---

def player(board):
    """
    Returns the player whose turn it is (either 'X' or 'O').
    X moves first. Subsequently, the player alternates with each additional move.
    """
    x_count = sum(row.count(X) for row in board)
    o_count = sum(row.count(O) for row in board)
    
    # If counts are equal, it's X's turn (since X starts)
    if x_count <= o_count:
        return X
    else:
        return O

def actions(board):
    """
    Returns a set of all possible actions (tuples i, j) that can be taken on the board.
    Possible moves are any cells on the board that do not already have an X or an O in them.
    """
    possible_moves = set()
    for r in range(3):
        for c in range(3):
            if board[r][c] == EMPTY:
                possible_moves.add((r, c))
    return possible_moves

def result(board, action):
    """
    Returns a new board state without modifying the original board.
    If action is not a valid action for the board, raises an InvalidActionException.
    
    This function uses deepcopy to ensure the original input board is left unmodified.
    """
    r, c = action
    
    # Validate board boundaries (0-2) and occupancy
    # Although actions() returns valid moves, we validate state here for robustness
    if not (0 <= r <= 2 and 0 <= c <= 2):
        raise InvalidActionException(f"Action coordinates {action} out of bounds.")
        
    if board[r][c] != EMPTY:
        raise InvalidActionException(f"Cell ({r}, {c}) is already occupied.")

    # Create a deep copy of the board
    new_board = copy.deepcopy(board)
    
    # Determine who is moving
    current_player = player(board)
    
    # Place the mark
    new_board[r][c] = current_player
    
    return new_board

def winner(board):
    """
    Returns the winner of the board if there is one.
    X or O if they have won, None otherwise.
    """
    # Check Rows
    for row in board:
        if row[0] != EMPTY and row[0] == row[1] == row[2]:
            return row[0]
            
    # Check Columns
    for c in range(3):
        if board[0][c] != EMPTY and board[0][c] == board[1][c] == board[2][c]:
            return board[0][c]
            
    # Check Diagonals
    if board[0][0] != EMPTY and board[0][0] == board[1][1] == board[2][2]:
        return board[0][0]
    if board[0][2] != EMPTY and board[0][2] == board[1][1] == board[2][0]:
        return board[0][2]
            
    return None

def terminal(board):
    """
    Returns a boolean indicating whether the game is over.
    True if someone won or board is full. False otherwise.
    """
    if winner(board) is not None:
        return True
        
    # Check for empty cells
    for row in board:
        if EMPTY in row:
            return False
            
    return True

def utility(board):
    """
    Returns the utility of the board.
    +1 for X win, -1 for O win, 0 for tie.
    """
    w = winner(board)
    if w == X:
        return 1
    elif w == O:
        return -1
    else:
        return 0

def minimax(board):
    """
    Returns the optimal move for the player to move on that board.
    If multiple moves are equally optimal, any of those moves is acceptable.
    If the board is terminal, returns None.
    """
    # Base Case: If game is over, no move can be taken
    if terminal(board):
        return None
    
    current_player = player(board)
    available_actions = actions(board)
    
    best_action = None
    
    # Determine if we are maximizing (X) or minimizing (O)
    if current_player == X:
        best_score = -float('inf') # Maximizing
        is_maximizing = True
    else:
        best_score = float('inf')  # Minimizing
        is_maximizing = False
        
    # Iterate through all possible actions
    for action in available_actions:
        # Get the resulting board state for this action
        # Note: result() creates a new board, so we don't modify the original
        new_board_state = result(board, action)
        
        # Recursively calculate the value of this resulting state
        value = _minimax_value(new_board_state)
        
        # Update best action based on whether we are Max or Min
        if is_maximizing:
            if value > best_score:
                best_score = value
                best_action = action
        else:
            if value < best_score:
                best_score = value
                best_action = action
                
    return best_action

def _minimax_value(board):
    """
    Helper function to calculate the value of a board state recursively.
    This separates the logic of finding a move from evaluating a state.
    """
    if terminal(board):
        return utility(board)
    
    current_player = player(board)
    available_actions = actions(board)
    
    if current_player == X:
        max_score = -float('inf')
        for action in available_actions:
            new_board_state = result(board, action)
            score = _minimax_value(new_board_state)
            if score > max_score:
                max_score = score
        return max_score
    else:
        min_score = float('inf')
        for action in available_actions:
            new_board_state = result(board, action)
            score = _minimax_value(new_board_state)
            if score < min_score:
                min_score = score
        return min_score
