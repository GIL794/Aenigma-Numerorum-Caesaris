"""
Main menu panel with title, description, and navigation options.
"""

import pygame
import os
from typing import Optional
from utils.constants import *
from ui.text_display import TextDisplay


class MenuPanel:
    def __init__(self, screen, text_display: TextDisplay):
        self.screen = screen
        self.text = text_display
        self.has_save = os.path.exists("save_game.json")
        
    def draw(self, laurel_left=None, laurel_right=None):
        """Render the main menu screen - beautiful and accessible."""
        # Beautiful, elegant background
        self.screen.fill(BG_COLOR)
        
        # Elegant decorative pillars
        self.draw_pillars()
        
        # Title banner at top
        title_y = 40
        self.text.draw_banner(
            text="AENIGMA NUMERORUM CAESARIS",
            center_x=self.screen.get_width() // 2,
            y=title_y,
            laurel_left=laurel_left,
            laurel_right=laurel_right,
            color=GOLD_BASE,
            outline_px=2,
            gold_gradient=True
        )
        
        # Description text below title - clear and readable
        desc_y = title_y + 100
        description = "Ludus Mentis ad Gloriam Imperii"
        subtitle = "A Roman Numeral Sudoku Challenge"
        subtitle2 = "Designed for clarity and accessibility"
        
        # Main description - clear, readable
        self.text.draw_text(
            description,
            x=self.screen.get_width() // 2,
            y=desc_y,
            font=pygame.font.SysFont(None, 32, bold=True),
            color=TEXT_INITIAL,
            align="midtop",
            shadow=False,
            outline_px=1,
            gold_gradient=False
        )
        
        # Subtitle - simple and clear
        self.text.draw_text(
            subtitle,
            x=self.screen.get_width() // 2,
            y=desc_y + 45,
            font=pygame.font.SysFont(None, 24),
            color=TEXT_DARK,
            align="midtop",
            shadow=False
        )
        
        self.text.draw_text(
            subtitle2,
            x=self.screen.get_width() // 2,
            y=desc_y + 75,
            font=pygame.font.SysFont(None, 20),
            color=TEXT_DARK,
            align="midtop",
            shadow=False
        )
        
    def draw_pillars(self):
        """Draw decorative Roman pillars on the sides."""
        pillar_width = 80
        pillar_height = WINDOW_HEIGHT - 40
        pillar_x_left = 20
        pillar_x_right = WINDOW_WIDTH - pillar_width - 20
        pillar_y = 20
        
        # Left pillar
        pillar_rect_left = pygame.Rect(pillar_x_left, pillar_y, pillar_width, pillar_height)
        self.draw_pillar(pillar_rect_left)
        
        # Right pillar
        pillar_rect_right = pygame.Rect(pillar_x_right, pillar_y, pillar_width, pillar_height)
        self.draw_pillar(pillar_rect_right)
        
    def draw_pillar(self, rect):
        """Draw elegant decorative pillar - beautiful and non-distracting."""
        # Elegant pillar with subtle gradient
        for y in range(rect.top, rect.bottom):
            ratio = (y - rect.top) / max(rect.height, 1)
            r = int(BG_DARK[0] * (1 - ratio * 0.1))
            g = int(BG_DARK[1] * (1 - ratio * 0.1))
            b = int(BG_DARK[2] * (1 - ratio * 0.1))
            pygame.draw.line(self.screen, (r, g, b), (rect.left, y), (rect.right, y))
        
        # Elegant vertical fluting
        num_lines = 7
        line_spacing = rect.width // (num_lines + 1)
        for i in range(1, num_lines + 1):
            x = rect.left + i * line_spacing
            pygame.draw.line(
                self.screen, GRID_LINE,
                (x, rect.top + 25), (x, rect.bottom - 25), 1
            )
        
        # Beautiful top and bottom capitals with gradients
        top_rect = pygame.Rect(rect.left - 4, rect.top, rect.width + 8, 30)
        for y in range(top_rect.top, top_rect.bottom):
            ratio = (y - top_rect.top) / max(top_rect.height, 1)
            r = int(ACCENT_GOLD[0] * (1 - ratio * 0.3) + ACCENT_BRONZE[0] * (ratio * 0.3))
            g = int(ACCENT_GOLD[1] * (1 - ratio * 0.3) + ACCENT_BRONZE[1] * (ratio * 0.3))
            b = int(ACCENT_GOLD[2] * (1 - ratio * 0.3) + ACCENT_BRONZE[2] * (ratio * 0.3))
            pygame.draw.line(self.screen, (r, g, b), (top_rect.left, y), (top_rect.right, y))
        pygame.draw.rect(self.screen, ACCENT_DARK, top_rect, 2)
        
        bottom_rect = pygame.Rect(rect.left - 4, rect.bottom - 26, rect.width + 8, 26)
        for y in range(bottom_rect.top, bottom_rect.bottom):
            ratio = (y - bottom_rect.top) / max(bottom_rect.height, 1)
            r = int(ACCENT_BRONZE[0] * (1 - ratio * 0.3) + ACCENT_GOLD[0] * (ratio * 0.3))
            g = int(ACCENT_BRONZE[1] * (1 - ratio * 0.3) + ACCENT_GOLD[1] * (ratio * 0.3))
            b = int(ACCENT_BRONZE[2] * (1 - ratio * 0.3) + ACCENT_GOLD[2] * (ratio * 0.3))
            pygame.draw.line(self.screen, (r, g, b), (bottom_rect.left, y), (bottom_rect.right, y))
        pygame.draw.rect(self.screen, ACCENT_DARK, bottom_rect, 2)
        
        # Elegant border
        pygame.draw.rect(self.screen, GRID_BOLD, rect, 2)
        # Subtle highlight
        highlight = pygame.Rect(rect.left, rect.top + 25, 2, rect.height - 50)
        pygame.draw.rect(self.screen, ACCENT_SOFT, highlight)

