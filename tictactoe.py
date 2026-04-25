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

# --- Core Game Functions ---

def player(board):
    """
    Returns the player whose turn it is ('X' or 'O').
    X moves first.
    """
    x_count = sum(row.count(X) for row in board)
    o_count = sum(row.count(O) for row in board)
    
    # X always starts, so if counts are equal, it's X's turn
    if x_count <= o_count:
        return X
    else:
        return O

def actions(board):
    """
    Returns a set of all possible actions (tuples i, j) 
    available on the board.
    """
    possible_moves = set()
    for r in range(3):
        for c in range(3):
            if board[r][c] == EMPTY:
                possible_moves.add((r, c))
    return possible_moves

def result(board, action):
    """
    Returns the NEW board state that results from taking `action` on `board`.
    
    Constraints:
    - Does NOT modify the original board (Deep Copy).
    - Raises InvalidActionException if action is not valid.
    """
    r, c = action
    
    # Validate: Check if the cell is actually empty
    # (The 'actions' function guarantees valid coordinates, but we validate cell state)
    if board[r][c] != EMPTY:
        raise InvalidActionException(f"Cell ({r}, {c}) is not empty.")
    
    # Deep copy the board to ensure original is not modified
    new_board = copy.deepcopy(board)
    
    # Apply the move for the player whose turn it is
    current_player = player(board)
    new_board[r][c] = current_player
    
    return new_board

def winner(board):
    """
    Returns the winner of the board ('X', 'O', or None).
    Checks for three-in-a-row horizontally, vertically, or diagonally.
    """
    # Check rows
    for row in board:
        if row[0] != EMPTY and row[0] == row[1] == row[2]:
            return row[0]
    
    # Check columns
    for c in range(3):
        if board[0][c] != EMPTY and board[0][c] == board[1][c] == board[2][c]:
            return board[0][c]
    
    # Check diagonals
    if board[0][0] != EMPTY and board[0][0] == board[1][1] == board[2][2]:
        return board[0][0]
    if board[0][2] != EMPTY and board[0][2] == board[1][1] == board[2][0]:
        return board[0][2]
        
    return None

def terminal(board):
    """
    Returns True if the game is over (winner found or board full).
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
    Returns the optimal action for the player whose turn it is.
    Uses the Minimax algorithm to determine the best move.
    Returns None if the board is already terminal.
    """
    # Base Case: If game is over, no move can be taken
    if terminal(board):
        return None

    # Determine current player
    current_player = player(board)
    
    # Get available actions
    available_actions = actions(board)
    
    # If no moves (shouldn't happen if not terminal, but safe coding)
    if not available_actions:
        return None

    best_action = None
    
    # Initialize best score based on player type
    if current_player == X:
        # X wants to MAXIMIZE utility
        best_score = -float('inf')
        is_maximizing = True
    else:
        # O wants to MINIMIZE utility (from X's perspective)
        best_score = float('inf')
        is_maximizing = False

    for action in available_actions:
        # 1. Simulate the action (get new board state)
        new_board_state = result(board, action)
        
        # 2. Recursive Step: Get the utility value of this resulting state
        # We use a helper recursive function to separate 'finding action' from 'evaluating value'
        value = _minimax_recursive_helper(new_board_state)
        
        # 3. Update best action
        if is_maximizing:
            if value > best_score:
                best_score = value
                best_action = action
        else:
            if value < best_score:
                best_score = value
                best_action = action
                
    return best_action

def _minimax_recursive_helper(board):
    """
    Recursive helper that returns the UTILITY value of a state.
    This separates the logic of finding a move (minimax) vs evaluating a state.
    """
    if terminal(board):
        return utility(board)
    
    current_player = player(board)
    available_actions = actions(board)
    
    if current_player == X:
        max_score = -float('inf')
        for action in available_actions:
            new_board_state = result(board, action)
            score = _minimax_recursive_helper(new_board_state)
            if score > max_score:
                max_score = score
        return max_score
    else:
        min_score = float('inf')
        for action in available_actions:
            new_board_state = result(board, action)
            score = _minimax_recursive_helper(new_board_state)
            if score < min_score:
                min_score = score
        return min_score

# --- Visualization / Testing Helpers ---

def print_board(board):
    """Displays the board in ASCII format."""
    print("\n-------------")
    for row in board:
        print(f"| {row[0]} | {row[1]} | {row[2]} |")
        print("-------------")

def run_game_interface():
    """
    A simple text-based runner to test the AI against a human.
    """
    # Initial empty board
    board = [[EMPTY, EMPTY, EMPTY], 
              [EMPTY, EMPTY, EMPTY], 
              [EMPTY, EMPTY, EMPTY]]
              
    print("Tic-Tac-Toe AI (Minimax)")
    print("You are playing as X. The AI plays as O.")
    print("Enter moves as 'row col' (e.g., 0 0 for top-left).")
    
    while not terminal(board):
        print_board(board)
        
        if player(board) == X:
            # Human Turn
            valid = False
            while not valid:
                user_input = input("Your move (row col): ").strip()
                try:
                    if not user_input: 
                        return # Exit if empty input
                    
                    r, c = map(int, user_input.split())
                    action = (r, c)
                    
                    # Validate move
                    if action in actions(board):
                        board = result(board, action)
                        valid = True
                    else:
                        print("Invalid move (cell occupied or out of bounds). Try again.")
                except (ValueError, IndexError, InvalidActionException):
                    print("Invalid input. Use integers 0-2 separated by space.")
        else:
            # AI Turn
            print("AI is thinking...")
            ai_move = minimax(board)
            if ai_move:
                r, c = ai_move
                print(f"AI plays: {r} {c}")
                board = result(board, ai_move)
            else:
                # This should ideally not happen if game isn't terminal
                print("AI has no moves.")
                break

    # Game Over
    print_board(board)
    w = winner(board)
    if w:
        print(f"Game Over! The winner is {w}.")
    else:
        print("Game Over! It's a tie.")

if __name__ == "__main__":
    run_game_interface()
