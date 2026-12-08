"""
server/logic/scores.py
Updated logic for scores: persistence on death, instant freeloader denial, NPC thresholds.
"""

from typing import Dict
from server.models.scores import (
    Scores,
    TRUST_GAIN_ASSIST_NPC,
    TRUST_LOSS_SWINDLE_NPC,
    TRUST_THRESHOLD_SHADY,
    TRUST_THRESHOLD_GOOD,
    ACTIVITY_LOGIN_MULTIPLIER,
    ACTIVITY_MISSION_GAIN,
    ACTIVITY_RESOURCE_GAIN,
    ACTIVITY_COMM_GAIN,
    ACTIVITY_DAILY_RETIREMENT,
    ACTIVITY_INACTIVITY_MULTIPLIER,
    CONTRIB_MISSION_GAIN,
    CONTRIB_DONATION_GAIN,
    CONTRIB_NPC_ALLOC_GAIN,
    CONTRIB_DAILY_RETIREMENT,
    FREEDRIVER_THRESHOLD,
)

def update_trust_score(scores: Scores, action: str):
    """Update trust (persistent across deaths)."""
    if action == "assist":
        scores.trust += TRUST_GAIN_ASSIST_NPC
    elif action == "swindle" or action == "kill":
        scores.trust += TRUST_LOSS_SWINDLE_NPC
    scores.trust = max(-100.0, min(100.0, scores.trust))

def update_activity_score(scores: Scores, logged_in: bool = True, missions_completed: int = 0, resources_acquired: int = 0, communications: int = 0):
    """Update activity (persistent, with diminishment)."""
    if logged_in:
        scores.consecutive_logins = min(5, scores.consecutive_logins + 1)
        scores.activity += scores.consecutive_logins * ACTIVITY_LOGIN_MULTIPLIER
        scores.consecutive_inactive_days = 0
    else:
        scores.consecutive_inactive_days += 1
        scores.consecutive_logins = 0
        scores.activity *= (1 + (ACTIVITY_INACTIVITY_MULTIPLIER * scores.consecutive_inactive_days))

    scores.activity += missions_completed * ACTIVITY_MISSION_GAIN
    scores.activity += resources_acquired * ACTIVITY_RESOURCE_GAIN
    scores.activity += communications * ACTIVITY_COMM_GAIN
    scores.activity = max(0, scores.activity)

def update_contribution_score(scores: Scores, alliance_missions: int = 0, donations: int = 0, npcs_allocated: int = 0):
    """Update contribution (persistent, alliance-specific)."""
    scores.contribution += alliance_missions * CONTRIB_MISSION_GAIN
    scores.contribution += donations * CONTRIB_DONATION_GAIN
    scores.contribution += npcs_allocated * CONTRIB_NPC_ALLOC_GAIN
    scores.contribution = max(0, scores.contribution)

def update_scores_daily(scores: Scores):
    """Daily diminishment and freeloader check (instant denial if tagged)."""
    scores.activity += ACTIVITY_DAILY_RETIREMENT
    scores.contribution += CONTRIB_DAILY_RETIREMENT
    scores.activity = max(0, scores.activity)
    scores.contribution = max(0, scores.contribution)
    scores.update_freeloader_status()
    if scores.is_freeloader:
        # Instant denial: Logic to revoke access (e.g., flag in alliance)
        print("Freeloader tagged - instant privilege denial.")

def npc_score_requirements(scores: Scores) -> Dict[str, bool]:
    """NPC availability based on trust/activity."""
    return {
        "shady": scores.trust < TRUST_THRESHOLD_SHADY,
        "good": scores.trust > TRUST_THRESHOLD_GOOD,
        "available": scores.activity > 30  # Example threshold; if low, NPC unavailable
    }

# Quick Test
if __name__ == "__main__":
    scores = Scores()
    update_trust_score(scores, "swindle")
    print(scores)
    update_scores_daily(scores)
    print(scores)
