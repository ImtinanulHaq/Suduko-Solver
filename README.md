# Sudoku Solver: Enterprise-Grade CSP Implementation

A sophisticated AI-driven Sudoku solver leveraging advanced constraint satisfaction problem (CSP) techniques with a professional graphical user interface.

**Author:** Imtinan ul haq (f240705)  
**Repository:** [GitHub - ImtinanulHaq/Sudoku-Solver](https://github.com/ImtinanulHaq/Suduko-Solver)

---

## Overview

This project implements a production-ready Sudoku solver using classical artificial intelligence algorithms. It combines Arc Consistency-3 (AC-3) preprocessing with backtracking search to achieve fast and reliable puzzle resolution across all difficulty levels.

### Key Features

- **Dual Algorithm Support**
  - Arc Consistency-3 (AC-3) for constraint propagation and early detection of conflicts
  - Backtracking search with Minimum Remaining Values (MRV) heuristic for systematic exploration
  - Adaptive strategy selection based on puzzle characteristics

- **Comprehensive Puzzle Library**
  - 12 hand-curated puzzles (4 per difficulty level)
  - Easy, Medium, and Hard difficulty tiers
  - Varied puzzle distributions for effective algorithm testing

- **Advanced Features**
  - Real-time performance profiling and execution time tracking
  - Interactive hint system with constraint-based solution verification
  - Robust input validation and error handling
  - Support for unsolvable puzzle detection

- **Professional Architecture**
  - Full type hints for static type checking compatibility
  - Clean separation of concerns (algorithms, CSP model, UI, dataset)
  - Self-documenting code following Clean Code principles
  - Enterprise-grade error handling and validation

---

## Installation Guide

### Prerequisites

- Python 3.8 or higher
- Tkinter (typically included with Python)

### Setup Instructions

1. **Clone the repository:**

   ```bash
   git clone https://github.com/ImtinanulHaq/Suduko-Solver.git
   cd Suduko-Solver
   ```

2. **Create a virtual environment (recommended):**

   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

---

## Usage Instructions

### Launching the Application

Execute the main entry point:

```bash
python main.py
```

The GUI will launch with an interactive Sudoku board interface.

### User Interface Guide

**Board Interaction:**
- Select difficulty level (Easy, Medium, Hard) via radio buttons
- Choose specific puzzle (1-4) from the available set
- Click **Reset** to reload the current puzzle

**Solving Options:**
- **Solve Button:** Applies the selected algorithm (AC-3 or Backtracking)
- **Hint Button:** Reveals a single correct cell using constraint satisfaction
- **Algorithm Selection:** Choose between AC-3 and Backtracking strategies

**Performance Metrics:**
- Execution time is displayed in seconds with microsecond precision
- Timing includes all constraint propagation and search operations

### Algorithm Selection

**AC-3 Algorithm:**
- Best for puzzles with high constraint propagation potential
- Reduces search space before backtracking
- May display partial solutions on complex puzzles

**Backtracking Search:**
- Guaranteed solver for all valid Sudoku configurations
- Uses MRV heuristic to minimize branching factor
- Recommended for Hard difficulty and unsolvable detection

---

## Technical Architecture

### Module Breakdown

**`algorithms.py`**
- Core CSP solving algorithms
- `ac3_algorithm()`: Arc Consistency-3 constraint propagation
- `backtracking_search()`: Recursive backtracking with heuristics
- `revise()`: Domain consistency verification between variables
- Type-hinted for full static analysis compatibility

**`csp.py`**
- Sudoku Constraint Satisfaction Problem formulation
- `SudokuCSP` class encapsulates board state, variable domains, and neighbor relationships
- Neighbor computation for rows, columns, and 3×3 boxes
- Input validation and domain initialization
- Conversion utilities for board representations

**`dataset.py`**
- Puzzle database with type hints
- `SUDOKU_PUZZLES` dictionary structured by difficulty and ID
- 12 diverse puzzles with varying clue distributions
- Supports easy extension for custom puzzle sets

**`gui.py`**
- Tkinter-based graphical interface
- `SudokuGUI` class manages UI state and user interactions
- Real-time board manipulation with input validation
- Algorithm integration with performance timing
- Comprehensive error handling and user feedback

**`main.py`**
- Application entry point with exception handling
- Ensures clean startup and graceful shutdown

### Data Structures

**Domain Dictionary:**
```python
domains: Dict[Tuple[int, int], List[int]]
```
Maps cell coordinates to possible values [1-9]

**Assignment Dictionary:**
```python
assignment: Dict[Tuple[int, int], int]
```
Maps solved cell coordinates to their assigned values

**Neighbor Graph:**
```python
neighbors: Dict[Tuple[int, int], List[Tuple[int, int]]]
```
Precomputed peer relationships for constraint checking

### Algorithm Complexity

**AC-3 Algorithm:**
- Time Complexity: O(n³d³) where n=81 cells, d=domain size
- Space Complexity: O(n²)
- Effective for preprocessing before backtracking

**Backtracking Search:**
- Best Case: O(n) with perfect heuristics
- Worst Case: O(d^n) without domain reduction
- MRV heuristic reduces average case significantly

---

## Implementation Highlights

### Input Validation

All board inputs are validated for:
- 9×9 grid dimensions
- Integer cell values in range [0, 9]
- Consistent Sudoku constraints across peers

### Error Handling

- Invalid puzzle selection detection
- Non-numeric input rejection
- Out-of-range value detection
- Unsolvable board identification
- Graceful error messaging for user feedback

### Performance Optimization

- Efficient domain initialization
- Precomputed neighbor relationships
- Minimal memory overhead during solving
- No redundant constraint checks

---

## Development & Deployment

### Project Structure

```
sudoku_project/
├── algorithms.py      # Core solving algorithms
├── csp.py            # CSP model definition
├── dataset.py        # Puzzle database
├── gui.py            # Tkinter interface
├── main.py           # Application entry point
├── requirements.txt  # Dependencies
└── README.md         # This file
```

### Code Quality Standards

- **Type Hints:** Full static type annotations throughout
- **Clean Code:** Self-documenting variable and function names
- **No Comments:** Code clarity through architectural design
- **Formatting:** Spacious style with logical grouping
- **Testing:** Compatible with pytest and mypy validation

### Deployment to GitHub

To push to the repository:

```bash
git add .
git commit -m "Production-ready refactor: enterprise-grade architecture"
git push origin main
```

Repository: https://github.com/ImtinanulHaq/Suduko-Solver.git

---

## License

This project is provided as-is for educational and research purposes.

## Contact

**Author:** Imtinan ul haq  
**Student ID:** f240705

---

## Version History

- **v1.0.0** - Production release with enterprise architecture
  - Complete code refactor with type hints
  - Enhanced error handling and validation
  - Unique puzzle set with varied difficulties
  - Professional documentation
  - GitHub-ready deployment structure
