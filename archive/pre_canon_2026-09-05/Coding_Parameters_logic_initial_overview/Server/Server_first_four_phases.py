"""
Phase Progression Script for Days End
This script defines the first four phases of the game server progression.
It includes:
- Phase definitions (timeframes, triggers, key events, activities, unlocks)
- Scaling based on active players (P)
- Creep-based progression
- Low-P flush mechanics
- Basic simulation of phase transitions

Designed as a reference for game engine/server logic.
"""

import math
from dataclasses import dataclass
from typing import List, Dict, Optional

# =============================================================================
# Global Constants
# =============================================================================

# Time acceleration
REAL_TO_INGAME_DAY_RATIO = 25

# Player scaling targets
TARGET_P = 10000                  # Base player count for minimum phase duration
PHASE_MAX_MONTHS = 6.0            # Maximum duration for any single phase
BASE_PHASE_MONTHS = 2.75          # Duration at TARGET_P
LOW_P_THRESHOLD = 5000
LOW_P_FLUSH_MULTIPLIER = 1.8      # Creep acceleration when P < 5000

# Creep thresholds for phase transitions (cumulative)
PHASE_CREEP_THRESHOLDS = [0.0, 1.0, 2.0, 3.0, 4.0]  # Phase 1 to 5 start points

# =============================================================================
# Phase Definition
# =============================================================================

@dataclass
class Phase:
    number: int
    name: str
    creep_start: float
    creep_end: float
    description: str
    start_trigger: str
    key_events: List[str]
    core_activities: List[str]
    major_unlocks: List[str]
    narrative_tone: str
    duration_formula: str = "min(6.0, 2.75 * (10000 / P))"  # Default inverse scale

    def get_duration(self, active_players: float) -> float:
        """Calculate real-server months for this phase based on current P."""
        if active_players <= 0:
            return PHASE_MAX_MONTHS
        
        # Inverse scaling to active players
        scale_factor = TARGET_P / max(active_players, 1)
        duration = BASE_PHASE_MONTHS * scale_factor
        
        # Apply max rollout cap
        duration = min(PHASE_MAX_MONTHS, duration)
        
        return round(duration, 1)


# =============================================================================
# First Four Phases
# =============================================================================

PHASES: List[Phase] = [
    Phase(
        number=1,
        name="Phase 1: Nematode Hosts - Initial Takeover",
        creep_start=0.0,
        creep_end=1.0,
        description=(
            "Solo survival and early base-building after the comet event. "
            "Players establish hideouts, recruit NPCs, and explore cautiously."
        ),
        start_trigger="Server launch / character creation",
        key_events=[
            "Comet aftermath: 99% of humanity infected",
            "Pirate signal VR zone teased (headsets rare finds)",
            "Protagonist YouTube videos begin"
        ],
        core_activities=[
            "Hideout setup and basic crafting",
            "NPC recruitment via favors or barter",
            "Exploration of starting city zones",
            "First encounters with translucent hosts",
            "Resource gathering in community centers",
            "Early player interactions (co-op or PvP)"
        ],
        major_unlocks=[
            "Starting kit (basic tools, clothing, consumables)",
            "Initial class selection (Survivalist, Mechanic, Tinkerer)",
            "VR headset tease only — not a Phase 1 surface (see canon_city_map.txt)",
            "In-ledger materials barter if any; no VR market UI in Phase 1",
            "Informal tech sharing (books/notes)"
        ],
        narrative_tone="Isolation, shock, raw survival, cautious reconnection"
    ),
    
    Phase(
        number=2,
        name="Phase 2: Rebirth - Emergence of Organized Resistance",
        creep_start=1.0,
        creep_end=2.0,
        description=(
            "Alliances form, research database opens, and survivors begin "
            "capturing aliens to understand the enemy. Militant resistance begins."
        ),
        start_trigger="Cumulative creep reaches ~1.0 + research database established",
        key_events=[
            "Research database activated (server-wide milestone)",
            "Real-world companion website/forum launches",
            "Alien capturing becomes possible",
            "Alliances can now be created (2-3 founders)",
            "Protagonist broadcasts call to resistance"
        ],
        core_activities=[
            "Alliance formation and management",
            "Capturing and studying live alien hosts",
            "Missions to retake local areas",
            "Early area control attempts",
            "Research sharing/selling via database",
            "VR zone networking and marketplace growth"
        ],
        major_unlocks=[
            "Alliance system (social score, value score, freeloader mechanics)",
            "Research database (centralized tech/research hub)",
            "Second marketplace (technology & research)",
            "Basic area control mechanics",
            "Early resistance broadcasts and missions"
        ],
        narrative_tone="From floundering to fragile organization; dread turns to defiance"
    ),
    
    Phase(
        number=3,
        name="Phase 3: Gen 3 Chameleon Climbers - Guerrilla Warfare",
        creep_start=2.0,
        creep_end=3.0,
        description=(
            "Aliens become super aggressive with chameleon and climbing abilities. "
            "Coalitions form to conduct hive raids and hold territory. "
            "Collaboration becomes mandatory for survival."
        ),
        start_trigger="Cumulative creep reaches ~2.0 + guerrilla resistance broadcast",
        key_events=[
            "Chameleon climbers and fungi hybrids emerge",
            "Guerrilla warfare officially organized",
            "Alliance coalitions unlocked",
            "Hive raids become primary activity",
            "Protagonist coordinates united resistance efforts"
        ],
        core_activities=[
            "Forming coalitions (2-4 alliances)",
            "Large-scale hive raids (minimum two alliances)",
            "Defending and expanding safe zones",
            "Strategic area control and patrols",
            "Joint research and resource sharing in coalitions"
        ],
        major_unlocks=[
            "Coalition system (shared pools, faster sync)",
            "Hive raid instances (multi-alliance)",
            "Advanced area control mechanics",
            "Increased difficulty for zone overtakes",
            "Server-wide collaboration ultimatum"
        ],
        narrative_tone="Precarious tipping point; collaborate or face extinction"
    ),
    
    Phase(
        number=4,
        name="Phase 4: Gen 4 Sonar Networks - Open Warfare & Buffer Zones",
        creep_start=3.0,
        creep_end=4.0,
        description=(
            "Open resistance bases are established in buffer zones. "
            "Global networks form, manufacturing chains and trade routes become vital. "
            "The conflict escalates into full war with visible fronts."
        ),
        start_trigger="Cumulative creep reaches ~3.0 + buffer zones established",
        key_events=[
            "Buffer zones and open bases established",
            "Global alliance networks form",
            "Sonar jamming and networked hives emerge",
            "Protagonist declares open resistance",
            "Manufacturing and logistics become critical"
        ],
        core_activities=[
            "Upgrading bunkers to open resistance bases",
            "Establishing and securing trade routes",
            "Building manufacturing chains across networks",
            "Defending buffer zones from large-scale attacks",
            "Specialized alliance cooperation worldwide"
        ],
        major_unlocks=[
            "Open resistance bases (advanced research/tech)",
            "Global network system (specialization sharing)",
            "Manufacturing chain mechanics",
            "Trade route protection missions",
            "Advanced tech production and defense systems"
        ],
        narrative_tone="From hiding to open defiance; reestablishing civilization amid war"
    )
]

# =============================================================================
# Helper Functions
# =============================================================================

def get_phase_by_creep(cumulative_creep: float) -> Phase:
    """Return the current phase based on cumulative creep."""
    for phase in PHASES:
        if phase.creep_start <= cumulative_creep < phase.creep_end:
            return phase
    # Return last phase if creep exceeds all thresholds
    return PHASES[-1]


def estimate_phase_start_month(cumulative_creep_target: float, avg_p: float = TARGET_P) -> float:
    """Estimate real-server months to reach the start of a phase (approximate)."""
    total_months = 0.0
    current_creep = 0.0
    
    for phase in PHASES:
        if current_creep >= cumulative_creep_target:
            break
        creep_delta = phase.creep_end - phase.creep_start
        months_for_phase = phase.get_duration(avg_p)
        creep_per_month = creep_delta / months_for_phase if months_for_phase > 0 else 0
        months_needed = (cumulative_creep_target - current_creep) / creep_per_month
        total_months += min(months_for_phase, months_needed)
        current_creep += creep_delta
    
    return round(total_months, 1)


def print_phase_summary():
    """Print a formatted summary of the first four phases."""
    print("=== Days End - First Four Phases Overview ===\n")
    for phase in PHASES:
        print(f"Phase {phase.number}: {phase.name}")
        print(f"  Creep Range: {phase.creep_start} – {phase.creep_end}")
        print(f"  Typical Duration (at {TARGET_P} P): {phase.get_duration(TARGET_P)} months")
        print(f"  Duration at 5k P: {phase.get_duration(5000)} months")
        print(f"  Duration at 2k P: {phase.get_duration(2000)} months (capped)")
        print(f"  Description: {phase.description}")
        print("  Key Events:")
        for event in phase.key_events:
            print(f"    - {event}")
        print("  Core Activities:")
        for activity in phase.core_activities:
            print(f"    - {activity}")
        print("  Major Unlocks:")
        for unlock in phase.major_unlocks:
            print(f"    - {unlock}")
        print(f"  Narrative Tone: {phase.narrative_tone}\n")


# =============================================================================
# Example Usage / Testing
# =============================================================================

if __name__ == "__main__":
    print_phase_summary()
    
    # Example: Estimate time to reach Phase 4 at different player counts
    print("\nEstimated real months to reach Phase 4 start (creep 3.0):")
    for p in [10000, 5000, 3000, 1000]:
        months = estimate_phase_start_month(3.0, p)
        print(f"  At {p} active players: ~{months} months")