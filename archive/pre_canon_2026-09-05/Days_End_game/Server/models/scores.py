"""
server/models/scores.py
Score models for Days End: trust, activity, contribution.
Used for NPC interactions, alliance access, and freeloader tagging.
"""

from dataclasses import dataclass
from typing import Optional

# Constants (tunable)
TRUST_GAIN_ASSIST_NPC = 10.0  # +10 per NPC assist mission
TRUST_LOSS_SWINDLE_NPC = -15.0  # -15 per swindle/kill
TRUST_THRESHOLD_SHADY = 0.0  # <0 for shady NPCs
TRUST_THRESHOLD_GOOD = 50.0  # >50 for good NPCs

ACTIVITY_LOGIN_MULTIPLIER = 1.5  # Multiplier for consecutive logins (stacks up to 5 days)
ACTIVITY_MISSION_GAIN = 20.0  # +20 per mission completed
ACTIVITY_RESOURCE_GAIN = 0.01  # +0.01 per resource unit acquired
ACTIVITY_COMM_GAIN = 5.0  # +5 per communication (chat/message)
ACTIVITY_DAILY_RETIREMENT = -10.0  # -10 points daily
ACTIVITY_INACTIVITY_MULTIPLIER = -1.2  # Negative multiplier per inactive day (stacks)

CONTRIB_MISSION_GAIN = 30.0  # +30 per alliance mission
CONTRIB_DONATION_GAIN = 0.05  # +0.05 per material unit donated
CONTRIB_NPC_ALLOC_GAIN = 50.0  # +50 per NPC allocated to alliance research
CONTRIB_DAILY_RETIREMENT = -15.0  # -15 points daily

FREEDRIVER_THRESHOLD = 50.0  # Combined activity + contrib <50 = freeloader tag

@dataclass
class Scores:
    trust: float = 0.0
    activity: float = 0.0
    contribution: float = 0.0  # Alliance-specific
    consecutive_logins: int = 0
    consecutive_inactive_days: int = 0
    is_freeloader: bool = False

    def update_freeloader_status(self):
        """Check if freeloader tag applies."""
        combined = self.activity + self.contribution
        self.is_freeloader = combined < FREEDRIVER_THRESHOLD