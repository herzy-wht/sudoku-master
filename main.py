import tkinter as tk
from tkinter import Toplevel
import time
import random

def generate_full_board():
    board = [[0]*9 for _ in range(9)]

    def is_safe(row_index,column,num):
        if num in board[row_index]:
            return False
        if num in [board[i][column] for i in range(9)]:
            return False
        box_row, box_column = (row_index//3)*3,(column//3)*3
        for i in range (box_row,box_row+3):
            for j in range (box_column,box_column+3):
                if board[i][j] == num:
                    return False
        return True

    def solve():
        for row_index in range(9):
            for column in range(9):
                if board[row_index][column] == 0:
                    nums = list(range(1,10))
                    random.shuffle(nums)
                    for num in nums:
                        if is_safe(row_index,column,num):
                            board[row_index][column] = num
                            if solve():
                                return True
                            board[row_index][column] = 0
                    return False
        return True

    solve()
    return board

def create_puzzle(solution,remove_count = 45):
    puzzle = [row[:] for row in solution]
    removed = 0

    while removed < remove_count:
        row_index = random.randint(0,8)
        column = random.randint(0,8)
        if puzzle[row_index][column] != 0:
            puzzle[row_index][column] = 0
            removed += 1

    return puzzle

class SudokuGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Game")
        self.root.geometry("850x620")
        self.root.configure(background="#FDEFDF")

        self.cells = {}
        self.start_time = time.time()

        self.solution = generate_full_board()
        self.puzzle = create_puzzle(self.solution,remove_count=45)

        self.create_title()
        self.create_layout()
        self.create_grid()
        self.update_timer()

    def create_title(self):
        tk.Label(
            self.root,
            text = "Sudoku Master",
            font = ("Segoe UI",26,"bold"),
            bg = "#FDEFDF",
            fg = "#3A2D28"
        ).pack(pady=10)

    def create_layout(self):
        main_frame = tk.Frame(self.root,bg = "#FDEFDF")
        main_frame.pack()

        self.grid_frame = tk.Frame(main_frame,bg = "#3A2D28")
        self.grid_frame.grid(row = 0,column = 0,padx = 20)

        side_panel = tk.Frame(main_frame,bg = "#3A2D28")
        side_panel.grid(row = 0,column = 1,sticky = "n")

        self.timer_label = tk.Label(
            side_panel,
            text = "00:00",
            font = ("Segoe UI",20,"bold"),
            bg = "#FDEFDF",
        )
        self.timer_label.pack(pady = 20)

        self.create_buttons(side_panel)

    def create_grid(self):
        for row in range(9):
            for col in range(9):
                bg_color = "#FFF6F0" if (row//3+col//3)%2 == 0 else "#F9E8DC"

                entry = tk.Entry(
                    self.grid_frame,
                    width = 2,
                    font = ("Segoe UI",18,"bold"),
                    justify = "center",
                    bg = bg_color,
                    relief = "solid",
                    bd = 1
                )

                padx = (3 if col%3 == 0 else 1, 3 if col%3 == 2 else 1)
                pady = (3 if row%3 == 0 else 1, 3 if row%3 == 2 else 1)

                entry.grid(row=row, column=col, padx=padx, pady=pady, ipadx=6, ipady=6)

                if self.puzzle[row][col] != 0:
                    entry.insert(0, self.puzzle[row][col])
                    entry.config(state="disabled", disabledforeground="#000000")
                else:
                    entry.bind("<KeyRelease>",
                               lambda e, row_index = row, column=col: self.validate_cell(row_index,column))

                self.cells[(row,col)] = entry

    def create_buttons(self, parent):
        tk.Button(
            parent,
            text = "Check Sudoku",
            font = ("Segoe UI",18,"bold"),
            bg = "#A0522D",
            fg = "#FFFFFF",
            width = 15,
            command = self.check_solution,
        ).pack(pady=10)

        tk.Button(
            parent,
            text = "Play",
            font = ("Segoe UI",14,"bold"),
            bg = "#A0522D",
            fg = "#FFFFFF",
            width = 15,
            command = self.play_board,
        ).pack(pady = 10)

    def update_timer(self):
        elapsed_time = int(time.time() - self.start_time)
        m,s = divmod(elapsed_time,60)
        self.timer_label.config(text=f"{m:02d}:{s:02d}")
        self.root.after(1000, self.update_timer)

    def validate_cell(self,row, col):
        entry = self.cells[(row,col)]
        value = entry.get()

        if not value.isdigit() or not (1 <= int(value) <= 9):
            entry.config(bg = "#FFB3B3")
            return
        if int(value) != self.solution[row][col]:
            entry.config(bg ="#FF7F7F")
        else:
            entry.config(bg ="#C8F7C5")
    def check_solution(self):
        for r in range(9):
            for c in range(9):
                val = self.cells[(r,c)].get()
                if not val or not val.isdigit():
                    self.show_popup("Incomplete!", "Find all cells correctly.")
                    return
                if int(val) != self.solution[r][c]:
                    self.show_popup("Incorrect!", "Some values are wrong.")
                    return

        self.show_popup("Congratulations!", "You solved the sudoku puzzle!.")

    def play_board(self):
        self.start_time = time.time()
        self.solution = generate_full_board()
        self.puzzle = create_puzzle(self.solution,remove_count = 45)

        for widget in self.grid_frame.winfo_children():
            widget.destroy()

        self.cells.clear()
        self.create_grid()

    def show_popup(self, title, message):
            popup = Toplevel(self.root)
            popup.title(title)
            popup.geometry("420x220")
            popup.config(bg="#FDEFDF")

            tk.Label(
                popup,
                text = title,
                font = ("Segoe UI",26,"bold"),
                bg = "#FDEFDF",
            ).pack(pady = 15)

            tk.Label(
                popup,
                text = message,
                font = ("Segoe UI",18,"bold"),
                bg = "#FDEFDF",
            ).pack(pady = 15)

            tk.Button(
                popup,
                text = "OK",
                font = ("Segoe UI",14,"bold"),
                command = popup.destroy
            ).pack(pady = 10)

if __name__ == "__main__":
    root = tk.Tk()
    SudokuGame(root)
    root.mainloop()
