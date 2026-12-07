# ui/text_display.py
# Centralized text rendering with Roman-styled options:
# - Shadows, outlines, gold gradient fills
# - Caching for performance
# - Paragraph/word-wrap helpers
# - Optional decorative banners support via injected assets

from __future__ import annotations
import pygame
from typing import Dict, Tuple, Optional

Color = Tuple[int, int, int]

class TextDisplay:
    def __init__(
        self,
        screen: pygame.Surface,
        base_font_name: Optional[str] = None,
        cell_font_size: int = 48,
        ui_font_size: int = 32,
        title_font_size: int = 56,
        cache_size: int = 512,
    ):
        self.screen = screen
        self.base_font_name = base_font_name  # None -> SysFont fallback
        self.cell_font = pygame.font.SysFont(base_font_name, cell_font_size)
        self.ui_font = pygame.font.SysFont(base_font_name, ui_font_size)
        self.title_font = pygame.font.SysFont(base_font_name, title_font_size, bold=True)

        # Simple dict cache; key -> rendered surface
        self._cache: Dict[Tuple, pygame.Surface] = {}
        self._cache_size = cache_size

    # ------------------------
    # Public high-level drawing
    # ------------------------
    def draw_text(
        self,
        text: str,
        x: int,
        y: int,
        font: Optional[pygame.font.Font] = None,
        color: Color = (0, 0, 0),
        align: str = "topleft",
        shadow: bool = True,
        shadow_offset: Tuple[int, int] = (2, 2),
        shadow_color: Color = (0, 0, 0),
        outline_px: int = 0,
        outline_color: Color = (0, 0, 0),
        gold_gradient: bool = False,
        gold_top: Color = (255, 242, 174),     # light gold highlight
        gold_bottom: Color = (212, 175, 55),   # base gold
        max_width: Optional[int] = None,
        antialias: bool = True,
    ) -> pygame.Rect:
        """Draw styled text at a given anchor with optional gradient/outline/shadow."""
        if font is None:
            font = self.ui_font

        surf = self._render_rich_text(
            text=text,
            font=font,
            color=color,
            antialias=antialias,
            shadow=shadow,
            shadow_offset=shadow_offset,
            shadow_color=shadow_color,
            outline_px=outline_px,
            outline_color=outline_color,
            gold_gradient=gold_gradient,
            gold_top=gold_top,
            gold_bottom=gold_bottom,
            max_width=max_width,
        )

        rect = surf.get_rect().copy()
        setattr(rect, align, (x, y))
        self.screen.blit(surf, rect)
        return rect

    def draw_paragraph(
        self,
        text: str,
        x: int,
        y: int,
        width: int,
        line_spacing: int = 6,
        font: Optional[pygame.font.Font] = None,
        color: Color = (0, 0, 0),
        shadow: bool = False,
        outline_px: int = 0,
        gold_gradient: bool = False,
        align: str = "topleft",
    ) -> pygame.Rect:
        """Word-wrap paragraph within width and render line-by-line."""
        if font is None:
            font = self.ui_font

        words = text.split(" ")
        lines = []
        cur_line = ""
        for w in words:
            test = (cur_line + " " + w).strip()
            if font.size(test)[0] <= width:
                cur_line = test
            else:
                if cur_line:
                    lines.append(cur_line)
                cur_line = w
        if cur_line:
            lines.append(cur_line)

        max_w = 0
        total_h = 0
        line_surfs = []
        for line in lines:
            surf = self._render_rich_text(
                text=line,
                font=font,
                color=color,
                antialias=True,
                shadow=shadow,
                shadow_offset=(2, 2),
                shadow_color=(0, 0, 0),
                outline_px=outline_px,
                outline_color=(0, 0, 0),
                gold_gradient=gold_gradient,
            )
            line_surfs.append(surf)
            r = surf.get_rect()
            max_w = max(max_w, r.width)
            total_h += r.height + line_spacing

        para_surf = pygame.Surface((max_w, total_h), pygame.SRCALPHA)
        cursor_y = 0
        for ls in line_surfs:
            para_surf.blit(ls, (0, cursor_y))
            cursor_y += ls.get_height() + line_spacing

        rect = para_surf.get_rect().copy()
        setattr(rect, align, (x, y))
        self.screen.blit(para_surf, rect)
        return rect

    def draw_banner(
        self,
        text: str,
        center_x: int,
        y: int,
        laurel_left: Optional[pygame.Surface] = None,
        laurel_right: Optional[pygame.Surface] = None,
        pillar_left: Optional[pygame.Surface] = None,
        pillar_right: Optional[pygame.Surface] = None,
        color: Color = (212, 175, 55),
        outline_px: int = 2,
        outline_color: Color = (0, 0, 0),
        gold_gradient: bool = True,
    ) -> pygame.Rect:
        """Render a title banner flanked by laurels/pillars if provided."""
        title_rect = self.draw_text(
            text=text,
            x=center_x,
            y=y,
            font=self.title_font,
            color=color,
            align="midtop",
            outline_px=outline_px,
            outline_color=outline_color,
            gold_gradient=gold_gradient,
        )

        # Decorative assets
        if laurel_left:
            lr = laurel_left.get_rect()
            lr.midright = (title_rect.left - 20, title_rect.centery)
            self.screen.blit(laurel_left, lr)

        if laurel_right:
            rr = laurel_right.get_rect()
            rr.midleft = (title_rect.right + 20, title_rect.centery)
            self.screen.blit(laurel_right, rr)

        # Optional pillars at sides
        if pillar_left:
            pr = pillar_left.get_rect()
            pr.midleft = (10, title_rect.bottom + 10)
            self.screen.blit(pillar_left, pr)

        if pillar_right:
            pr = pillar_right.get_rect()
            pr.midright = (self.screen.get_width() - 10, title_rect.bottom + 10)
            self.screen.blit(pillar_right, pr)

        return title_rect

    # ------------------------
    # Internal rendering
    # ------------------------
    def _render_rich_text(
        self,
        text: str,
        font: pygame.font.Font,
        color: Color,
        antialias: bool,
        shadow: bool,
        shadow_offset: Tuple[int, int],
        shadow_color: Color,
        outline_px: int,
        outline_color: Color,
        gold_gradient: bool,
        gold_top: Color = (255, 242, 174),
        gold_bottom: Color = (212, 175, 55),
        max_width: Optional[int] = None,
    ) -> pygame.Surface:
        key = (
            text, font.get_height(), font.get_bold(), font.get_italic(),
            color, antialias, shadow, shadow_offset, shadow_color,
            outline_px, outline_color, gold_gradient, gold_top, gold_bottom, max_width
        )
        if key in self._cache:
            return self._cache[key]

        # Base text surface (white to act as alpha-mask if gradient is used)
        base_color = (255, 255, 255) if gold_gradient else color
        text_surf = font.render(text, antialias, base_color)

        if max_width and text_surf.get_width() > max_width:
            # Simple horizontal scale-down if needed
            scale = max_width / float(text_surf.get_width())
            new_size = (int(text_surf.get_width() * scale), int(text_surf.get_height() * scale))
            text_surf = pygame.transform.smoothscale(text_surf, new_size)

        # Optional gold gradient fill using text alpha as mask
        if gold_gradient:
            grad = self._vertical_gradient(text_surf.get_size(), gold_top, gold_bottom)
            # Use the text alpha as mask: multiply gradient by text alpha
            grad.blit(text_surf, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
            text_main = grad
        else:
            text_main = text_surf

        # Optional outline: draw expanded multiple offsets
        if outline_px > 0:
            outline_surf = pygame.Surface(
                (text_main.get_width() + 2 * outline_px, text_main.get_height() + 2 * outline_px),
                pygame.SRCALPHA
            )
            # render outline base from non-gradient text for crisp edges
            outline_base = font.render(text, antialias, outline_color)
            for ox in range(-outline_px, outline_px + 1):
                for oy in range(-outline_px, outline_px + 1):
                    if ox == 0 and oy == 0:
                        continue
                    outline_surf.blit(outline_base, (ox + outline_px, oy + outline_px))
            outline_surf.blit(text_main, (outline_px, outline_px))
            text_main = outline_surf

        # Optional shadow behind the result
        if shadow:
            shadow_surf = pygame.Surface(
                (text_main.get_width() + abs(shadow_offset[0]), text_main.get_height() + abs(shadow_offset[1])),
                pygame.SRCALPHA
            )
            # Draw blurred-like shadow via alpha drop (single pass)
            shadow_layer = font.render(text, antialias, shadow_color)
            shadow_surf.blit(shadow_layer, (max(shadow_offset[0], 0), max(shadow_offset[1], 0)))
            shadow_surf.blit(text_main, (0, 0))
            text_main = shadow_surf

        # Maintain simple cache
        if len(self._cache) >= self._cache_size:
            self._cache.clear()
        self._cache[key] = text_main
        return text_main

    @staticmethod
    def _vertical_gradient(size: Tuple[int, int], top: Color, bottom: Color) -> pygame.Surface:
        w, h = size
        surf = pygame.Surface((w, h), pygame.SRCALPHA)
        # draw scanlines
        for y in range(h):
            t = y / max(h - 1, 1)
            r = int(top[0] * (1 - t) + bottom[0] * t)
            g = int(top[1] * (1 - t) + bottom[1] * t)
            b = int(top[2] * (1 - t) + bottom[2] * t)
            pygame.draw.line(surf, (r, g, b), (0, y), (w, y))
        return surf
# End of ui/text_display.py