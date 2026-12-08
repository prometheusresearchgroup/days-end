"""
server/logic/npcs.py
Core NPC logic and simulation functions for Days End
Handles discovery, progression, missions, and set bonus stacking.
Depends on server/models/npc.py
"""

import random
from typing import Dict, List, Optional, Tuple

from server.models.npc import (
    NPC,
    NPCRarity,
    NPC_RARITIES,
    NPCSpecialization,
    NPC_SPECIALIZATIONS,
    get_set_bonus,
    simulate_discovery as model_discovery
)

# =============================================================================
# Discovery & Recruitment
# =============================================================================

def discover_npc(zone_risk: str = "low") -> Optional[NPC]:
    """
    Attempt to discover an NPC based on zone risk.
    Returns NPC instance or None if discovery fails (very low chance).
    """
    rarity_name = model_discovery(zone_risk)
    if random.random() < 0.05:  # ~5% base chance of actually finding someone
        return None

    # Choose random specialization (can be filtered later by story/phase)
    spec = random.choice(NPC_SPECIALIZATIONS)
    
    npc = NPC(
        rarity_name=rarity_name,
        specialization_name=spec.name
    )
    return npc


def recruit_npc(npc: NPC, player_alliance=None) -> Dict:
    """
    Recruit an NPC into the player's bunker/alliance.
    Returns status message (can add alliance checks later).
    """
    # Future: check alliance slots, contribution requirements, etc.
    return {
        "success": True,
        "message": f"Recruited {npc.rarity_name} {npc.specialization_name} (Expertise: {npc.global_expertise:.1f}%)",
        "npc": npc
    }


# =============================================================================
# Progression & Missions
# =============================================================================

def advance_npc_time(npc: NPC, hours: int = 1):
    """Advance time for a single NPC (expertise gain)."""
    for _ in range(hours):
        npc.advance_hour()


def run_npc_mission(npc: NPC, difficulty: int = 3, mission_type: str = "forage") -> Dict:
    """
    Execute a mission for one NPC.
    Returns outcome dict with success/failure info.
    """
    result = npc.run_mission(difficulty)
    
    outcome = {
        "npc_name": f"{npc.rarity_name} {npc.specialization_name}",
        "mission_type": mission_type,
        "difficulty": difficulty,
        "outcome": result["outcome"],
        "expertise_after": round(npc.global_expertise, 2),
        "effectiveness": round(npc.total_effectiveness(), 2)
    }
    
    if result["outcome"] == "success":
        outcome["reward_note"] = f"Success! +{0.5 * difficulty:.1f}% expertise gain"
    elif result["outcome"] == "death":
        outcome["reward_note"] = "NPC lost - permanent death"
    elif result["outcome"] == "equipment_loss":
        outcome["reward_note"] = "Equipment damaged/lost - mission failed"
    
    return outcome


def reset_npc_daily(npc: NPC):
    """Reset daily mission multiplier (called at end of real day)."""
    npc.reset_daily_multiplier()


# =============================================================================
# Team / Stacking Logic
# =============================================================================

def calculate_npc_team_effectiveness(npcs: List[NPC]) -> float:
    """
    Sum individual effectiveness for a team of NPCs.
    (Can be extended with synergy bonuses later.)
    """
    return sum(npc.total_effectiveness() for npc in npcs)


def get_bunker_set_bonus(
    specialization_name: str,
    npc_count: int,
    player_has_spec: bool = True
) -> Dict[str, str]:
    """
    Calculate set bonus for a specialization when multiple NPCs + player share it.
    player_has_spec: whether the player also has this specialization (counts as +1)
    """
    effective_count = npc_count + (1 if player_has_spec else 0)
    if effective_count < 2:
        return {}
    return get_set_bonus(specialization_name, effective_count)


def simulate_specialized_bunker_team(
    spec_name: str,
    npc_count: int = 4,
    player_has_spec: bool = True
) -> Dict:
    """
    Simulate bonuses + effectiveness for a full bunker team of one specialization.
    Returns combined report.
    """
    bonuses = get_bunker_set_bonus(spec_name, npc_count, player_has_spec)
    total_count = npc_count + (1 if player_has_spec else 0)
    
    # Simulate average NPC (for illustration)
    avg_npc = NPC(rarity_name="Rare", specialization_name=spec_name)
    advance_npc_time(avg_npc, 240)  # ~10 days of survival
    
    return {
        "specialization": spec_name,
        "total_members": total_count,
        "set_bonuses": bonuses,
        "example_npc_effectiveness": round(avg_npc.total_effectiveness(), 2),
        "note": f"Bonuses apply when {total_count} share {spec_name}"
    }


# =============================================================================
# Batch / Utility Helpers
# =============================================================================

def create_random_npc_team(size: int = 5) -> List[NPC]:
    """Generate a random team of NPCs for testing."""
    team = []
    for _ in range(size):
        rarity = random.choice(NPC_RARITIES).name
        spec = random.choice(NPC_SPECIALIZATIONS).name
        npc = NPC(rarity_name=rarity, specialization_name=spec)
        team.append(npc)
    return team


def advance_team_time(team: List[NPC], hours: int = 24):
    """Advance time for an entire NPC team."""
    for npc in team:
        advance_npc_time(npc, hours)


# =============================================================================
# Quick Test / Demo (run file directly)
# =============================================================================

if __name__ == "__main__":
    print("=== NPC Logic Test ===\n")

    # Discover & recruit
    discovered = discover_npc("high")
    if discovered:
        print("Discovered:", discovered.rarity_name, discovered.specialization_name)
        recruit_result = recruit_npc(discovered)
        print(recruit_result["message"])
    else:
        print("No NPC discovered this time.")

    # Mission example
    test_npc = NPC(rarity_name="Epic", specialization_name="Geneticist")
    print("\nBefore mission:", test_npc.status_report())
    
    mission_result = run_npc_mission(test_npc, difficulty=4, mission_type="research")
    print("Mission result:", mission_result)
    print("After mission:", test_npc.status_report())

    # Team stacking example
    print("\nSurvivalist team of 5 (player + 4 NPCs):")
    print(simulate_specialized_bunker_team("Survivalist", npc_count=4))

    # Reset daily
    reset_npc_daily(test_npc)
    print("\nAfter daily reset:", test_npc.status_report())
    
    # ... (existing code from previous npc.py logic)

def npc_recruitment_eligibility(scores: Scores, npc: NPC) -> bool:
    """Check if NPC is recruitable/available based on player scores."""
    requirements = npc_score_requirements(scores)
    if requirements["shady"] and npc.rarity_name == "Shady":  # Example: custom rarity or spec
        return True
    if requirements["good"] and npc.rarity_name == "Good": 
        return True
    if not requirements["available"]:
        print(f"NPC {npc.specialization_name} unavailable due to low activity score")
        return False
    return True

def recruit_npc(npc: NPC, player_scores: Scores):
    """Recruit with score check."""
    if npc_recruitment_eligibility(player_scores, npc):
        return {"success": True, "message": "NPC recruited"}
    return {"success": False, "message": "NPC unavailable - fix scores"}

# Update test block
if __name__ == "__main__":
    # ... (existing)
    print("\nNPC Recruitment Test:")
    test_scores = Scores(trust=-10, activity=25)  # Low trust/activity
    print(recruit_npc(test_npc, test_scores))
