"""
Visual effects utilities for enhanced rendering.
"""

import pygame
from typing import Tuple
from utils.constants import *


def draw_gradient_background(surface, color1, color2, vertical=True):
    """Draw a gradient background."""
    width, height = surface.get_size()
    if vertical:
        for y in range(height):
            ratio = y / height
            r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
            g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
            b = int(color1[2] * (1 - ratio) + color2[2] * ratio)
            pygame.draw.line(surface, (r, g, b), (0, y), (width, y))
    else:
        for x in range(width):
            ratio = x / width
            r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
            g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
            b = int(color1[2] * (1 - ratio) + color2[2] * ratio)
            pygame.draw.line(surface, (r, g, b), (x, 0), (x, height))


def draw_glow_effect(surface, rect, color, intensity=3):
    """Draw a soft glow effect around a rectangle."""
    for i in range(intensity):
        alpha = 30 - i * 8
        glow_surf = pygame.Surface((rect.width + i * 4, rect.height + i * 4), pygame.SRCALPHA)
        pygame.draw.rect(glow_surf, (*color, alpha), glow_surf.get_rect(), border_radius=5)
        glow_rect = glow_surf.get_rect(center=rect.center)
        surface.blit(glow_surf, glow_rect)


def draw_shadow(surface, rect, offset=(3, 3), blur=5, alpha=100):
    """Draw a shadow behind a rectangle."""
    shadow_surf = pygame.Surface((rect.width + blur * 2, rect.height + blur * 2), pygame.SRCALPHA)
    shadow_rect = shadow_surf.get_rect()
    pygame.draw.rect(shadow_surf, (0, 0, 0, alpha), shadow_rect, border_radius=5)
    shadow_pos = (rect.x - blur + offset[0], rect.y - blur + offset[1])
    surface.blit(shadow_surf, shadow_pos)


def draw_marble_texture(surface, rect, base_color, variation=15):
    """Draw a subtle marble-like texture."""
    import random
    random.seed(42)  # Consistent texture
    for y in range(rect.top, rect.bottom, 2):
        for x in range(rect.left, rect.right, 2):
            if random.random() > 0.7:
                var = random.randint(-variation, variation)
                r = max(0, min(255, base_color[0] + var))
                g = max(0, min(255, base_color[1] + var))
                b = max(0, min(255, base_color[2] + var))
                pygame.draw.rect(surface, (r, g, b), (x, y, 2, 2))

