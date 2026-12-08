"""
Days End - Phase Two Secondary Specializations Script
This script lists secondary specializations available to players in Phase Two.
Each specialization includes its skill set, drawn from the full original list (core + uncovered), excluding the player's core Phase One role.
Secondary specializations reset to player choice on death (no carryover).
Alliances gain bonuses based on the number of unique secondary specializations among members (e.g., 5+ unique = +20% research sync speed; 10+ unique = +30% production; exact bonuses tunable).

Structure:
- SecondarySpecialization class: Skill set and description.
- Global SECONDARY_SPECIALIZATIONS list: Exhaustive from original (excluding consolidated Phase One cores).
- Helper functions: Filter by core exclusion, simulate alliance bonus (based on unique secondaries).

Phase Two: Players choose 1 secondary to expand core role. Alliances benefit from diversity (e.g., bonuses for 5+ unique secondaries).
"""

from typing import List, Dict, Optional
from dataclasses import dataclass
import random

@dataclass
class SecondarySpecialization:
    name: str
    description: str  # Role focus
    skill_set: List[str]  # Exact skills from original list
    unlocked_phase: str  # "Phase Two" or "Late-Game Uncovered"
    notes: str  # Compatibility with core roles, alliance bonuses

# =============================================================================
# Global Secondary Specializations List (From Original, Excluding Phase One Cores)
# =============================================================================

SECONDARY_SPECIALIZATIONS: List[SecondarySpecialization] = [
    SecondarySpecialization(
        name="Tactician",
        description="Combat strategy and group coordination.",
        skill_set=["Combat Bonus", "Points of Entry", "Tactical Advantage", "Formations", "Tools for the Job"],
        unlocked_phase="Phase Two",
        notes="Complements Soldier core for raids; Mechanic for traps. Alliance bonus: +10% raid success if 3+ Tacticians."
    ),
    SecondarySpecialization(
        name="Medical",
        description="Healing, surgery, and virology.",
        skill_set=["Surgery", "Beyond First Aid", "Pharmacist", "Resuscitation and Rescue", "Virology"],
        unlocked_phase="Phase Two",
        notes="Essential for health debuffs; pairs with Survivalist for herbal meds. Alliance bonus: +15% health recovery if 2+ Medical."
    ),
    SecondarySpecialization(
        name="Computer",
        description="Hacking, communications, and automation.",
        skill_set=["Hacking", "Communications", "Blueprints", "Automated Systems", "Programming"],
        unlocked_phase="Phase Two",
        notes="Expands Engineer for tech sync; Mechanic for repairs. Alliance bonus: +20% research sync if 4+ Computer."
    ),
    SecondarySpecialization(
        name="Weapons Master",
        description="Expertise in ranged and melee weapons.",
        skill_set=["Hand Guns", "Melee Weapons", "Rifles", "Sniper Rifles", "Explosives"],
        unlocked_phase="Phase Two",
        notes="Boosts Soldier for advanced combat; Engineer for weapon dev. Alliance bonus: +25% raid damage if 3+ Weapons Masters."
    ),
    SecondarySpecialization(
        name="Martial Arts",
        description="Close combat, stamina, and balance.",
        skill_set=["Hand to Hand", "Meditation", "Metabolic Balance", "Melee Weapons", "Monk"],
        unlocked_phase="Phase Two",
        notes="Enhances Soldier for melee; Survivalist for endurance. Alliance bonus: +15% defense if 2+ Martial Arts."
    ),
    SecondarySpecialization(
        name="Chemist",
        description="Explosives, poisons, and materials.",
        skill_set=["Explosives", "Bio-Chemist", "Batteries", "Drugs/Poisons", "Metallurgy"],
        unlocked_phase="Phase Two",
        notes="Complements Engineer for crafting; Medical for meds. Alliance bonus: +20% manufacturing if 4+ Chemists."
    ),
    # Uncovered (Late-Game, but available as secondary in Phase Two+ for advanced players)
    SecondarySpecialization(
        name="Physicist",
        description="Theoretical and experimental physics for advanced tech.",
        skill_set=["Theoretical Physicist", "Applied Physicist", "Experimental Physicist"],
        unlocked_phase="Late-Game Uncovered",
        notes="Pairs with Engineer for anti-grav/fusion; unlocks in Phase Two via discovery. Alliance bonus: +30% tech research if 5+ unique uncovered."
    ),
    SecondarySpecialization(
        name="AI Specialist",
        description="AI frameworks and modeling for automation.",
        skill_set=["AI Framework", "AI Architect", "AI Modeling"],
        unlocked_phase="Late-Game Uncovered",
        notes="Expands Computer/Engineer for robotics; Phase Two discovery. Alliance bonus: +25% production if 3+ AI Specialists."
    ),
    SecondarySpecialization(
        name="Geneticist",
        description="Genetic manipulation and epigenetics.",
        skill_set=["Epigenetics", "Genetic Breakdown", "Vectors and Genetic Implanting"],
        unlocked_phase="Late-Game Uncovered",
        notes="Complements Medical/Bio-Engineer for mods; Phase Two capture discovery. Alliance bonus: +20% health for alliances with 4+ Geneticists."
    ),
    SecondarySpecialization(
        name="Bio-Engineer",
        description="Prosthetics and artificial life from alien fungi.",
        skill_set=["Prosthetics", "Alien Fungi", "Artificial Life"],
        unlocked_phase="Late-Game Uncovered",
        notes="Expands Medical/Engineer for hybrids; Phase Two fungi discovery. Alliance bonus: +30% survival buffs for 5+ Bio-Engineers."
    ),
]

# =============================================================================
# Alliance Bonuses for Secondary Specializations
# =============================================================================

def calculate_alliance_bonus(unique_secondaries: int) -> Dict:
    """Bonuses for alliances based on number of unique secondary specializations."""
    if unique_secondaries >= 10:
        return {"research_sync_speed": "+30%", "production": "+30%", "other": "+20% tech research"}
    elif unique_secondaries >= 5:
        return {"research_sync_speed": "+20%", "production": "+20%", "other": "+15% group health"}
    else:
        return {"research_sync_speed": "0%", "production": "0%", "other": "0%"}

# =============================================================================
# Helper Functions
# =============================================================================

def filter_secondary_by_core(core_name: str) -> List[SecondarySpecialization]:
    """Filter secondaries excluding the player's core Phase One role."""
    excluded = ["Survivalist", "Mechanic", "Soldier", "Engineer"]  # Consolidated cores
    return [spec for spec in SECONDARY_SPECIALIZATIONS if spec.name not in excluded]

def simulate_alliance_diversity(alliance_size: int = 10) -> int:
    """Simulate number of unique secondaries in an alliance (random for testing)."""
    available = len(SECONDARY_SPECIALIZATIONS)
    return random.randint(min(4, alliance_size), min(available, alliance_size * 1.2))

# =============================================================================
# Example Usage
# =============================================================================

if __name__ == "__main__":
    # Example: Secondaries for a Soldier core
    soldier_secondaries = filter_secondary_by_core("Soldier")
    print("Secondaries for Soldier Core:")
    for spec in soldier_secondaries[:3]:  # First 3 for brevity
        print(f"- {spec.name}: Skills {spec.skill_set}")
    
    # Example: Alliance bonus simulation
    alliance_unique = simulate_alliance_diversity(10)
    bonus = calculate_alliance_bonus(alliance_unique)
    print(f"\nAlliance with {alliance_unique} unique secondaries: {bonus}")