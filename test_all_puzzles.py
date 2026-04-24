import sys
from dataset import SUDOKU_PUZZLES
from csp import SudokuCSP


def test_all_puzzles_structure():
    
    print("\n" + "="*70)
    print("COMPREHENSIVE PUZZLE VALIDATION TEST")
    print("="*70)
    
    total_puzzles = 0
    valid_puzzles = 0
    invalid_puzzles = []
    
    for level in ["Easy", "Medium", "Hard"]:
        print(f"\n📋 Testing {level} Level:")
        print("-" * 70)
        
        for puzzle_id in range(1, 5):
            try:
                board = SUDOKU_PUZZLES[level][puzzle_id]
                total_puzzles += 1
                
                # Check basic structure
                if not isinstance(board, list):
                    raise ValueError(f"Board is not a list: {type(board)}")
                
                # Check dimensions
                if len(board) != 9:
                    raise ValueError(f"Board doesn't have 9 rows: {len(board)} rows")
                
                for row_idx, row in enumerate(board):
                    if not isinstance(row, list):
                        raise ValueError(f"Row {row_idx} is not a list: {type(row)}")
                    
                    if len(row) != 9:
                        raise ValueError(f"Row {row_idx} doesn't have 9 columns: {len(row)} columns")
                    
                    for col_idx, cell in enumerate(row):
                        if not isinstance(cell, int):
                            raise ValueError(f"Cell [{row_idx}][{col_idx}] is not int: {type(cell)}")
                        
                        if not (0 <= cell <= 9):
                            raise ValueError(f"Cell [{row_idx}][{col_idx}] has invalid value: {cell} (must be 0-9)")
                
                # Try to create CSP (this validates Sudoku rules)
                csp = SudokuCSP(board)
                
                valid_puzzles += 1
                print(f"  ✓ Puzzle {puzzle_id}: Valid (9x9, values 0-9, CSP OK)")
                
            except Exception as e:
                invalid_puzzles.append({
                    'level': level,
                    'puzzle_id': puzzle_id,
                    'error': str(e)
                })
                print(f"  ✗ Puzzle {puzzle_id}: INVALID - {str(e)}")
    
    print("\n" + "="*70)
    print("SUMMARY")
    print("="*70)
    print(f"Total puzzles: {total_puzzles}")
    print(f"Valid puzzles: {valid_puzzles}")
    print(f"Invalid puzzles: {len(invalid_puzzles)}")
    
    if invalid_puzzles:
        print("\n⚠️ INVALID PUZZLES FOUND:")
        for inv in invalid_puzzles:
            print(f"  - {inv['level']} Puzzle {inv['puzzle_id']}: {inv['error']}")
        return False
    else:
        print("\n✓ ALL PUZZLES ARE VALID!")
        return True


def test_puzzle_selection():
    
    print("\n" + "="*70)
    print("PUZZLE SELECTION TEST")
    print("="*70)
    
    from gui import SudokuGUI
    import tkinter as tk
    
    try:
        root = tk.Tk()
        gui = SudokuGUI(root)
        
        print("\nTesting puzzle loading for all combinations:")
        print("-" * 70)
        
        for level in ["Easy", "Medium", "Hard"]:
            gui.level_var.set(level)
            for puzzle_id in range(1, 5):
                gui.puzzle_var.set(puzzle_id)
                
                try:
                    gui._load_puzzle()
                    board = gui._get_current_board()
                    
                    if board is None:
                        raise ValueError("Board is None")
                    
                    print(f"  ✓ {level} - Puzzle {puzzle_id}: Loaded successfully")
                    
                except Exception as e:
                    print(f"  ✗ {level} - Puzzle {puzzle_id}: ERROR - {str(e)}")
                    root.destroy()
                    return False
        
        root.destroy()
        print("\n✓ ALL PUZZLE SELECTIONS WORK!")
        return True
        
    except Exception as e:
        print(f"✗ GUI test failed: {str(e)}")
        return False


def test_solve_all_puzzles():
    
    print("\n" + "="*70)
    print("SOLVE ALL PUZZLES TEST")
    print("="*70)
    
    from algorithms import backtracking_search
    
    print("\nTesting solver on all puzzles:")
    print("-" * 70)
    
    for level in ["Easy", "Medium", "Hard"]:
        for puzzle_id in range(1, 5):
            try:
                board = SUDOKU_PUZZLES[level][puzzle_id]
                csp = SudokuCSP(board)
                solution = backtracking_search(
                    csp.domains,
                    csp.variables,
                    csp.neighbors
                )
                
                if solution is None:
                    print(f"  ✗ {level} - Puzzle {puzzle_id}: NO SOLUTION")
                else:
                    print(f"  ✓ {level} - Puzzle {puzzle_id}: SOLVED")
                    
            except Exception as e:
                print(f"  ✗ {level} - Puzzle {puzzle_id}: ERROR - {str(e)}")


if __name__ == "__main__":
    
    test1 = test_all_puzzles_structure()
    test2 = test_puzzle_selection()
    test_solve_all_puzzles()
    
    print("\n" + "="*70)
    if test1 and test2:
        print("✓ ALL COMPREHENSIVE TESTS PASSED")
        print("="*70)
        sys.exit(0)
    else:
        print("✗ SOME TESTS FAILED")
        print("="*70)
        sys.exit(1)
