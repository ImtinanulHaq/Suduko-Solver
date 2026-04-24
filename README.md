# Sudoku Solver: Enterprise-Grade CSP Implementation

A sophisticated AI-driven Sudoku solver leveraging advanced constraint satisfaction problem (CSP) techniques with a professional graphical user interface optimized for accessibility and high-resolution displays.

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

- **Optimized User Interface**
  - Responsive grid layout with proper cell scaling across all screen resolutions
  - Numbers render cleanly without clipping or cutoff issues
  - Scrollable control panel ensuring all options remain accessible
  - Professional design with industry-standard spacing and proportions
  - Supports multi-resolution displays from 1000x650 minimum upwards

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

The GUI will launch with an interactive Sudoku board interface optimized for clarity and accessibility.

### User Interface Guide

**Board Interaction:**
- The main Sudoku grid displays fixed clues in red and user entries or solutions in black
- Fixed cells are read-only to maintain puzzle integrity
- Click any empty cell to enter values

**Control Panel (Right Sidebar):**
- **Reset Button:** Reloads the current puzzle to initial state
- **Solve Button:** Applies the selected algorithm to find the solution
- **Hint Button:** Reveals one correct cell in green
- **Algorithm Selection:** Choose between AC-3 and Backtracking solving strategies
- **Difficulty Level:** Select from Easy, Medium, or Hard puzzle sets
- **Puzzle Selector:** Choose from 4 puzzles within each difficulty level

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

**`gui.py`**
- Tkinter-based graphical interface with responsive design
- `ScrollableFrame` class for handling overflow on systems with many options
- `SudokuGUI` class manages UI state, user interactions, and rendering
- Proportional sizing ensures grid cells scale correctly on all displays
- Real-time input validation with user-friendly error messaging
- Cell sizes adjust based on window dimensions while maintaining 1:1 aspect ratio

**`algorithms.py`**
- Core CSP solving algorithms with full type hints
- `ac3_algorithm()`: Arc Consistency-3 constraint propagation
- `backtracking_search()`: Recursive backtracking with heuristics
- `revise()`: Domain consistency verification between variables
- No external dependencies beyond Python stdlib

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

## User Interface Optimizations

### Responsive Grid Scaling

The Sudoku grid intelligently adapts to different screen resolutions:

- **Base Cell Size:** 50x50 pixels per Sudoku cell
- **Font Scaling:** Numbers render at 20pt within cells, maintaining perfect visibility
- **Dynamic Padding:** Inter-cell and inter-box spacing scales proportionally
- **Aspect Ratio:** Grid maintains perfect square geometry regardless of window size
- **Minimum Window:** 1000x650 pixels ensures all UI elements remain accessible

### Layout Architecture

**Scrollable Control Panel:**
- The right-side control panel uses a custom `ScrollableFrame` implementation
- Enables smooth scrolling when content exceeds window height
- All Algorithm, Difficulty, and Puzzle options remain fully accessible
- Mouse wheel support for smooth interaction
- Professional spacing (pady/padx) between logical sections

**Professional Spacing:**
- 10px horizontal padding from window edges
- 10px vertical padding between major sections
- 6px padding within logical groups
- 12px separators between Algorithm, Difficulty, and Puzzle sections
- Consistent button widths (16 characters) for professional appearance

---

## Implementation Highlights

### Input Validation

All board inputs are validated for:
- 9×9 grid dimensions
- Integer cell values in range [0, 9]
- Consistent Sudoku constraints across peers
- Position-aware error messages showing exact cell location

### Error Handling

- Invalid puzzle selection detection
- Non-numeric input rejection with user feedback
- Out-of-range value detection and reporting
- Unsolvable board identification
- Graceful error messaging for all edge cases

### Performance Optimization

- Efficient domain initialization
- Precomputed neighbor relationships
- Minimal memory overhead during solving
- No redundant constraint checks
- Precision timing without performance impact

---

## Development & Deployment

### Project Structure

```
sudoku_project/
├── algorithms.py              # Core solving algorithms
├── csp.py                     # CSP model definition
├── dataset.py                 # Puzzle database
├── gui.py                     # Tkinter interface (refactored for responsiveness)
├── main.py                    # Application entry point
├── test_solver.py             # Comprehensive test suite
├── requirements.txt           # Dependencies
├── .gitignore                 # GitHub configuration
├── README.md                  # Project documentation
└── CODE_EXAMPLES.md           # Code quality highlights
```

### Code Quality Standards

- **Type Hints:** Full static type annotations throughout
- **Clean Code:** Self-documenting variable and function names
- **No Comments:** Code clarity through architectural design
- **Formatting:** Spacious style with logical grouping
- **Testing:** Compatible with pytest and mypy validation
- **Responsive:** UI adapts gracefully to display resolutions

### Deployment to GitHub

To push to the repository:

```bash
git add .
git commit -m "UI Layout Refinement: Responsive design for all display resolutions"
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

- **v1.1.0** - UI Layout Refinement
  - Fixed cell scaling and clipping issues
  - Implemented responsive ScrollableFrame for control panel
  - Optimized grid rendering for high-resolution displays
  - Enhanced professional spacing and aesthetics
  - All options now fully accessible on any screen size

- **v1.0.0** - Production release with enterprise architecture
  - Complete code refactor with type hints
  - Enhanced error handling and validation
  - Unique puzzle set with varied difficulties
  - Professional documentation
  - GitHub-ready deployment structure
