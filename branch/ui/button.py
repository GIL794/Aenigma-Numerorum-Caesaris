"""
Reusable button UI component - clear and accessible.
"""

import pygame
from utils.constants import *

class Button:
    def __init__(self, x, y, width, height, text):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = pygame.font.SysFont('Arial', FONT_SIZE_BUTTON, bold=True)
        # Beautiful, accessible colors
        self.color_normal = BUTTON_BG
        self.color_hover = BUTTON_HOVER
        self.current_color = self.color_normal
    
    def is_clicked(self, mouse_x, mouse_y) -> bool:
        """Check if button was clicked at given coordinates."""
        return self.rect.collidepoint(mouse_x, mouse_y)
    
    def update_hover(self, mouse_pos):
        """Update appearance based on mouse position."""
        if self.rect.collidepoint(mouse_pos):
            self.current_color = self.color_hover
        else:
            self.current_color = self.color_normal
    
    def draw(self, screen):
        """Render button to screen - beautiful and accessible."""
        # Update hover state
        mouse_pos = pygame.mouse.get_pos()
        self.update_hover(mouse_pos)
        is_hovered = self.current_color == self.color_hover
        
        # Beautiful button background with subtle gradient
        bg_color = BUTTON_HOVER if is_hovered else BUTTON_BG
        for y in range(self.rect.top, self.rect.bottom):
            ratio = (y - self.rect.top) / max(self.rect.height, 1)
            if is_hovered:
                r = int(BUTTON_HOVER[0] * (1 - ratio * 0.1) + BUTTON_ACTIVE[0] * (ratio * 0.1))
                g = int(BUTTON_HOVER[1] * (1 - ratio * 0.1) + BUTTON_ACTIVE[1] * (ratio * 0.1))
                b = int(BUTTON_HOVER[2] * (1 - ratio * 0.1) + BUTTON_ACTIVE[2] * (ratio * 0.1))
            else:
                r = int(BUTTON_BG[0] * (1 - ratio * 0.05))
                g = int(BUTTON_BG[1] * (1 - ratio * 0.05))
                b = int(BUTTON_BG[2] * (1 - ratio * 0.05))
            pygame.draw.line(screen, (r, g, b), (self.rect.left, y), (self.rect.right, y))
        
        # Elegant border - thicker when hovered
        border_color = ACCENT_GOLD if is_hovered else BUTTON_BORDER
        border_width = 3 if is_hovered else 2
        pygame.draw.rect(screen, border_color, self.rect, border_width)
        
        # Subtle inner highlight when hovered
        if is_hovered:
            inner = pygame.Rect(self.rect.left + 2, self.rect.top + 2, self.rect.width - 4, 6)
            pygame.draw.rect(screen, ACCENT_SOFT, inner)
        
        # Draw button text - clear and readable
        text_color = BUTTON_TEXT
        text_surface = self.font.render(self.text, True, text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)
