import pygame
import sys
import os
from utils.constants import *
from game_logic.game_state import GameState
from game_logic.sudoku_generator import SudokuGenerator
from ui.grid_renderer import GridRenderer
from ui.button import Button
from ui.rules_panel import RulesPanel
from ui.menu_panel import MenuPanel
from game_logic.validator import Validator
from ui.text_display import TextDisplay


class SudokuGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Aenigma Numerorum Caesaris")
        self.clock = pygame.time.Clock()

        # Text/Fonts first (needs display) - larger for accessibility
        self.text_display = TextDisplay(
            self.screen,
            base_font_name=None,
            cell_font_size=FONT_SIZE_CELL,  # Use constant for larger, accessible size
            ui_font_size=FONT_SIZE_BUTTON,
            title_font_size=52,  # Clear but not overwhelming
        )

        # Renderer that uses text_display
        self.grid_renderer = GridRenderer(self.screen, self.text_display)
        self.rules_panel = RulesPanel(self.screen)
        self.menu_panel = MenuPanel(self.screen, self.text_display)
        self.game_state = GameState()

        # Assets (safe: returns None if missing; banner handles None)
        self.laurel_left  = self.load_image("assets/laurel_left.png",  (96, 96))
        self.laurel_right = self.load_image("assets/laurel_right.png", (96, 96))
        self.pillar_left  = self.load_image("assets/pillar_left.png",  (120, 420))
        self.pillar_right = self.load_image("assets/pillar_right.png", (120, 420))

        # Start with menu state
        self.game_state.state = STATE_MENU
        
        # State/UI
        self.menu_buttons = {}
        self.game_buttons = {}
        self.init_menu_buttons()
        # Force initial full grid render
        self.first_frame = True

    @staticmethod
    def load_image(path, scale_to=None):
        try:
            img = pygame.image.load(path).convert_alpha()
            if scale_to:
                img = pygame.transform.smoothscale(img, scale_to)
            return img
        except Exception:
            return None

    def new_game(self):
        puzzle, solution = SudokuGenerator.create_puzzle('medium')
        self.game_state.board = puzzle
        self.game_state.solution = solution
        self.game_state.initial_board = [row[:] for row in puzzle]
        self.game_state.mistakes = 0
        self.game_state.hints_used = 0
        self.game_state.selected_cell = None
        # Ensure first frame draws everything
        self.grid_renderer.mark_all_dirty()
        self.first_frame = True
        # Ensure game buttons are initialized
        if not self.game_buttons:
            self.init_game_buttons()

    def init_menu_buttons(self):
        """Initialize menu screen buttons."""
        center_x = WINDOW_WIDTH // 2
        button_width = 200
        button_height = 60
        button_spacing = 80
        start_y = 280
        
        buttons = []
        # Resume button (only if save exists)
        if os.path.exists("save_game.json"):
            buttons.append(('resume', "Resume Game"))
        buttons.extend([
            ('new', "New Game"),
            ('save', "Save Game"),
            ('quit', "Quit")
        ])
        
        self.menu_buttons = {}
        for i, (key, text) in enumerate(buttons):
            y = start_y + i * button_spacing
            self.menu_buttons[key] = Button(
                center_x - button_width // 2,
                y,
                button_width,
                button_height,
                text
            )

    def init_game_buttons(self):
        """Initialize in-game buttons."""
        # Buttons positioned below the grid (accounting for grid offset and pillars)
        button_y = self.grid_renderer.grid_offset_y + GRID_SIZE + 20
        button_width = 120
        button_height = 50
        button_start_x = self.grid_renderer.grid_offset_x
        self.game_buttons = {
            'pause':   Button(button_start_x, button_y, button_width, button_height, "Pause"),
            'menu':    Button(button_start_x + 140, button_y, button_width, button_height, "Menu"),
            'shuffle': Button(button_start_x + 280, button_y, button_width, button_height, "Shuffle"),
            'hint':    Button(button_start_x + 420, button_y, button_width, button_height, "Hint"),
            'rules':   Button(button_start_x + 560, button_y, button_width, button_height, "Rules"),
        }

    def run(self):
        running = True
        while running:
            # Process all events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    continue

                # Route events to appropriate handler based on state
                if self.game_state.state == STATE_MENU:
                    self.handle_menu_events(event)
                elif self.game_state.state == STATE_PLAYING:
                    self.handle_playing_events(event)
                elif self.game_state.state == STATE_PAUSED:
                    self.handle_paused_events(event)
                elif self.game_state.state == STATE_RULES:
                    self.handle_rules_events(event)

            # Always render, regardless of events
            self.render()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()

    def handle_menu_events(self, event):
        """Handle menu screen interactions."""
        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = pygame.mouse.get_pos()
            
            # Debug: print click position
            # print(f"Menu click at ({x}, {y})")
            
            if 'resume' in self.menu_buttons and self.menu_buttons['resume'].is_clicked(x, y):
                if self.game_state.load_state():
                    self.game_state.state = STATE_PLAYING
                    self.init_game_buttons()
                    self.grid_renderer.mark_all_dirty()
                    self.first_frame = True
                else:
                    # If load fails, start new game
                    self.new_game()
                    self.game_state.state = STATE_PLAYING
                    self.init_game_buttons()
                    self.grid_renderer.mark_all_dirty()
                    self.first_frame = True
                    
            elif self.menu_buttons['new'].is_clicked(x, y):
                self.new_game()
                self.game_state.state = STATE_PLAYING
                self.init_game_buttons()
                # Ensure grid is marked for full redraw
                self.grid_renderer.mark_all_dirty()
                self.first_frame = True
                
            elif self.menu_buttons['save'].is_clicked(x, y):
                if self.game_state.state == STATE_PLAYING or os.path.exists("save_game.json"):
                    self.game_state.save_state()
                    # Show save confirmation (could be enhanced with visual feedback)
                    print("Game saved!")
                    
            elif self.menu_buttons['quit'].is_clicked(x, y):
                pygame.event.post(pygame.event.Event(pygame.QUIT))

    def handle_playing_events(self, event):
        # Ensure game buttons are initialized
        if not self.game_buttons:
            self.init_game_buttons()
        
        # Handle mouse clicks
        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = pygame.mouse.get_pos()
            
            # Debug: print click position
            # print(f"Game click at ({x}, {y}), state={self.game_state.state}")
            
            # Check button clicks first
            button_clicked = False
            if 'pause' in self.game_buttons and self.game_buttons['pause'].is_clicked(x, y):
                self.game_state.pause_game()
                self.game_state.save_state()
                button_clicked = True
            elif 'menu' in self.game_buttons and self.game_buttons['menu'].is_clicked(x, y):
                self.game_state.save_state()
                self.game_state.state = STATE_MENU
                self.menu_panel.has_save = os.path.exists("save_game.json")
                self.init_menu_buttons()
                button_clicked = True
            elif 'shuffle' in self.game_buttons and self.game_buttons['shuffle'].is_clicked(x, y):
                self.new_game()
                button_clicked = True
            elif 'hint' in self.game_buttons and self.game_buttons['hint'].is_clicked(x, y):
                self.provide_hint()
                button_clicked = True
            elif 'rules' in self.game_buttons and self.game_buttons['rules'].is_clicked(x, y):
                self.game_state.state = STATE_RULES
                button_clicked = True

            # Check if click is within grid bounds (accounting for offsets)
            if not button_clicked:
                grid_y_start = self.grid_renderer.grid_offset_y
                grid_y_end = grid_y_start + GRID_SIZE
                grid_x_start = self.grid_renderer.grid_offset_x
                grid_x_end = grid_x_start + GRID_SIZE
                if (grid_y_start <= y < grid_y_end and 
                    grid_x_start <= x < grid_x_end):
                    row = (y - grid_y_start) // CELL_SIZE
                    col = (x - grid_x_start) // CELL_SIZE
                    # Allow selection of any cell (for visual feedback)
                    # But only allow editing of editable cells
                    prev = self.game_state.selected_cell
                    # Select any cell for visual feedback
                    if 0 <= row < 9 and 0 <= col < 9:
                        self.game_state.selected_cell = (row, col)
                        if prev:
                            self.grid_renderer.mark_dirty(prev[0], prev[1])
                        self.grid_renderer.mark_dirty(row, col)

        elif event.type == pygame.KEYDOWN:
            # Handle keyboard input
            if self.game_state.selected_cell:
                self.handle_numeral_input(event)

    def handle_numeral_input(self, event):
        row, col = self.game_state.selected_cell
        
        # Only allow input if cell is editable
        if not self.game_state.is_cell_editable(row, col):
            return
            
        numeral_map = {
            pygame.K_1: 1, pygame.K_2: 2, pygame.K_3: 3,
            pygame.K_4: 4, pygame.K_5: 5, pygame.K_6: 6,
            pygame.K_7: 7, pygame.K_8: 8, pygame.K_9: 9,
            pygame.K_BACKSPACE: 0, pygame.K_DELETE: 0
        }

        if event.key in numeral_map:
            value = numeral_map[event.key]
            if value == 0:
                # Clear cell
                self.game_state.board[row][col] = 0
                self.grid_renderer.mark_dirty(row, col)
                return

            # Validate and set value
            is_valid, error_msg = Validator.validate_board(
                self.game_state.board, row, col, value
            )
            if is_valid:
                self.game_state.board[row][col] = value
                self.grid_renderer.mark_dirty(row, col)
                # Check if correct (but don't prevent wrong answers for learning)
                if value != self.game_state.solution[row][col]:
                    self.game_state.mistakes += 1
                    self.show_error_feedback(row, col)
            else:
                # Invalid move - provide feedback
                print(f"Validation Error: {error_msg}")
                # Could add visual feedback here

    def provide_hint(self):
        if not self.game_state.selected_cell:
            return
        row, col = self.game_state.selected_cell
        if self.game_state.is_cell_editable(row, col):
            self.game_state.board[row][col] = self.game_state.solution[row][col]
            self.game_state.hints_used += 1
            self.grid_renderer.mark_dirty(row, col)

    def handle_paused_events(self, event):
        # Ensure game buttons are initialized
        if not self.game_buttons:
            self.init_game_buttons()
            
        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = pygame.mouse.get_pos()
            if 'pause' in self.game_buttons and self.game_buttons['pause'].is_clicked(x, y):
                self.game_state.resume_game()
            elif 'menu' in self.game_buttons and self.game_buttons['menu'].is_clicked(x, y):
                self.game_state.save_state()
                self.game_state.state = STATE_MENU
                self.menu_panel.has_save = os.path.exists("save_game.json")
                self.init_menu_buttons()

    def handle_rules_events(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.game_state.state = STATE_PLAYING

    def render(self):
        # Beautiful, elegant background
        self.screen.fill(BG_COLOR)

        if self.game_state.state == STATE_MENU:
            # Draw menu screen
            self.menu_panel.draw(self.laurel_left, self.laurel_right)
            self.draw_menu_buttons()
        elif self.game_state.state == STATE_RULES:
            self.rules_panel.draw()
        else:
            # Draw game screen with pillars
            self.draw_game_screen()

        pygame.display.flip()

    def draw_game_screen(self):
        """Draw the game screen with decorative pillars."""
        try:
            # Draw side pillars
            self.draw_side_pillars()
            
            # Title banner - elegant and beautiful
            self.text_display.draw_banner(
                text="AENIGMA NUMERORUM CAESARIS",
                center_x=self.screen.get_width() // 2,
                y=16,
                laurel_left=self.laurel_left,
                laurel_right=self.laurel_right,
                color=ACCENT_GOLD,
                outline_px=3,
                outline_color=ACCENT_DARK,
                gold_gradient=True
            )

            # Draw grid - force full render on first frame, then optimized
            if self.first_frame:
                self.grid_renderer.draw_grid_optimized(self.game_state, force_full=True)
                self.first_frame = False
            else:
                self.grid_renderer.draw_grid_optimized(self.game_state)
            self.grid_renderer.draw_lines()
            self.draw_game_buttons()
            if self.game_state.state == STATE_PAUSED:
                self.draw_pause_overlay()
        except Exception as e:
            # Debug rendering errors
            print(f"Game screen rendering error: {e}")
            import traceback
            traceback.print_exc()

    def draw_side_pillars(self):
        """Draw decorative Roman pillars on the sides of the game window."""
        pillar_width = 60
        pillar_height = WINDOW_HEIGHT - 40
        pillar_x_left = 10
        pillar_x_right = WINDOW_WIDTH - pillar_width - 10
        pillar_y = 20
        
        # Left pillar
        pillar_rect_left = pygame.Rect(pillar_x_left, pillar_y, pillar_width, pillar_height)
        self.draw_pillar(pillar_rect_left)
        
        # Right pillar
        pillar_rect_right = pygame.Rect(pillar_x_right, pillar_y, pillar_width, pillar_height)
        self.draw_pillar(pillar_rect_right)

    def draw_pillar(self, rect):
        """Draw elegant decorative pillar - beautiful and non-distracting."""
        # Elegant pillar with subtle gradient effect
        for y in range(rect.top, rect.bottom):
            ratio = (y - rect.top) / max(rect.height, 1)
            r = int(BG_DARK[0] * (1 - ratio * 0.1))
            g = int(BG_DARK[1] * (1 - ratio * 0.1))
            b = int(BG_DARK[2] * (1 - ratio * 0.1))
            pygame.draw.line(self.screen, (r, g, b), (rect.left, y), (rect.right, y))
        
        # Elegant vertical fluting
        num_lines = 6
        line_spacing = rect.width // (num_lines + 1)
        for i in range(1, num_lines + 1):
            x = rect.left + i * line_spacing
            pygame.draw.line(
                self.screen, GRID_LINE,
                (x, rect.top + 30), (x, rect.bottom - 30), 1
            )
        
        # Beautiful top and bottom capitals
        top_rect = pygame.Rect(rect.left - 3, rect.top, rect.width + 6, 28)
        for y in range(top_rect.top, top_rect.bottom):
            ratio = (y - top_rect.top) / max(top_rect.height, 1)
            r = int(ACCENT_GOLD[0] * (1 - ratio * 0.3) + ACCENT_BRONZE[0] * (ratio * 0.3))
            g = int(ACCENT_GOLD[1] * (1 - ratio * 0.3) + ACCENT_BRONZE[1] * (ratio * 0.3))
            b = int(ACCENT_GOLD[2] * (1 - ratio * 0.3) + ACCENT_BRONZE[2] * (ratio * 0.3))
            pygame.draw.line(self.screen, (r, g, b), (top_rect.left, y), (top_rect.right, y))
        pygame.draw.rect(self.screen, ACCENT_DARK, top_rect, 2)
        
        bottom_rect = pygame.Rect(rect.left - 3, rect.bottom - 24, rect.width + 6, 24)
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
        highlight = pygame.Rect(rect.left, rect.top + 30, 2, rect.height - 60)
        pygame.draw.rect(self.screen, ACCENT_SOFT, highlight)

    def draw_menu_buttons(self):
        """Draw menu screen buttons."""
        for button in self.menu_buttons.values():
            button.draw(self.screen)

    def draw_game_buttons(self):
        """Draw in-game buttons."""
        # Ensure buttons are initialized before drawing
        if not self.game_buttons:
            self.init_game_buttons()
        for button in self.game_buttons.values():
            button.draw(self.screen)

    def draw_pause_overlay(self):
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(COLOR_BLACK)
        self.screen.blit(overlay, (0, 0))
        font = pygame.font.SysFont(None, 72)
        text = font.render("PAUSED", True, COLOR_WHITE)
        text_rect = text.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2))
        self.screen.blit(text, text_rect)

    def show_error_feedback(self, row, col):
        # TODO: e.g., briefly highlight the cell or play a sound
        pass


if __name__ == "__main__":
    game = SudokuGame()
    game.run()
