    
    """
server/models/player.py
Player data model with persistent scores.
Scores (trust/activity/contribution) survive death to prevent exploits.
"""

from dataclasses import dataclass
from typing import List
from server.models.scores import Scores  # Import Scores class

@dataclass
class Player:
    id: str
    expertise: float = 0.0
    phase: int = 1
    inventory: List[Dict] = None
    scores: Scores = Scores()  # Persistent scores (trust/activity/contribution)

    def __post_init__(self):
        if self.inventory is None:
            self.inventory = []

    def reset_on_death(self, carryover_expertise: float = 0.0):
        """Reset on permadeath, but scores persist to prevent exploits."""
        self.expertise = carryover_expertise
        self.inventory = []  # Lose items
        # Scores remain (trust/activity/contribution) - no reset
        print("Player died - scores persist for anti-exploit.")

# Gap: Add DB save/load for persistence (e.g., SQLAlchemy).
