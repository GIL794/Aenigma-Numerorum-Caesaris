"""
Sudoku solving using recursive backtracking algorithm.
Generates valid complete boards for puzzle creation.
"""

import random
from typing import List

class SudokuSolver:
    @staticmethod
    def is_valid(board: List[List[int]], row: int, col: int, num: int) -> bool:
        """
        Validate number placement according to Sudoku rules.
        
        Args:
            board: 9x9 grid with integers 0-9 (0 = empty)
            row: Target row index (0-8)
            col: Target column index (0-8)
            num: Number to validate (1-9)
        
        Returns:
            True if placement is valid, False otherwise
        """
        # Check row constraint
        if num in board[row]:
            return False
        
        # Check column constraint
        for r in range(9):
            if board[r][col] == num:
                return False
        
        # Check 3x3 subgrid constraint
        subgrid_row, subgrid_col = 3 * (row // 3), 3 * (col // 3)
        for r in range(subgrid_row, subgrid_row + 3):
            for c in range(subgrid_col, subgrid_col + 3):
                if board[r][c] == num:
                    return False
        
        return True
    
    @staticmethod
    def solve(board: List[List[int]], randomize: bool = False) -> bool:
        """
        Solve Sudoku using backtracking with optional randomization.
        
        Args:
            board: 9x9 grid to solve (modified in-place)
            randomize: Shuffle number candidates for varied solutions
        
        Returns:
            True if solvable, False otherwise
        """
        # Find next empty cell
        for row in range(9):
            for col in range(9):
                if board[row][col] == 0:
                    # Generate candidate numbers
                    candidates = list(range(1, 10))
                    if randomize:
                        random.shuffle(candidates)
                    
                    for num in candidates:
                        if SudokuSolver.is_valid(board, row, col, num):
                            board[row][col] = num
                            
                            # Recursively attempt to solve
                            if SudokuSolver.solve(board, randomize):
                                return True
                            
                            # Backtrack if solution not found
                            board[row][col] = 0
                    
                    return False  # No valid number found
        
        return True  # All cells filled successfully
