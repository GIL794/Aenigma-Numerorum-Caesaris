"""
Display on-screen game rules and Roman numeral reference.
"""

import pygame
from utils.constants import *

class RulesPanel:
    def __init__(self, screen):
        self.screen = screen
        self.title_font = pygame.font.SysFont('Arial', 48, bold=True)
        self.text_font = pygame.font.SysFont('Arial', FONT_SIZE_RULES)
    
    def draw(self):
        """Render rules screen with full instructions - clear and readable."""
        # Clean, accessible background
        self.screen.fill(BG_COLOR)
        
        y_offset = 50
        
        # Title
        title = self.title_font.render("Game Rules", True, COLOR_BLACK)
        title_rect = title.get_rect(center=(WINDOW_WIDTH//2, y_offset))
        self.screen.blit(title, title_rect)
        y_offset += 80
        
        # Roman numeral reference
        numeral_text = [
            "Roman Numeral Reference:",
            "I = 1    II = 2    III = 3    IV = 4    V = 5",
            "VI = 6    VII = 7    VIII = 8    IX = 9",
            "",
            "Sudoku Rules:",
            "• Each row must contain I through IX exactly once",
            "• Each column must contain I through IX exactly once",
            "• Each 3×3 grid must contain I through IX exactly once",
            "",
            "Controls:",
            "• Click a cell to select it",
            "• Press 1-9 to enter Roman numeral",
            "• Press Backspace/Delete to clear cell",
            "• Click 'Hint' to reveal selected cell",
            "• Click 'Shuffle' to start new game",
            "• Click 'Pause' to save and pause",
            "",
            "Press ESC to return to game"
        ]
        
        for line in numeral_text:
            text_surface = self.text_font.render(line, True, COLOR_BLACK)
            self.screen.blit(text_surface, (50, y_offset))
            y_offset += 35
