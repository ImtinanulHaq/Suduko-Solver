from typing import Dict, List, Tuple, Set


class SudokuCSP:
    
    def __init__(self, board: List[List[int]]) -> None:
        
        if not self._is_valid_board(board):
            raise ValueError("Invalid board: must be 9x9 with values 0-9")
        
        self.variables: List[Tuple[int, int]] = [
            (r, c) for r in range(9) for c in range(9)
        ]
        self.domains: Dict[Tuple[int, int], List[int]] = self._initialize_domains(board)
        self.neighbors: Dict[Tuple[int, int], List[Tuple[int, int]]] = self._compute_neighbors()
    
    
    def _is_valid_board(self, board: List[List[int]]) -> bool:
        
        if len(board) != 9 or any(len(row) != 9 for row in board):
            return False
        
        for row in board:
            for cell in row:
                if not isinstance(cell, int) or cell < 0 or cell > 9:
                    return False
        
        return True
    
    
    def _initialize_domains(self, board: List[List[int]]) -> Dict[Tuple[int, int], List[int]]:
        
        domains: Dict[Tuple[int, int], List[int]] = {}
        
        for r in range(9):
            for c in range(9):
                if board[r][c] != 0:
                    domains[(r, c)] = [board[r][c]]
                else:
                    domains[(r, c)] = list(range(1, 10))
        
        return domains
    
    
    def _compute_neighbors(self) -> Dict[Tuple[int, int], List[Tuple[int, int]]]:
        
        neighbors: Dict[Tuple[int, int], List[Tuple[int, int]]] = {}
        
        for r in range(9):
            for c in range(9):
                peers: Set[Tuple[int, int]] = set()
                
                for i in range(9):
                    if i != c:
                        peers.add((r, i))
                    if i != r:
                        peers.add((i, c))
                
                box_r_start = 3 * (r // 3)
                box_c_start = 3 * (c // 3)
                
                for i in range(box_r_start, box_r_start + 3):
                    for j in range(box_c_start, box_c_start + 3):
                        if (i, j) != (r, c):
                            peers.add((i, j))
                
                neighbors[(r, c)] = list(peers)
        
        return neighbors
    
    
    def is_consistent(self, 
                     var: Tuple[int, int], 
                     value: int, 
                     assignment: Dict[Tuple[int, int], int]) -> bool:
        
        for neighbor in self.neighbors[var]:
            if neighbor in assignment and assignment[neighbor] == value:
                return False
        
        return True
    
    
    def to_board(self, assignment: Dict[Tuple[int, int], int]) -> List[List[int]]:
        
        board: List[List[int]] = [[0] * 9 for _ in range(9)]
        
        for (r, c), value in assignment.items():
            board[r][c] = value
        
        return board
