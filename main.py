import tkinter as tk
import sys
from gui import SudokuGUI


def main() -> None:
    
    try:
        root = tk.Tk()
        app = SudokuGUI(root)
        root.mainloop()
    except Exception as e:
        print(f"Fatal error: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
