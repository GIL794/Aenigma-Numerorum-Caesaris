"""
Manages game state persistence and transitions.
Handles pause/resume functionality with state preservation.
"""

import json
from typing import List, Optional
from datetime import datetime
from utils.constants import STATE_MENU, STATE_PLAYING, STATE_PAUSED

class GameState:
    def __init__(self):
        self.board: List[List[int]] = [[0]*9 for _ in range(9)]
        self.solution: List[List[int]] = [[0]*9 for _ in range(9)]
        self.initial_board: List[List[int]] = [[0]*9 for _ in range(9)]
        self.selected_cell: Optional[tuple] = None
        self.state: str = STATE_PLAYING
        self.mistakes: int = 0
        self.hints_used: int = 0
        self.start_time: float = 0
        self.elapsed_time: float = 0
        
    def save_state(self, filepath: str = "save_game.json"):
        """Persist current game state to JSON file."""
        state_data = {
            'board': self.board,
            'solution': self.solution,
            'initial_board': self.initial_board,
            'selected_cell': self.selected_cell,
            'mistakes': self.mistakes,
            'hints_used': self.hints_used,
            'elapsed_time': self.elapsed_time,
            'timestamp': datetime.now().isoformat()
        }
        with open(filepath, 'w') as f:
            json.dump(state_data, f, indent=2)
    
    def load_state(self, filepath: str = "save_game.json") -> bool:
        """Restore game state from saved file."""
        try:
            with open(filepath, 'r') as f:
                state_data = json.load(f)
            self.board = state_data.get('board', [[0]*9 for _ in range(9)])
            self.solution = state_data.get('solution', [[0]*9 for _ in range(9)])
            self.initial_board = state_data.get('initial_board', [[0]*9 for _ in range(9)])
            selected_cell_data = state_data.get('selected_cell')
            self.selected_cell = tuple(selected_cell_data) if selected_cell_data else None
            self.mistakes = state_data.get('mistakes', 0)
            self.hints_used = state_data.get('hints_used', 0)
            self.elapsed_time = state_data.get('elapsed_time', 0)
            return True
        except (FileNotFoundError, json.JSONDecodeError, KeyError, ValueError) as e:
            # Handle various error cases: missing file, invalid JSON, missing keys, invalid data
            print(f"Error loading game state: {e}")
            return False
    
    def pause_game(self):
        """Transition to paused state."""
        self.state = STATE_PAUSED
    
    def resume_game(self):
        """Return to playing state."""
        self.state = STATE_PLAYING
    
    def is_cell_editable(self, row: int, col: int) -> bool:
        """Check if cell was part of initial puzzle."""
        return self.initial_board[row][col] == 0
