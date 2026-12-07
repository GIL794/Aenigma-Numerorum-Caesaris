"""
Global configuration constants for game rendering and behavior.
"""

# Window dimensions
WINDOW_WIDTH = 720
WINDOW_HEIGHT = 850  # Extra space for buttons
GRID_SIZE = 720
CELL_SIZE = GRID_SIZE // 9  # 80 pixels per cell


# Beautiful, accessible color palette for dyscalculia support
# Appealing design with high contrast and clear readability

# Background colors - elegant and calming
BG_COLOR = (245, 242, 237)     # Warm, elegant cream background
BG_DARK = (230, 225, 218)      # Subtle darker shade for depth
BG_ACCENT = (250, 248, 245)    # Lightest accent
CELL_BG = (255, 253, 248)      # Pure, clean cell background
CELL_ALT = (250, 248, 243)     # Alternating cell for visual rhythm
CELL_SELECTED = (255, 240, 200) # Warm amber highlight - clear and appealing
CELL_HOVER = (255, 245, 220)   # Soft hover state

# Text colors - high contrast, beautiful
TEXT_DARK = (35, 30, 25)       # Rich dark brown - high contrast
TEXT_INITIAL = (180, 130, 50)  # Warm bronze for initial clues - elegant
TEXT_USER = (50, 45, 40)       # Dark brown for user entries - very clear
TEXT_ACCENT = (160, 120, 80)   # Medium brown accent

# Accent colors - elegant and appealing
ACCENT_GOLD = (210, 170, 80)   # Rich gold - beautiful and clear
ACCENT_BRONZE = (180, 140, 100) # Warm bronze
ACCENT_SOFT = (240, 230, 210)  # Soft cream accent
ACCENT_DARK = (150, 120, 90)   # Dark bronze

# Grid colors - clear and elegant
GRID_LINE = (200, 195, 185)    # Soft taupe lines - visible and elegant
GRID_BOLD = (160, 150, 140)    # Rich taupe for 3x3 boundaries - clear separation
GRID_SUBTLE = (230, 225, 220)  # Very subtle for cell borders

# Button colors - appealing and functional
BUTTON_BG = (250, 245, 238)    # Elegant button background
BUTTON_HOVER = (240, 230, 215) # Warm hover state
BUTTON_ACTIVE = (220, 210, 195) # Active state
BUTTON_TEXT = (60, 50, 40)     # Rich dark text
BUTTON_BORDER = (180, 160, 140) # Elegant border

# Legacy colors (keeping for compatibility, but simplifying usage)
PURPLE_BG = BG_COLOR           # Replaced with accessible background
MARBLE_BG = CELL_BG            # Clean cell background
MARBLE_DARK = BG_DARK
MARBLE_LIGHT = CELL_BG
GOLD_BASE = TEXT_INITIAL
GOLD_DARK = TEXT_INITIAL
GOLD_HIGHLIGHT = ACCENT_SOFT
GOLD_GLOW = CELL_SELECTED
BRONZE = TEXT_INITIAL
INK_BLACK = TEXT_DARK
STONE_GRAY = GRID_LINE

# Standard colors
COLOR_WHITE = (255, 255, 255)
COLOR_BLACK = (0, 0, 0)
COLOR_GRAY_LIGHT = (200, 200, 200)
COLOR_GRAY_DARK = (100, 100, 100)
COLOR_BLUE = (0, 120, 215)
COLOR_RED = (220, 53, 69)
COLOR_GREEN = (40, 167, 69)
COLOR_YELLOW = (255, 193, 7)

# Grid styling
GRID_LINE_WIDTH = 2
SUBGRID_LINE_WIDTH = 5

# Font settings - larger for accessibility
FONT_SIZE_CELL = 56           # Larger for easier reading
FONT_SIZE_BUTTON = 28         # Clear but not overwhelming
FONT_SIZE_RULES = 22          # Readable rules text

# Game states
STATE_MENU = "menu"
STATE_PLAYING = "playing"
STATE_PAUSED = "paused"
STATE_RULES = "rules"

# Frame rate
FPS = 60
