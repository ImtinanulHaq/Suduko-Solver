import tkinter as tk
from tkinter import messagebox
import time
from typing import Dict, List, Tuple, Optional

from dataset import SUDOKU_PUZZLES
from csp import SudokuCSP
from algorithms import ac3_algorithm, backtracking_search


def validate_sudoku_input(value: str) -> bool:
    
    if value == "":
        return True
    
    if len(value) > 1:
        return False
    
    if not value.isdigit():
        return False
    
    num = int(value)
    return 0 <= num <= 9


class SudokuGUI:
    
    CELL_WIDTH: int = 2
    CELL_FONT: Tuple[str, int, str] = ("Arial", 18, "bold")
    GRID_SIZE: int = 9
    BOX_SIZE: int = 3
    
    def __init__(self, root: tk.Tk) -> None:
        
        self.root = root
        self.root.title("Sudoku CSP Solver")
        self.root.geometry("950x750")
        
        self.level_var = tk.StringVar(value="Easy")
        self.puzzle_var = tk.IntVar(value=1)
        self.algo_var = tk.StringVar(value="Backtracking")
        
        self.cells: Dict[Tuple[int, int], tk.Entry] = {}
        self.initial_board: List[List[int]] = []
        
        vcmd = self.root.register(validate_sudoku_input)
        self.validation_command = (vcmd, "%S")
        
        self._create_widgets()
        self._load_puzzle()
    
    
    def _create_widgets(self) -> None:
        
        board_frame = tk.Frame(self.root, bd=2, relief="solid")
        board_frame.pack(side=tk.LEFT, padx=30, pady=30)
        
        for r in range(self.GRID_SIZE):
            for c in range(self.GRID_SIZE):
                entry = tk.Entry(
                    board_frame, 
                    width=self.CELL_WIDTH, 
                    font=self.CELL_FONT,
                    justify="center", 
                    bd=1, 
                    relief="solid",
                    validate="key",
                    validatecommand=self.validation_command
                )
                entry.grid(row=r, column=c, ipady=5, ipadx=5)
                
                if r % self.BOX_SIZE == 0 and r != 0:
                    entry.grid(pady=(5, 0))
                if c % self.BOX_SIZE == 0 and c != 0:
                    entry.grid(padx=(5, 0))
                
                self.cells[(r, c)] = entry
        
        self.time_label = tk.Label(self.root, text="Time: 0.0000 seconds")
        self.time_label.place(x=30, y=620)
        
        control_frame = tk.Frame(self.root)
        control_frame.pack(side=tk.RIGHT, padx=50, pady=30, fill=tk.Y)
        
        tk.Button(
            control_frame, 
            text="Reset", 
            width=15, 
            height=2, 
            command=self._load_puzzle
        ).pack(pady=10)
        
        tk.Button(
            control_frame, 
            text="Solve", 
            width=15, 
            height=2, 
            command=self._solve_puzzle
        ).pack(pady=10)
        
        tk.Button(
            control_frame, 
            text="Hint", 
            width=15, 
            height=2, 
            command=self._give_hint, 
            bg="lightblue"
        ).pack(pady=10)
        
        tk.Label(
            control_frame, 
            text="Algorithm:", 
            font=("Arial", 10, "bold")
        ).pack(anchor="w", pady=(20, 5))
        
        tk.Radiobutton(
            control_frame, 
            text="Arc Consistency-3", 
            variable=self.algo_var, 
            value="AC-3"
        ).pack(anchor="w")
        
        tk.Radiobutton(
            control_frame, 
            text="Backtracking", 
            variable=self.algo_var, 
            value="Backtracking"
        ).pack(anchor="w")
        
        tk.Label(
            control_frame, 
            text="Level:", 
            font=("Arial", 10, "bold")
        ).pack(anchor="w", pady=(20, 5))
        
        tk.Radiobutton(
            control_frame, 
            text="Easy", 
            variable=self.level_var, 
            value="Easy", 
            command=self._load_puzzle
        ).pack(anchor="w")
        
        tk.Radiobutton(
            control_frame, 
            text="Medium", 
            variable=self.level_var, 
            value="Medium", 
            command=self._load_puzzle
        ).pack(anchor="w")
        
        tk.Radiobutton(
            control_frame, 
            text="Hard", 
            variable=self.level_var, 
            value="Hard", 
            command=self._load_puzzle
        ).pack(anchor="w")
        
        tk.Label(
            control_frame, 
            text="Choose Puzzle:", 
            font=("Arial", 10, "bold")
        ).pack(anchor="w", pady=(20, 5))
        
        for i in range(1, 5):
            tk.Radiobutton(
                control_frame, 
                text=f"Puzzle {i}", 
                variable=self.puzzle_var, 
                value=i, 
                command=self._load_puzzle
            ).pack(anchor="w")
    
    
    def _load_puzzle(self) -> None:
        
        level = self.level_var.get()
        puzzle_id = self.puzzle_var.get()
        
        try:
            board = SUDOKU_PUZZLES[level][puzzle_id]
            self.initial_board = [row[:] for row in board]
        except KeyError:
            messagebox.showerror("Error", "Invalid puzzle selection")
            return
        
        for r in range(self.GRID_SIZE):
            for c in range(self.GRID_SIZE):
                self.cells[(r, c)].delete(0, tk.END)
                self.cells[(r, c)].config(state="normal", fg="black")
                
                if board[r][c] != 0:
                    self.cells[(r, c)].insert(0, str(board[r][c]))
                    self.cells[(r, c)].config(fg="red")
                
                if board[r][c] == 0:
                    self.cells[(r, c)].config(state="normal")
                else:
                    self.cells[(r, c)].config(state="readonly")
        
        self.time_label.config(text="Time: 0.0000 seconds")
    
    
    def _get_current_board(self) -> List[List[int]]:
        
        board: List[List[int]] = [[0] * self.GRID_SIZE for _ in range(self.GRID_SIZE)]
        
        for r in range(self.GRID_SIZE):
            for c in range(self.GRID_SIZE):
                val = self.cells[(r, c)].get().strip()
                
                if val == "":
                    board[r][c] = 0
                elif val.isdigit():
                    board[r][c] = int(val)
        
        return board
    
    
    def _solve_puzzle(self) -> None:
        
        board = self._get_current_board()
        
        try:
            csp = SudokuCSP(board)
        except ValueError as e:
            messagebox.showerror("Error", f"Invalid board configuration: {str(e)}")
            return
        
        start_time = time.time()
        algo = self.algo_var.get()
        
        assignment: Optional[Dict[Tuple[int, int], int]] = None
        
        if algo == "AC-3":
            if ac3_algorithm(csp.domains, csp.variables, csp.neighbors):
                if all(len(csp.domains[v]) == 1 for v in csp.variables):
                    assignment = {v: csp.domains[v][0] for v in csp.variables}
                else:
                    messagebox.showinfo(
                        "Result", 
                        "AC-3 reduced domains but requires backtracking for complete solution."
                    )
                    assignment = backtracking_search(
                        csp.domains, 
                        csp.variables, 
                        csp.neighbors
                    )
            else:
                messagebox.showerror("Error", "No solution exists for the current board.")
        else:
            assignment = backtracking_search(
                csp.domains, 
                csp.variables, 
                csp.neighbors
            )
        
        end_time = time.time()
        
        if assignment:
            for r in range(self.GRID_SIZE):
                for c in range(self.GRID_SIZE):
                    if self.cells[(r, c)].get() == "":
                        self.cells[(r, c)].insert(0, str(assignment[(r, c)]))
                        self.cells[(r, c)].config(fg="blue")
            
            self.time_label.config(
                text=f"Time: {end_time - start_time:.4f} seconds"
            )
        else:
            messagebox.showerror(
                "Error", 
                "No solution exists for the current board configuration."
            )
    
    
    def _give_hint(self) -> None:
        
        board = self._get_current_board()
        
        try:
            csp = SudokuCSP(board)
        except ValueError as e:
            messagebox.showerror("Error", f"Invalid board configuration: {str(e)}")
            return
        
        solution = backtracking_search(
            csp.domains, 
            csp.variables, 
            csp.neighbors
        )
        
        if solution:
            for r in range(self.GRID_SIZE):
                for c in range(self.GRID_SIZE):
                    if self.cells[(r, c)].get() == "":
                        self.cells[(r, c)].insert(0, str(solution[(r, c)]))
                        self.cells[(r, c)].config(fg="green")
                        return
            
            messagebox.showinfo("Hint", "Board is already fully filled.")
        else:
            messagebox.showerror(
                "Error", 
                "Current board state is invalid. Cannot provide hint."
            )
