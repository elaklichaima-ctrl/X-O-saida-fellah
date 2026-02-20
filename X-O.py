import tkinter as tk
from tkinter import messagebox


class TicTacToe:
    def __init__(self, root):
        # -------------------------
        # Phase 1: Game Initialization
        # -------------------------
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.resizable(False, False)

        self.current_player = "X"
        self.moves_left = 9
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.buttons = [[None for _ in range(3)] for _ in range(3)]

        self._build_ui()

    # -------------------------
    # Phase 3: Build GUI
    # -------------------------
    def _build_ui(self):
        container = tk.Frame(self.root, padx=16, pady=16)
        container.pack()

        title = tk.Label(container, text="Tic Tac Toe", font=("Arial", 18, "bold"))
        title.grid(row=0, column=0, columnspan=3, pady=(0, 10))

        self.status_label = tk.Label(
            container,
            text=f"Player {self.current_player}'s turn",
            font=("Arial", 12)
        )
        self.status_label.grid(row=1, column=0, columnspan=3, pady=(0, 12))

        # Board buttons
        for r in range(3):
            for c in range(3):
                btn = tk.Button(
                    container,
                    text="",
                    width=6,
                    height=3,
                    font=("Arial", 20, "bold"),
                    command=lambda row=r, col=c: self.on_click(row, col)
                )
                btn.grid(row=2 + r, column=c, padx=5, pady=5)
                self.buttons[r][c] = btn

        # Controls
        restart_btn = tk.Button(
            container,
            text="Restart",
            font=("Arial", 11),
            command=self.reset_game
        )
        restart_btn.grid(row=5, column=0, columnspan=3, pady=(12, 0), ipadx=10)

    def on_click(self, row, col):
        # Ignore clicks if cell already filled
        if self.board[row][col] != "":
            return

        # Mark board + button
        self.board[row][col] = self.current_player
        self.buttons[row][col].config(text=self.current_player, state="disabled")
        self.moves_left -= 1

        # -------------------------
        # Phase 2: Check the winner
        # -------------------------
        winner = self.check_winner()
        if winner:
            messagebox.showinfo("Game Over", f"Player {winner} wins!")
            self.disable_board()
            return

        if self.moves_left == 0:
            messagebox.showinfo("Game Over", "It's a draw!")
            self.disable_board()
            return

        # Switch turn
        self.current_player = "O" if self.current_player == "X" else "X"
        self.status_label.config(text=f"Player {self.current_player}'s turn")

    def check_winner(self):
        b = self.board

        # Rows
        for r in range(3):
            if b[r][0] != "" and b[r][0] == b[r][1] == b[r][2]:
                return b[r][0]

        # Columns
        for c in range(3):
            if b[0][c] != "" and b[0][c] == b[1][c] == b[2][c]:
                return b[0][c]

        # Diagonals
        if b[0][0] != "" and b[0][0] == b[1][1] == b[2][2]:
            return b[0][0]
        if b[0][2] != "" and b[0][2] == b[1][1] == b[2][0]:
            return b[0][2]

        return None

    def disable_board(self):
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].config(state="disabled")
        self.status_label.config(text="Game finished. Press Restart.")

    def reset_game(self):
        self.current_player = "X"
        self.moves_left = 9
        self.board = [["" for _ in range(3)] for _ in range(3)]

        for r in range(3):
            for c in range(3):
                self.buttons[r][c].config(text="", state="normal")

        self.status_label.config(text=f"Player {self.current_player}'s turn")


if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToe(root)
    root.mainloop()