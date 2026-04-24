import tkinter as tk
from tkinter import messagebox, Frame, Canvas, Scrollbar
import time
from typing import Dict, List, Tuple, Optional

from dataset import SUDOKU_PUZZLES
from csp import SudokuCSP
from algorithms import ac3_algorithm, backtracking_search


class ScrollableFrame(Frame):
    
    def __init__(self, parent: tk.Widget, **kwargs) -> None:
        
        super().__init__(parent, **kwargs)
        
        self.canvas = Canvas(self, highlightthickness=0, bg="lightgray")
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.scrollbar = Scrollbar(self, orient=tk.VERTICAL, command=self.canvas.yview)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.canvas.config(yscrollcommand=self.scrollbar.set)
        
        self.scrollable_frame = Frame(self.canvas, bg="lightgray")
        self.canvas_window = self.canvas.create_window(
            (0, 0), 
            window=self.scrollable_frame, 
            anchor="nw"
        )
        
        self.scrollable_frame.bind("<Configure>", self._on_frame_configure)
        self.canvas.bind("<Configure>", self._on_canvas_configure)
        
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind_all("<Button-4>", self._on_mousewheel)
        self.canvas.bind_all("<Button-5>", self._on_mousewheel)
    
    
    def _on_frame_configure(self, event: tk.Event) -> None:
        
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
    
    
    def _on_canvas_configure(self, event: tk.Event) -> None:
        
        canvas_width = event.width
        frame_width = self.scrollable_frame.winfo_width()
        
        if canvas_width > frame_width:
            self.canvas.itemconfig(self.canvas_window, width=canvas_width)
        else:
            self.canvas.itemconfig(self.canvas_window, width=frame_width)
    
    
    def _on_mousewheel(self, event: tk.Event) -> None:
        
        if event.num == 5 or event.delta < 0:
            self.canvas.yview_scroll(1, "units")
        elif event.num == 4 or event.delta > 0:
            self.canvas.yview_scroll(-1, "units")


class SudokuGUI:
    
    GRID_SIZE: int = 9
    BOX_SIZE: int = 3
    MIN_WINDOW_WIDTH: int = 1000
    MIN_WINDOW_HEIGHT: int = 650
    BASE_CELL_SIZE: int = 50
    LABEL_FONT_SIZE: int = 10
    CELL_FONT_SIZE: int = 20
    BUTTON_WIDTH: int = 16
    
    def __init__(self, root: tk.Tk) -> None:
        
        self.root = root
        self.root.title("Sudoku CSP Solver")
        self.root.geometry(f"{self.MIN_WINDOW_WIDTH}x{self.MIN_WINDOW_HEIGHT}")
        self.root.minsize(self.MIN_WINDOW_WIDTH, self.MIN_WINDOW_HEIGHT)
        
        self.level_var = tk.StringVar(value="Easy")
        self.puzzle_var = tk.IntVar(value=1)
        self.algo_var = tk.StringVar(value="Backtracking")
        
        self.cells: Dict[Tuple[int, int], tk.Entry] = {}
        self.initial_board: List[List[int]] = []
        
        self._configure_styles()
        self._create_layout()
        self._load_puzzle()
    
    
    def _configure_styles(self) -> None:
        
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_columnconfigure(1, weight=0)
    
    
    def _create_layout(self) -> None:
        
        main_container = tk.Frame(self.root)
        main_container.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        
        self._create_board_section(main_container)
        self._create_control_section(main_container)
    
    
    def _create_board_section(self, parent: tk.Widget) -> None:
        
        board_container = tk.Frame(parent)
        board_container.grid(row=0, column=0, sticky="ns", padx=(0, 15))
        
        board_label = tk.Label(
            board_container,
            text="Sudoku Board",
            font=("Arial", self.LABEL_FONT_SIZE + 2, "bold")
        )
        board_label.pack(pady=(0, 10))
        
        board_frame = tk.Frame(board_container, bd=2, relief="solid", bg="white")
        board_frame.pack()
        
        for r in range(self.GRID_SIZE):
            for c in range(self.GRID_SIZE):
                cell_frame = tk.Frame(
                    board_frame,
                    bg="white",
                    width=self.BASE_CELL_SIZE,
                    height=self.BASE_CELL_SIZE
                )
                cell_frame.grid(
                    row=r,
                    column=c,
                    sticky="nsew"
                )
                
                cell_frame.grid_propagate(False)
                
                entry = tk.Entry(
                    cell_frame,
                    font=("Arial", self.CELL_FONT_SIZE, "bold"),
                    justify="center",
                    bd=1,
                    relief="solid"
                )
                entry.pack(fill=tk.BOTH, expand=True, padx=1, pady=1)
                
                self.cells[(r, c)] = entry
                
                if r % self.BOX_SIZE == 0 and r != 0:
                    cell_frame.grid(pady=(3, 0))
                if c % self.BOX_SIZE == 0 and c != 0:
                    cell_frame.grid(padx=(3, 0))
        
        time_container = tk.Frame(board_container)
        time_container.pack(pady=(15, 0))
        
        self.time_label = tk.Label(
            time_container,
            text="Time: 0.0000 seconds",
            font=("Arial", self.LABEL_FONT_SIZE)
        )
        self.time_label.pack()
    
    
    def _create_control_section(self, parent: tk.Widget) -> None:
        
        control_outer = tk.Frame(parent)
        control_outer.grid(row=0, column=1, sticky="nsew", padx=(15, 0))
        
        control_label = tk.Label(
            control_outer,
            text="Controls",
            font=("Arial", self.LABEL_FONT_SIZE + 2, "bold")
        )
        control_label.pack(pady=(0, 12))
        
        scrollable_control = ScrollableFrame(control_outer, bg="lightgray")
        scrollable_control.pack(fill=tk.BOTH, expand=True)
        
        control_frame = scrollable_control.scrollable_frame
        
        self._create_action_buttons(control_frame)
        self._create_algorithm_section(control_frame)
        self._create_difficulty_section(control_frame)
        self._create_puzzle_section(control_frame)
    
    
    def _create_action_buttons(self, parent: tk.Widget) -> None:
        
        button_section = tk.Frame(parent, bg="lightgray")
        button_section.pack(padx=10, pady=(0, 15))
        
        reset_button = tk.Button(
            button_section,
            text="Reset",
            width=self.BUTTON_WIDTH,
            height=2,
            command=self._load_puzzle,
            bg="lightgray",
            activebackground="gray",
            relief="raised"
        )
        reset_button.pack(pady=(0, 8))
        
        solve_button = tk.Button(
            button_section,
            text="Solve",
            width=self.BUTTON_WIDTH,
            height=2,
            command=self._solve_puzzle,
            bg="lightgray",
            activebackground="gray",
            relief="raised"
        )
        solve_button.pack(pady=(0, 8))
        
        hint_button = tk.Button(
            button_section,
            text="Hint",
            width=self.BUTTON_WIDTH,
            height=2,
            command=self._give_hint,
            bg="lightblue",
            activebackground="lightcyan",
            relief="raised"
        )
        hint_button.pack(pady=(0, 0))
    
    
    def _create_algorithm_section(self, parent: tk.Widget) -> None:
        
        separator_one = tk.Frame(parent, bg="lightgray", height=1)
        separator_one.pack(fill=tk.X, padx=10, pady=12)
        
        algo_section = tk.Frame(parent, bg="lightgray")
        algo_section.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        algo_label = tk.Label(
            algo_section,
            text="Algorithm:",
            font=("Arial", self.LABEL_FONT_SIZE, "bold"),
            bg="lightgray"
        )
        algo_label.pack(anchor="w", pady=(0, 6))
        
        ac3_radio = tk.Radiobutton(
            algo_section,
            text="Arc Consistency-3",
            variable=self.algo_var,
            value="AC-3",
            bg="lightgray",
            activebackground="lightgray"
        )
        ac3_radio.pack(anchor="w", pady=2)
        
        backtrack_radio = tk.Radiobutton(
            algo_section,
            text="Backtracking",
            variable=self.algo_var,
            value="Backtracking",
            bg="lightgray",
            activebackground="lightgray"
        )
        backtrack_radio.pack(anchor="w", pady=2)
    
    
    def _create_difficulty_section(self, parent: tk.Widget) -> None:
        
        level_section = tk.Frame(parent, bg="lightgray")
        level_section.pack(fill=tk.X, padx=10, pady=(12, 10))
        
        level_label = tk.Label(
            level_section,
            text="Difficulty Level:",
            font=("Arial", self.LABEL_FONT_SIZE, "bold"),
            bg="lightgray"
        )
        level_label.pack(anchor="w", pady=(0, 6))
        
        easy_radio = tk.Radiobutton(
            level_section,
            text="Easy",
            variable=self.level_var,
            value="Easy",
            command=self._load_puzzle,
            bg="lightgray",
            activebackground="lightgray"
        )
        easy_radio.pack(anchor="w", pady=2)
        
        medium_radio = tk.Radiobutton(
            level_section,
            text="Medium",
            variable=self.level_var,
            value="Medium",
            command=self._load_puzzle,
            bg="lightgray",
            activebackground="lightgray"
        )
        medium_radio.pack(anchor="w", pady=2)
        
        hard_radio = tk.Radiobutton(
            level_section,
            text="Hard",
            variable=self.level_var,
            value="Hard",
            command=self._load_puzzle,
            bg="lightgray",
            activebackground="lightgray"
        )
        hard_radio.pack(anchor="w", pady=2)
    
    
    def _create_puzzle_section(self, parent: tk.Widget) -> None:
        
        puzzle_section = tk.Frame(parent, bg="lightgray")
        puzzle_section.pack(fill=tk.X, padx=10, pady=(12, 20))
        
        puzzle_label = tk.Label(
            puzzle_section,
            text="Choose Puzzle:",
            font=("Arial", self.LABEL_FONT_SIZE, "bold"),
            bg="lightgray"
        )
        puzzle_label.pack(anchor="w", pady=(0, 6))
        
        for puzzle_id in range(1, 5):
            puzzle_radio = tk.Radiobutton(
                puzzle_section,
                text=f"Puzzle {puzzle_id}",
                variable=self.puzzle_var,
                value=puzzle_id,
                command=self._load_puzzle,
                bg="lightgray",
                activebackground="lightgray"
            )
            puzzle_radio.pack(anchor="w", pady=2)
    
    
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
                self.cells[(r, c)].config(fg="black", state="normal")
                
                if board[r][c] != 0:
                    self.cells[(r, c)].insert(0, str(board[r][c]))
                    self.cells[(r, c)].config(state="readonly", fg="red")
        
        self.time_label.config(text="Time: 0.0000 seconds")
    
    
    def _get_current_board(self) -> Optional[List[List[int]]]:
        
        board: List[List[int]] = [[0] * self.GRID_SIZE for _ in range(self.GRID_SIZE)]
        
        for r in range(self.GRID_SIZE):
            for c in range(self.GRID_SIZE):
                val = self.cells[(r, c)].get().strip()
                
                if val == "":
                    board[r][c] = 0
                elif val.isdigit():
                    num = int(val)
                    if 0 <= num <= 9:
                        board[r][c] = num
                    else:
                        messagebox.showerror(
                            "Error", 
                            f"Invalid value at ({r+1}, {c+1}): must be 0-9"
                        )
                        return None
                else:
                    messagebox.showerror(
                        "Error", 
                        f"Invalid input at ({r+1}, {c+1}): not a number"
                    )
                    return None
        
        return board
    
    
    def _solve_puzzle(self) -> None:
        
        board = self._get_current_board()
        
        if board is None:
            return
        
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
        
        if board is None:
            return
        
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
                self.cells[(r, c)].config(fg="black", state="normal")
                
                if board[r][c] != 0:
                    self.cells[(r, c)].insert(0, str(board[r][c]))
                    self.cells[(r, c)].config(state="readonly", fg="red")
        
        self.time_label.config(text="Time: 0.0000 seconds")
    
    
    def _get_current_board(self) -> Optional[List[List[int]]]:
        
        board: List[List[int]] = [[0] * self.GRID_SIZE for _ in range(self.GRID_SIZE)]
        
        for r in range(self.GRID_SIZE):
            for c in range(self.GRID_SIZE):
                val = self.cells[(r, c)].get().strip()
                
                if val == "":
                    board[r][c] = 0
                elif val.isdigit():
                    num = int(val)
                    if 0 <= num <= 9:
                        board[r][c] = num
                    else:
                        messagebox.showerror(
                            "Error", 
                            f"Invalid value at ({r+1}, {c+1}): must be 0-9"
                        )
                        return None
                else:
                    messagebox.showerror(
                        "Error", 
                        f"Invalid input at ({r+1}, {c+1}): not a number"
                    )
                    return None
        
        return board
    
    
    def _solve_puzzle(self) -> None:
        
        board = self._get_current_board()
        
        if board is None:
            return
        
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
        
        if board is None:
            return
        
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
