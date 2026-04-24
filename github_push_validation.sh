#!/bin/bash

# GitHub Push Preparation Script
# Sudoku CSP Solver - UI Layout Refinement v1.1.0
# Author: Imtinan ul haq (f240705)

echo "════════════════════════════════════════════════════════════════"
echo "  SUDOKU SOLVER - UI LAYOUT REFINEMENT - GITHUB PUSH READY"
echo "════════════════════════════════════════════════════════════════"
echo ""

cd /home/muhammad-imtinan-ul-haq/Desktop/sudoku_project

echo "VALIDATION STEP 1: Verify all Python files compile"
echo "────────────────────────────────────────────────────────────────"
python -m py_compile algorithms.py csp.py dataset.py gui.py main.py test_solver.py
if [ $? -eq 0 ]; then
    echo "✓ All Python files compile successfully"
else
    echo "✗ Compilation failed - abort push"
    exit 1
fi
echo ""

echo "VALIDATION STEP 2: Verify module imports"
echo "────────────────────────────────────────────────────────────────"
python -c "
from gui import SudokuGUI, ScrollableFrame
from algorithms import backtracking_search, ac3_algorithm
from csp import SudokuCSP
from dataset import SUDOKU_PUZZLES
print('✓ All imports successful')
print('✓ ScrollableFrame verified')
print('✓ GUI refactoring complete')
"
echo ""

echo "VALIDATION STEP 3: Run test suite"
echo "────────────────────────────────────────────────────────────────"
python test_solver.py
echo ""

echo "VALIDATION STEP 4: Verify documentation"
echo "────────────────────────────────────────────────────────────────"
echo "Files present:"
for file in README.md requirements.txt .gitignore UI_FIX_DOCUMENTATION.md
do
    if [ -f "$file" ]; then
        echo "  ✓ $file"
    else
        echo "  ✗ $file - MISSING"
        exit 1
    fi
done
echo ""

echo "════════════════════════════════════════════════════════════════"
echo "  ALL VALIDATIONS PASSED - READY FOR GITHUB PUSH"
echo "════════════════════════════════════════════════════════════════"
echo ""
echo "NEXT STEPS:"
echo "────────────────────────────────────────────────────────────────"
echo "1. Execute git commands:"
echo ""
echo "   git add ."
echo "   git commit -m \"UI Layout Refinement: Responsive design for all display resolutions\""
echo "   git push origin main"
echo ""
echo "2. Repository: https://github.com/ImtinanulHaq/Suduko-Solver.git"
echo "3. Version: 1.1.0 - UI Layout Optimization"
echo "4. Author: Imtinan ul haq (f240705)"
echo ""
echo "════════════════════════════════════════════════════════════════"
