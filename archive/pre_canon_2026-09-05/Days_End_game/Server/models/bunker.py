"""
server/models/bunker.py
Bunker data model for Days End
"""

from dataclasses import dataclass, field
from typing import Dict

@dataclass
class Bunker:
    player_count: int = 1
    npcs: int = 0
    total_occupants: int = 1  # Updated in __post_init__
    water_l: float = 50.0
    calories: float = 25000.0
    wood_kg: float = 60.0
    health_score: float = 100.0
    infection_days_left: float = 0.0
    water_quality: float = 1.0  # 0.0–1.0 (cleanliness)
    days_below_wipe: float = 0.0
    mission_assignments: Dict[str, int] = field(default_factory=dict)

    def __post_init__(self):
        self.total_occupants = self.player_count + self.npcs