"""
Validation layer for user inputs and game logic.
"""

from utils.roman_converter import RomanConverter

class Validator:
    @staticmethod
    def validate_board(board, row, col, value):
        """
        Comprehensive validation of number placement.
        
        Returns:
            (is_valid: bool, error_message: str)
        """
        if not 1 <= value <= 9:
            return False, "Value must be between 1-9"
        
        # Check row uniqueness
        if value in [board[row][c] for c in range(9) if c != col]:
            return False, f"Roman numeral {RomanConverter.to_roman(value)} already exists in row"
        
        # Check column uniqueness
        if value in [board[r][col] for r in range(9) if r != row]:
            return False, f"Roman numeral {RomanConverter.to_roman(value)} already exists in column"
        
        # Check subgrid uniqueness
        subgrid_row, subgrid_col = 3 * (row // 3), 3 * (col // 3)
        for r in range(subgrid_row, subgrid_row + 3):
            for c in range(subgrid_col, subgrid_col + 3):
                if (r, c) != (row, col) and board[r][c] == value:
                    return False, f"Roman numeral {RomanConverter.to_roman(value)} already exists in 3×3 grid"
        
        return True, ""
    
    @staticmethod
    def is_board_complete(board):
        """Check if all cells are filled."""
        return all(board[r][c] != 0 for r in range(9) for c in range(9))
    
    @staticmethod
    def is_board_valid(board):
        """Validate entire board configuration."""
        for row in range(9):
            for col in range(9):
                if board[row][col] != 0:
                    value = board[row][col]
                    board[row][col] = 0  # Temporarily clear
                    is_valid, _ = Validator.validate_board(board, row, col, value)
                    board[row][col] = value  # Restore
                    if not is_valid:
                        return False
        return True
