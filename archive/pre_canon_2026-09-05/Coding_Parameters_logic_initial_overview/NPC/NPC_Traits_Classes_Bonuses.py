"""
Days End - NPC Specialization and Set Bonus Script
This script catalogs all NPC types (same as player classes: 4 core + 10 secondaries) with their stacking set bonuses.
- Set bonuses for 2, 3, 4, 5 of the same type in bunker (player + up to 4 NPCs).
- Bonuses are additive and scale with NPC expertise (not modeled here; see expertise script).
- Open field for set bonus traits (e.g., rarity traits, mission modifiers) – blank for now, assignable later.

Structure:
- NPCSpecialization class: Bonuses for each set level, open traits dict.
- Global NPC_SPECIALIZATIONS list: Exhaustive 14 types.
- Helper functions: Calculate set bonus for a given count, simulate bunker stacking.

Bonuses apply to player areas: Upkeep, Production, Combat Effectiveness, Tactical Advantage, Item Discovery & Quality.
"""

from typing import Dict, List, Optional
from dataclasses import dataclass

@dataclass
class NPCSpecialization:
    name: str
    description: str  # Role focus
    set_bonuses: Dict[int, Dict[str, str]]  # Key: set count (2-5), Value: dict of bonuses (e.g., {'upkeep_reduction': '-5%'})
    open_set_traits: Dict[int, List[str]] = None  # Open for later assignment (e.g., {5: ['Auto-forage 2x']})

    def __init__(self, name: str, description: str, set_bonuses: Dict[int, Dict[str, str]]):
        self.name = name
        self.description = description
        self.set_bonuses = set_bonuses
        self.open_set_traits = {2: [], 3: [], 4: [], 5: []}  # Blank/open for each set level

# =============================================================================
# Global NPC Specializations List (14 Types: 4 Core + 10 Secondaries)
# =============================================================================

NPC_SPECIALIZATIONS: List[NPCSpecialization] = [
    # Core Classes
    NPCSpecialization(
        name="Survivalist",
        description="Resource gathering and self-sufficiency.",
        set_bonuses={
            2: {'upkeep_reduction': '-5%', 'item_discovery_boost': '+5%'},
            3: {'upkeep_reduction': '-10%', 'item_discovery_boost': '+10%', 'production_increase': '+5%'},
            4: {'upkeep_reduction': '-15%', 'item_discovery_boost': '+15%', 'production_increase': '+10%', 'tactical_advantage': '+5%'},
            5: {'upkeep_reduction': '-20%', 'item_discovery_boost': '+20%', 'production_increase': '+15%', 'tactical_advantage': '+10%'}
        }
    ),
    NPCSpecialization(
        name="Mechanic",
        description="Repair and machine efficiency.",
        set_bonuses={
            2: {'upkeep_reduction': '-5%', 'production_increase': '+5%'},
            3: {'upkeep_reduction': '-10%', 'production_increase': '+10%', 'item_discovery_boost': '+5%'},
            4: {'upkeep_reduction': '-15%', 'production_increase': '+15%', 'item_discovery_boost': '+10%', 'combat_effectiveness': '+5%'},
            5: {'upkeep_reduction': '-20%', 'production_increase': '+20%', 'item_discovery_boost': '+15%', 'combat_effectiveness': '+10%'}
        }
    ),
    NPCSpecialization(
        name="Soldier",
        description="Combat and defense.",
        set_bonuses={
            2: {'combat_effectiveness': '+5%', 'tactical_advantage': '+5%'},
            3: {'combat_effectiveness': '+10%', 'tactical_advantage': '+10%', 'upkeep_reduction': '-5%'},
            4: {'combat_effectiveness': '+15%', 'tactical_advantage': '+15%', 'upkeep_reduction': '-10%', 'production_increase': '+5%'},
            5: {'combat_effectiveness': '+20%', 'tactical_advantage': '+20%', 'upkeep_reduction': '-15%', 'production_increase': '+10%'}
        }
    ),
    NPCSpecialization(
        name="Engineer",
        description="Tech and advanced crafting.",
        set_bonuses={
            2: {'production_increase': '+5%', 'item_discovery_boost': '+5%'},
            3: {'production_increase': '+10%', 'item_discovery_boost': '+10%', 'upkeep_reduction': '-5%'},
            4: {'production_increase': '+15%', 'item_discovery_boost': '+15%', 'upkeep_reduction': '-10%', 'tactical_advantage': '+5%'},
            5: {'production_increase': '+20%', 'item_discovery_boost': '+20%', 'upkeep_reduction': '-15%', 'tactical_advantage': '+10%'}
        }
    ),
    # Secondaries
    NPCSpecialization(
        name="Tactician",
        description="Combat strategy and group coordination.",
        set_bonuses={
            2: {'tactical_advantage': '+5%', 'combat_effectiveness': '+5%'},
            3: {'tactical_advantage': '+10%', 'combat_effectiveness': '+10%', 'production_increase': '+5%'},
            4: {'tactical_advantage': '+15%', 'combat_effectiveness': '+15%', 'production_increase': '+10%', 'upkeep_reduction': '-5%'},
            5: {'tactical_advantage': '+20%', 'combat_effectiveness': '+20%', 'production_increase': '+15%', 'upkeep_reduction': '-10%'}
        }
    ),
    NPCSpecialization(
        name="Medical",
        description="Healing and virology.",
        set_bonuses={
            2: {'upkeep_reduction': '-5%', 'item_discovery_boost': '+5%'},
            3: {'upkeep_reduction': '-10%', 'item_discovery_boost': '+10%', 'production_increase': '+5%'},
            4: {'upkeep_reduction': '-15%', 'item_discovery_boost': '+15%', 'production_increase': '+10%', 'combat_effectiveness': '+5%'},
            5: {'upkeep_reduction': '-20%', 'item_discovery_boost': '+20%', 'production_increase': '+15%', 'combat_effectiveness': '+10%'}
        }
    ),
    NPCSpecialization(
        name="Computer",
        description="Hacking and automation.",
        set_bonuses={
            2: {'production_increase': '+5%', 'tactical_advantage': '+5%'},
            3: {'production_increase': '+10%', 'tactical_advantage': '+10%', 'item_discovery_boost': '+5%'},
            4: {'production_increase': '+15%', 'tactical_advantage': '+15%', 'item_discovery_boost': '+10%', 'upkeep_reduction': '-5%'},
            5: {'production_increase': '+20%', 'tactical_advantage': '+20%', 'item_discovery_boost': '+15%', 'upkeep_reduction': '-10%'}
        }
    ),
    NPCSpecialization(
        name="Weapons Master",
        description="Weapon expertise and production.",
        set_bonuses={
            2: {'combat_effectiveness': '+5%', 'production_increase': '+5%'},
            3: {'combat_effectiveness': '+10%', 'production_increase': '+10%', 'item_discovery_boost': '+5%'},
            4: {'combat_effectiveness': '+15%', 'production_increase': '+15%', 'item_discovery_boost': '+10%', 'tactical_advantage': '+5%'},
            5: {'combat_effectiveness': '+20%', 'production_increase': '+20%', 'item_discovery_boost': '+15%', 'tactical_advantage': '+10%'}
        }
    ),
    NPCSpecialization(
        name="Martial Arts",
        description="Close combat and stamina.",
        set_bonuses={
            2: {'combat_effectiveness': '+5%', 'upkeep_reduction': '-5%'},
            3: {'combat_effectiveness': '+10%', 'upkeep_reduction': '-10%', 'production_increase': '+5%'},
            4: {'combat_effectiveness': '+15%', 'upkeep_reduction': '-15%', 'production_increase': '+10%', 'tactical_advantage': '+5%'},
            5: {'combat_effectiveness': '+20%', 'upkeep_reduction': '-20%', 'production_increase': '+15%', 'tactical_advantage': '+10%'}
        }
    ),
    NPCSpecialization(
        name="Chemist",
        description="Chemicals and poisons.",
        set_bonuses={
            2: {'production_increase': '+5%', 'item_discovery_boost': '+5%'},
            3: {'production_increase': '+10%', 'item_discovery_boost': '+10%', 'upkeep_reduction': '-5%'},
            4: {'production_increase': '+15%', 'item_discovery_boost': '+15%', 'upkeep_reduction': '-10%', 'combat_effectiveness': '+5%'},
            5: {'production_increase': '+20%', 'item_discovery_boost': '+20%', 'upkeep_reduction': '-15%', 'combat_effectiveness': '+10%'}
        }
    ),
    # Uncovered (Late-Game)
    NPCSpecialization(
        name="Physicist",
        description="Physics and advanced tech.",
        set_bonuses={
            2: {'production_increase': '+5%', 'tactical_advantage': '+5%'},
            3: {'production_increase': '+10%', 'tactical_advantage': '+10%', 'item_discovery_boost': '+5%'},
            4: {'production_increase': '+15%', 'tactical_advantage': '+15%', 'item_discovery_boost': '+10%', 'upkeep_reduction': '-5%'},
            5: {'production_increase': '+20%', 'tactical_advantage': '+20%', 'item_discovery_boost': '+15%', 'upkeep_reduction': '-10%'}
        }
    ),
    NPCSpecialization(
        name="AI Specialist",
        description="AI and automation.",
        set_bonuses={
            2: {'production_increase': '+5%', 'tactical_advantage': '+5%'},
            3: {'production_increase': '+10%', 'tactical_advantage': '+10%', 'upkeep_reduction': '-5%'},
            4: {'production_increase': '+15%', 'tactical_advantage': '+15%', 'upkeep_reduction': '-10%', 'item_discovery_boost': '+5%'},
            5: {'production_increase': '+20%', 'tactical_advantage': '+20%', 'upkeep_reduction': '-15%', 'item_discovery_boost': '+10%'}
        }
    ),
    NPCSpecialization(
        name="Geneticist",
        description="Genetic manipulation.",
        set_bonuses={
            2: {'upkeep_reduction': '-5%', 'item_discovery_boost': '+5%'},
            3: {'upkeep_reduction': '-10%', 'item_discovery_boost': '+10%', 'production_increase': '+5%'},
            4: {'upkeep_reduction': '-15%', 'item_discovery_boost': '+15%', 'production_increase': '+10%', 'combat_effectiveness': '+5%'},
            5: {'upkeep_reduction': '-20%', 'item_discovery_boost': '+20%', 'production_increase': '+15%', 'combat_effectiveness': '+10%'}
        }
    ),
    NPCSpecialization(
        name="Bio-Engineer",
        description="Bio-hybrid tech.",
        set_bonuses={
            2: {'upkeep_reduction': '-5%', 'production_increase': '+5%'},
            3: {'upkeep_reduction': '-10%', 'production_increase': '+10%', 'item_discovery_boost': '+5%'},
            4: {'upkeep_reduction': '-15%', 'production_increase': '+15%', 'item_discovery_boost': '+10%', 'tactical_advantage': '+5%'},
            5: {'upkeep_reduction': '-20%', 'production_increase': '+20%', 'item_discovery_boost': '+15%', 'tactical_advantage': '+10%'}
        }
    )
]

# =============================================================================
# Helper Functions
# =============================================================================

def get_set_bonus(specialization_name: str, set_count: int) -> Dict[str, str]:
    """Get set bonus for a given count (2-5)."""
    spec = next((s for s in NPC_SPECIALIZATIONS if s.name == specialization_name), None)
    if spec:
        return spec.set_bonuses.get(set_count, {})
    return {}

def simulate_bunker_stacking(specialization_name: str, num_npcs: int = 4) -> Dict[str, str]:
    """Simulate stacking bonuses for player + NPCs of same type (max 5 total)."""
    set_count = 1 + num_npcs  # Player + NPCs
    return get_set_bonus(specialization_name, set_count)

# =============================================================================
# Example Usage
# =============================================================================

if __name__ == "__main__":
    # Example: Survivalist with 3 NPCs (set of 4)
    bonuses = simulate_bunker_stacking("Survivalist", 3)
    print("Survivalist with 3 NPCs (set of 4):")
    for area, bonus in bonuses.items():
        print(f"{area}: {bonus}")
    
    # Example: Engineer with 4 NPCs (set of 5)
    bonuses = simulate_bunker_stacking("Engineer", 4)
    print("\nEngineer with 4 NPCs (set of 5):")
    for area, bonus in bonuses.items():
        print(f"{area}: {bonus}")
    
    # Add starting traits if assigned later (example)
    spec = NPC_SPECIALIZATIONS[0]
    spec.open_set_traits[5] = ["Auto-forage missions yield 2x resources"]
    print(f"\nSurvivalist set 5 traits: {spec.open_set_traits[5]}")