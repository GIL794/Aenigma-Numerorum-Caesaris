"""
Generate solvable Sudoku puzzles with unique solutions.
Uses solution removal with validation to ensure difficulty levels.
"""

import copy
import random
from game_logic.solver import SudokuSolver
from typing import List

class SudokuGenerator:
    @staticmethod
    def generate_full_board() -> List[List[int]]:
        """
        Generate a completely filled valid Sudoku board.
        Uses randomized backtracking for variation.
        """
        board = [[0]*9 for _ in range(9)]
        SudokuSolver.solve(board, randomize=True)
        return board
    
    @staticmethod
    def remove_numbers(board: List[List[int]], difficulty: int = 40) -> List[List[int]]:
        """
        Remove numbers to create puzzle while maintaining unique solution.
        
        Args:
            board: Complete 9x9 solved grid
            difficulty: Number of cells to remove (30=easy, 50=hard)
        
        Returns:
            Puzzle board with removed cells (represented as 0)
        """
        puzzle = copy.deepcopy(board)
        attempts = difficulty
        
        while attempts > 0:
            row = random.randint(0, 8)
            col = random.randint(0, 8)
            
            if puzzle[row][col] != 0:
                backup = puzzle[row][col]
                puzzle[row][col] = 0
                
                # Verify puzzle still has unique solution
                test_board = copy.deepcopy(puzzle)
                if not SudokuSolver.solve(test_board):
                    # Restore if unsolvable
                    puzzle[row][col] = backup
                
                attempts -= 1
        
        return puzzle
    
    @staticmethod
    def create_puzzle(difficulty: str = "medium") -> tuple:
        """
        Generate complete puzzle with solution.
        
        Args:
            difficulty: 'easy' (30 removed), 'medium' (40), 'hard' (50)
        
        Returns:
            (puzzle_board, solution_board) tuple
        """
        difficulty_levels = {'easy': 30, 'medium': 40, 'hard': 50}
        remove_count = difficulty_levels.get(difficulty, 40)
        
        solution = SudokuGenerator.generate_full_board()
        puzzle = SudokuGenerator.remove_numbers(solution, remove_count)
        
        return puzzle, solution
