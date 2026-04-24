import tkinter as tk
from tkinter import messagebox
import time
from typing import Dict, List, Tuple, Optional

from dataset import SUDOKU_PUZZLES
from csp import SudokuCSP
from algorithms import ac3_algorithm, backtracking_search


def validate_sudoku_input(value: str) -> bool:
    """Validate single sudoku cell input - must be 0-9 or empty"""
    if value == "":
        return True
    if len(value) > 1:
        return False
    if not value.isdigit():
        return False
    num = int(value)
    return 0 <= num <= 9


class SudokuGUI:
    """Sudoku CSP Solver GUI with real-time input validation"""
    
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
        self.cell_vars: Dict[Tuple[int, int], tk.StringVar] = {}
        self.initial_board: List[List[int]] = []
        
        self._create_widgets()
        self._load_puzzle()
    
    def _on_cell_change(self, row: int, col: int, *args) -> None:
        """Validate and restrict cell input to single digit 0-9"""
        var = self.cell_vars[(row, col)]
        value = var.get()
        
        # Allow empty
        if value == "":
            return
        
        # Block multi-character input
        if len(value) > 1:
            var.set("")
            return
        
        # Block non-numeric
        if not value.isdigit():
            var.set("")
            return
        
        # Ensure value is 0-9
        num = int(value)
        if not (0 <= num <= 9):
            var.set("")
    
    def _create_widgets(self) -> None:
        """Create and layout all GUI widgets"""
        board_frame = tk.Frame(self.root, bd=2, relief="solid")
        board_frame.pack(side=tk.LEFT, padx=30, pady=30)
        
        # Create 9x9 grid of cells
        for r in range(self.GRID_SIZE):
            for c in range(self.GRID_SIZE):
                # Create StringVar for this cell
                cell_var = tk.StringVar()
                # Bind trace to validate on any change
                cell_var.trace("w", lambda *args, r=r, c=c: self._on_cell_change(r, c))
                self.cell_vars[(r, c)] = cell_var
                
                # Create Entry widget
                entry = tk.Entry(
                    board_frame,
                    width=self.CELL_WIDTH,
                    font=self.CELL_FONT,
                    justify="center",
                    bd=1,
                    relief="solid",
                    textvariable=cell_var
                )
                entry.grid(row=r, column=c, ipady=5, ipadx=5)
                
                # Add spacing between 3x3 boxes
                if r % self.BOX_SIZE == 0 and r != 0:
                    entry.grid(pady=(5, 0))
                if c % self.BOX_SIZE == 0 and c != 0:
                    entry.grid(padx=(5, 0))
                
                self.cells[(r, c)] = entry
        
        # Time display label
        self.time_label = tk.Label(self.root, text="Time: 0.0000 seconds")
        self.time_label.place(x=30, y=620)
        
        # Control panel frame
        control_frame = tk.Frame(self.root)
        control_frame.pack(side=tk.RIGHT, padx=50, pady=30, fill=tk.Y)
        
        # Reset button
        tk.Button(
            control_frame,
            text="Reset",
            width=15,
            height=2,
            command=self._load_puzzle
        ).pack(pady=10)
        
        # Solve button
        tk.Button(
            control_frame,
            text="Solve",
            width=15,
            height=2,
            command=self._solve_puzzle
        ).pack(pady=10)
        
        # Hint button
        tk.Button(
            control_frame,
            text="Hint",
            width=15,
            height=2,
            command=self._give_hint,
            bg="lightblue"
        ).pack(pady=10)
        
        # Algorithm selection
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
        
        # Difficulty level selection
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
        
        # Puzzle selection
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
        """Load selected puzzle into grid and set initial state"""
        level = self.level_var.get()
        puzzle_id = self.puzzle_var.get()
        
        try:
            board = SUDOKU_PUZZLES[level][puzzle_id]
            self.initial_board = [row[:] for row in board]
        except KeyError:
            messagebox.showerror("Error", "Invalid puzzle selection")
            return
        
        # Clear all cells and load puzzle
        for r in range(self.GRID_SIZE):
            for c in range(self.GRID_SIZE):
                # Clear the cell
                self.cell_vars[(r, c)].set("")
                self.cells[(r, c)].config(state="normal", fg="black")
                
                # Set initial value if non-zero
                if board[r][c] != 0:
                    self.cell_vars[(r, c)].set(str(board[r][c]))
                    self.cells[(r, c)].config(fg="red", state="readonly")
                else:
                    self.cells[(r, c)].config(state="normal")
        
        self.time_label.config(text="Time: 0.0000 seconds")
    
    
    def _get_current_board(self) -> List[List[int]]:
        """Get current board state from GUI cells"""
        board: List[List[int]] = [[0] * self.GRID_SIZE for _ in range(self.GRID_SIZE)]
        
        for r in range(self.GRID_SIZE):
            for c in range(self.GRID_SIZE):
                val = self.cell_vars[(r, c)].get().strip()
                
                if val == "":
                    board[r][c] = 0
                elif val.isdigit():
                    num = int(val)
                    # Extra safety check (validation should prevent this)
                    if 0 <= num <= 9:
                        board[r][c] = num
                    else:
                        board[r][c] = 0
        
        return board
    
    
    def _solve_puzzle(self) -> None:
        """Solve the current puzzle using selected algorithm"""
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
                    if self.cell_vars[(r, c)].get() == "":
                        self.cell_vars[(r, c)].set(str(assignment[(r, c)]))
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
        """Provide a hint by solving and showing one solution value"""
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
                    if self.cell_vars[(r, c)].get() == "":
                        self.cell_vars[(r, c)].set(str(solution[(r, c)]))
                        self.cells[(r, c)].config(fg="green")
                        return
        else:
            messagebox.showerror("Error", "No solution exists for the current board.")
