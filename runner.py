import tkinter as tk
from tkinter import messagebox
import sys

# Import the logic from the file containing the Minimax AI
try:
    import tictactoe
except ImportError:
    print("Error: Could not find 'tictactoe.py'. Make sure it is in the same directory.")
    sys.exit(1)

class TicTacToeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe: Human vs AI")
        self.root.resizable(False, False)

        # Game State
        self.board = [
            [" ", " ", " "],
            [" ", " ", " "],
            [" ", " ", " "]
        ]
        self.game_over = False
        self.is_ai_turn = False

        # UI Constants
        self.cell_size = 100
        self.grid_size = 3
        self.width = self.cell_size * self.grid_size
        self.height = self.cell_size * self.grid_size

        # Create Canvas
        self.canvas = tk.Canvas(
            root, 
            width=self.width, 
            height=self.height + 50, # Extra space for status text
            bg="white"
        )
        self.canvas.pack()

        # Bind mouse click
        self.canvas.bind("<Button-1>", self.on_click)

        # Initial Draw
        self.draw_grid()
        self.update_status("Your Turn (X)")

    def draw_grid(self):
        """Draws the 3x3 grid lines."""
        # Vertical lines
        for i in range(1, self.grid_size):
            x = i * self.cell_size
            self.canvas.create_line(x, 0, x, self.height, fill="black", width=3)
        
        # Horizontal lines
        for i in range(1, self.grid_size):
            y = i * self.cell_size
            self.canvas.create_line(0, y, self.width, y, fill="black", width=3)

    def draw_mark(self, row, col, player):
        """Draws X or O at the specific row and col."""
        x1 = col * self.cell_size + 20
        y1 = row * self.cell_size + 20
        x2 = (col + 1) * self.cell_size - 20
        y2 = (row + 1) * self.cell_size - 20
        
        color = "blue" if player == "X" else "red"
        
        if player == "X":
            # Draw X (two crossed lines)
            self.canvas.create_line(x1, y1, x2, y2, fill=color, width=5)
            self.canvas.create_line(x2, y1, x1, y2, fill=color, width=5)
        else:
            # Draw O (circle)
            self.canvas.create_oval(x1, y1, x2, y2, outline=color, width=5)

    def redraw_board(self):
        """Clears and redraws everything based on self.board state."""
        self.canvas.delete("all")
        self.draw_grid()
        for r in range(3):
            for c in range(3):
                if self.board[r][c] != " ":
                    self.draw_mark(r, c, self.board[r][c])

    def update_status(self, message):
        """Updates the status text at the bottom."""
        self.canvas.create_text(
            self.width / 2, 
            self.height - 25, 
            text=message, 
            font=("Arial", 16, "bold"), 
            fill="black"
        )

    def on_click(self, event):
        """Handles mouse clicks on the canvas."""
        # Prevent clicks if game is over or if it's AI's turn
        if self.game_over or self.is_ai_turn:
            return

        # Convert pixel coordinates to grid coordinates
        col = event.x // self.cell_size
        row = event.y // self.cell_size

        # Check bounds
        if not (0 <= row < 3 and 0 <= col < 3):
            return

        # Try to make the move
        action = (row, col)
        
        # Check if the move is valid using the logic from tictactoe.py
        if action in tictactoe.actions(self.board):
            try:
                # Update board state (this makes a new board state internally)
                # Note: tictactoe.result returns a NEW board object
                self.board = tictactoe.result(self.board, action)
                
                # Redraw
                self.redraw_board()
                
                # Check for win/loss
                if tictactoe.terminal(self.board):
                    self.game_over = True
                    winner = tictactoe.winner(self.board)
                    if winner:
                        msg = f"Game Over! {winner} Wins!"
                    else:
                        msg = "Game Over! It's a Tie!"
                    self.update_status(msg)
                    messagebox.showinfo("Result", msg)
                    return

                # Switch to AI turn
                self.is_ai_turn = True
                self.update_status("AI (O) is thinking...")
                self.root.after(500, self.ai_move) # Small delay for visual effect

            except tictactoe.InvalidActionException:
                # This handles cases where a cell might be occupied (double click)
                pass 
        else:
            # Invalid move (out of bounds or occupied) - usually handled by visual check
            pass

    def ai_move(self):
        """Executes the Minimax AI move."""
        if self.game_over:
            return

        # Get best move from AI logic
        ai_action = tictactoe.minimax(self.board)
        
        if ai_action:
            r, c = ai_action
            # Apply AI move
            self.board = tictactoe.result(self.board, ai_action)
            self.redraw_board()
            
            # Check for win/loss
            if tictactoe.terminal(self.board):
                self.game_over = True
                winner = tictactoe.winner(self.board)
                if winner:
                    msg = f"Game Over! {winner} Wins!"
                else:
                    msg = "Game Over! It's a Tie!"
                self.update_status(msg)
                messagebox.showinfo("Result", msg)
            else:
                self.is_ai_turn = False
                self.update_status("Your Turn (X)")
        else:
            # No moves left (shouldn't happen if terminal check passed)
            self.game_over = True
            self.update_status("Game Over! Tie")
            messagebox.showinfo("Result", "Game Over! It's a Tie!")

def run_gui():
    """Initializes the main window."""
    root = tk.Tk()
    game = TicTacToeGUI(root)
    root.mainloop()

if __name__ == "__main__":
    run_gui()
