"""
Renders the 9x9 Sudoku grid with Roman numeral display.
"""

import pygame
from ui.text_display import TextDisplay
from utils.constants import *
from utils.roman_converter import RomanConverter


class GridRenderer:
    def __init__(self, screen, text_display: TextDisplay):
        self.screen = screen
        self.text = text_display
        # Track which cells need redraw
        self.dirty_cells = set()
        # Grid offset from top (below title banner)
        self.grid_offset_y = 100
        # Grid offset from sides (to account for pillars)
        self.grid_offset_x = 80

    def mark_dirty(self, row, col):
        """Flag a cell for redraw on next frame."""
        self.dirty_cells.add((row, col))

    def mark_all_dirty(self):
        """Force a full redraw on next frame."""
        self.dirty_cells = {(r, c) for r in range(9) for c in range(9)}

    def draw_grid_optimized(self, game_state, force_full=False):
        """Only redraw changed cells, or all if force_full=True."""
        if force_full:
            # Draw all cells
            for row in range(9):
                for col in range(9):
                    self.draw_cell(row, col, game_state)
            self.dirty_cells.clear()
        elif self.dirty_cells:
            for row, col in self.dirty_cells:
                self.draw_cell(row, col, game_state)
            self.dirty_cells.clear()

    def draw_cell(self, row, col, game_state):
        """Draw individual cell with beautiful, accessible styling."""
        x = col * CELL_SIZE + self.grid_offset_x
        y = row * CELL_SIZE + self.grid_offset_y
        rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)

        # Elegant alternating cell background for visual rhythm
        # Alternate every 3 cells to match 3x3 subgrids
        subgrid_row = row // 3
        subgrid_col = col // 3
        is_alt = (subgrid_row + subgrid_col) % 2 == 0
        cell_bg = CELL_ALT if is_alt else CELL_BG
        pygame.draw.rect(self.screen, cell_bg, rect)
        
        # Subtle inner border for elegance
        inner_rect = pygame.Rect(x + 1, y + 1, CELL_SIZE - 2, CELL_SIZE - 2)
        pygame.draw.rect(self.screen, GRID_SUBTLE, inner_rect, 1)

        # Beautiful, clear highlight for selected cell
        if game_state.selected_cell and game_state.selected_cell == (row, col):
            # Elegant highlight with rounded corners effect
            highlight_rect = pygame.Rect(x + 3, y + 3, CELL_SIZE - 6, CELL_SIZE - 6)
            pygame.draw.rect(self.screen, CELL_SELECTED, highlight_rect)
            # Elegant gold border
            pygame.draw.rect(self.screen, ACCENT_GOLD, highlight_rect, 3)
            # Soft inner glow
            inner_glow = pygame.Rect(x + 5, y + 5, CELL_SIZE - 10, CELL_SIZE - 10)
            pygame.draw.rect(self.screen, CELL_HOVER, inner_glow)

        # Draw cell value as Roman numeral - large, beautiful, high contrast
        value = game_state.board[row][col]
        if value != 0:
            roman = RomanConverter.to_roman(value)
            is_initial = game_state.initial_board[row][col] != 0
            
            # Beautiful, high contrast colors
            text_color = TEXT_USER if not is_initial else TEXT_INITIAL
            outline_color = TEXT_DARK if not is_initial else ACCENT_DARK
            
            # Elegant text rendering with subtle effects for beauty
            self.text.draw_text(
                roman,
                x + CELL_SIZE // 2,
                y + CELL_SIZE // 2,
                font=self.text.cell_font,
                color=text_color,
                align="center",
                outline_px=2,  # Clear outline for readability
                outline_color=outline_color,
                shadow=True,  # Subtle shadow for depth
                shadow_offset=(1, 1),
                shadow_color=(200, 200, 200),
                gold_gradient=is_initial,  # Elegant gradient for initial clues
            )

    def draw_lines(self):
        """Draw elegant, clear grid lines."""
        for i in range(10):
            # Elegant line styling - thicker for 3x3 boundaries
            is_bold = i % 3 == 0
            thickness = SUBGRID_LINE_WIDTH if is_bold else GRID_LINE_WIDTH
            line_color = GRID_BOLD if is_bold else GRID_LINE
            y_pos = i * CELL_SIZE + self.grid_offset_y
            x_pos = i * CELL_SIZE + self.grid_offset_x
            
            # Horizontal lines with elegant styling
            if is_bold:
                # Double line effect for bold boundaries
                pygame.draw.line(
                    self.screen, GRID_BOLD,
                    (self.grid_offset_x, y_pos), 
                    (GRID_SIZE + self.grid_offset_x, y_pos),
                    thickness
                )
            else:
                pygame.draw.line(
                    self.screen, line_color,
                    (self.grid_offset_x, y_pos), 
                    (GRID_SIZE + self.grid_offset_x, y_pos),
                    thickness
                )
            
            # Vertical lines with elegant styling
            if is_bold:
                pygame.draw.line(
                    self.screen, GRID_BOLD,
                    (x_pos, self.grid_offset_y), 
                    (x_pos, GRID_SIZE + self.grid_offset_y),
                    thickness
                )
            else:
                pygame.draw.line(
                    self.screen, line_color,
                    (x_pos, self.grid_offset_y), 
                    (x_pos, GRID_SIZE + self.grid_offset_y),
                    thickness
                )
