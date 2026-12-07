"""
Roman numeral conversion utilities for Sudoku game.
Handles bidirectional conversion between integers 1-9 and Roman numerals I-IX.
"""

class RomanConverter:
    # Mapping following subtractive notation rules
    ARABIC_TO_ROMAN = {
        1: 'I', 2: 'II', 3: 'III', 4: 'IV', 5: 'V',
        6: 'VI', 7: 'VII', 8: 'VIII', 9: 'IX'
    }
    
    ROMAN_TO_ARABIC = {v: k for k, v in ARABIC_TO_ROMAN.items()}
    
    @staticmethod
    def to_roman(num: int) -> str:
        """Convert integer (1-9) to Roman numeral."""
        if not 1 <= num <= 9:
            raise ValueError(f"Number must be 1-9, got {num}")
        return RomanConverter.ARABIC_TO_ROMAN[num]
    
    @staticmethod
    def to_arabic(roman: str) -> int:
        """Convert Roman numeral (I-IX) to integer."""
        roman = roman.upper().strip()
        if roman not in RomanConverter.ROMAN_TO_ARABIC:
            raise ValueError(f"Invalid Roman numeral: {roman}")
        return RomanConverter.ROMAN_TO_ARABIC[roman]
    
    @staticmethod
    def is_valid_roman(text: str) -> bool:
        """Validate if string is a proper Roman numeral (I-IX)."""
        return text.upper().strip() in RomanConverter.ROMAN_TO_ARABIC
