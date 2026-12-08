"""
server/models/npc.py
NPC-related data models and constants for Days End
Includes rarities, specializations, set bonuses, and core NPC class.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional
import random

# =============================================================================
# NPC Rarity Tiers
# =============================================================================

@dataclass
class NPCRarity:
    name: str
    discovery_chance: float          # Base % in high-risk zones
    starting_expertise: float = 0.0  # Always starts at 0%
    notes: str = ""

NPC_RARITIES = [
    NPCRarity(
        name="Common",
        discovery_chance=80.0,
        notes="Basic labor; easy to find in safe/low-risk zones (urban ruins, starting areas)."
    ),
    NPCRarity(
        name="Uncommon",
        discovery_chance=45.0,
        notes="Specialized skills; moderate zones."
    ),
    NPCRarity(
        name="Rare",
        discovery_chance=15.0,
        notes="Advanced capabilities; riskier zones."
    ),
    NPCRarity(
        name="Epic",
        discovery_chance=5.0,
        notes="Unique abilities; high-risk areas."
    ),
    NPCRarity(
        name="Legendary",
        discovery_chance=0.5,
        notes="Game-changing traits; hives/extreme danger."
    ),
]

# =============================================================================
# NPC Specialization (14 total: 4 core + 10 secondaries)
# =============================================================================

@dataclass
class NPCSpecialization:
    name: str
    description: str
    set_bonuses: Dict[int, Dict[str, str]]  # count → {area: bonus}
    open_set_traits: Dict[int, List[str]] = field(default_factory=lambda: {2: [], 3: [], 4: [], 5: []})

NPC_SPECIALIZATIONS = [
    # Core (Phase 1 focus)
    NPCSpecialization(
        name="Survivalist",
        description="Foraging, shelter, basic survival",
        set_bonuses={
            2: {"upkeep_reduction": "-5%", "item_discovery_boost": "+5%"},
            3: {"upkeep_reduction": "-10%", "item_discovery_boost": "+10%"},
            4: {"upkeep_reduction": "-15%", "item_discovery_boost": "+15%"},
            5: {"upkeep_reduction": "-20%", "item_discovery_boost": "+20%"}
        }
    ),
    NPCSpecialization(
        name="Mechanic",
        description="Repair, crafting, tech maintenance",
        set_bonuses={
            2: {"production_increase": "+5%", "upkeep_reduction": "-5%"},
            3: {"production_increase": "+10%", "upkeep_reduction": "-10%"},
            4: {"production_increase": "+15%", "upkeep_reduction": "-15%"},
            5: {"production_increase": "+20%", "upkeep_reduction": "-20%"}
        }
    ),
    NPCSpecialization(
        name="Soldier",
        description="Combat, defense, raid coordination",
        set_bonuses={
            2: {"combat_effectiveness": "+10%"},
            3: {"combat_effectiveness": "+15%", "tactical_advantage": "+5%"},
            4: {"combat_effectiveness": "+20%", "tactical_advantage": "+10%"},
            5: {"combat_effectiveness": "+25%", "tactical_advantage": "+15%"}
        }
    ),
    NPCSpecialization(
        name="Engineer",
        description="Building, advanced tech, infrastructure",
        set_bonuses={
            2: {"production_increase": "+10%"},
            3: {"production_increase": "+15%", "upkeep_reduction": "-10%"},
            4: {"production_increase": "+20%", "upkeep_reduction": "-15%"},
            5: {"production_increase": "+25%", "upkeep_reduction": "-20%"}
        }
    ),

    # Secondaries (Phase 2+ unlock)
    NPCSpecialization(
        name="Tactician",
        description="Combat strategy, group coordination",
        set_bonuses={
            2: {"tactical_advantage": "+10%"},
            3: {"tactical_advantage": "+15%", "combat_effectiveness": "+5%"},
            4: {"tactical_advantage": "+20%", "combat_effectiveness": "+10%"},
            5: {"tactical_advantage": "+25%", "combat_effectiveness": "+15%"}
        }
    ),
    NPCSpecialization(
        name="Medical",
        description="Healing, surgery, virology",
        set_bonuses={
            2: {"health_recovery": "+10%"},
            3: {"health_recovery": "+15%", "infection_resistance": "+10%"},
            4: {"health_recovery": "+20%", "infection_resistance": "+15%"},
            5: {"health_recovery": "+25%", "infection_resistance": "+20%"}
        }
    ),
    NPCSpecialization(
        name="Chemist",
        description="Poisons, explosives, anti-alien compounds",
        set_bonuses={
            2: {"poison_effectiveness": "+10%"},
            3: {"poison_effectiveness": "+15%", "crafting_speed": "+5%"},
            4: {"poison_effectiveness": "+20%", "crafting_speed": "+10%"},
            5: {"poison_effectiveness": "+25%", "crafting_speed": "+15%"}
        }
    ),
    NPCSpecialization(
        name="Botanist",
        description="Plant cultivation, foraging optimization",
        set_bonuses={
            2: {"forage_yield": "+10%"},
            3: {"forage_yield": "+15%", "cultivation_speed": "+10%"},
            4: {"forage_yield": "+20%", "cultivation_speed": "+15%"},
            5: {"forage_yield": "+25%", "cultivation_speed": "+20%"}
        }
    ),
    NPCSpecialization(
        name="Weapons Master",
        description="Firearms, melee mastery",
        set_bonuses={
            2: {"weapon_accuracy": "+10%"},
            3: {"weapon_accuracy": "+15%", "durability_bonus": "+10%"},
            4: {"weapon_accuracy": "+20%", "durability_bonus": "+15%"},
            5: {"weapon_accuracy": "+25%", "durability_bonus": "+20%"}
        }
    ),
    NPCSpecialization(
        name="Martial Arts",
        description="Close combat, evasion",
        set_bonuses={
            2: {"melee_damage": "+10%"},
            3: {"melee_damage": "+15%", "evasion": "+10%"},
            4: {"melee_damage": "+20%", "evasion": "+15%"},
            5: {"melee_damage": "+25%", "evasion": "+20%"}
        }
    ),
    NPCSpecialization(
        name="Computer",
        description="Hacking, AI, electronics",
        set_bonuses={
            2: {"tech_research_speed": "+10%"},
            3: {"tech_research_speed": "+15%", "hacking_success": "+10%"},
            4: {"tech_research_speed": "+20%", "hacking_success": "+15%"},
            5: {"tech_research_speed": "+25%", "hacking_success": "+20%"}
        }
    ),
    NPCSpecialization(
        name="Tinkerer",
        description="Improvised devices, traps",
        set_bonuses={
            2: {"trap_effectiveness": "+10%"},
            3: {"trap_effectiveness": "+15%", "craft_speed": "+5%"},
            4: {"trap_effectiveness": "+20%", "craft_speed": "+10%"},
            5: {"trap_effectiveness": "+25%", "craft_speed": "+15%"}
        }
    ),

    # Late-game uncovered (advanced)
    NPCSpecialization(
        name="Physicist",
        description="Energy, harmonics, anti-gravity research",
        set_bonuses={
            2: {"tech_research_speed": "+15%"},
            3: {"tech_research_speed": "+20%", "energy_efficiency": "+10%"},
            4: {"tech_research_speed": "+25%", "energy_efficiency": "+15%"},
            5: {"tech_research_speed": "+30%", "energy_efficiency": "+20%"}
        }
    ),
    NPCSpecialization(
        name="Geneticist",
        description="Alien biology, counter-nematode research",
        set_bonuses={
            2: {"anti_alien_effect": "+10%"},
            3: {"anti_alien_effect": "+15%", "research_sync": "+10%"},
            4: {"anti_alien_effect": "+20%", "research_sync": "+15%"},
            5: {"anti_alien_effect": "+25%", "research_sync": "+20%"}
        }
    ),
    NPCSpecialization(
        name="Bio-Engineer",
        description="Hybrid tech, bio-fusion",
        set_bonuses={
            2: {"hybrid_craft_bonus": "+10%"},
            3: {"hybrid_craft_bonus": "+15%", "production_boost": "+10%"},
            4: {"hybrid_craft_bonus": "+20%", "production_boost": "+15%"},
            5: {"hybrid_craft_bonus": "+25%", "production_boost": "+20%"}
        }
    ),
]

# =============================================================================
# Core NPC Class (instance per discovered NPC)
# =============================================================================

@dataclass
class NPC:
    rarity_name: str
    specialization_name: Optional[str] = None  # Assigned when recruited
    global_expertise: float = 0.0
    per_mission_multiplier: float = 1.0
    hours_survived: int = 0
    mission_success_count: int = 0

    def advance_hour(self):
        self.hours_survived += 1
        self.global_expertise += 0.3 * self.per_mission_multiplier
        self.global_expertise = min(70.0, self.global_expertise)

    def run_mission(self, difficulty: int = 3) -> Dict[str, str]:
        death_risk = difficulty / 100.0
        equipment_loss_risk = difficulty * 0.05
        if random.random() < death_risk * (1 - self.global_expertise / 200):
            return {"outcome": "death"}
        if random.random() < equipment_loss_risk * (1 - self.global_expertise / 200):
            return {"outcome": "equipment_loss"}
        self.mission_success_count += 1
        self.global_expertise += 0.5 * difficulty * self.per_mission_multiplier
        self.per_mission_multiplier = min(4.0, self.per_mission_multiplier + 1)
        return {"outcome": "success"}

    def reset_daily_multiplier(self):
        self.per_mission_multiplier = 1.0

    def total_effectiveness(self) -> float:
        return (1 + self.global_expertise / 100) * self.per_mission_multiplier

    def status_report(self) -> Dict:
        return {
            "rarity": self.rarity_name,
            "specialization": self.specialization_name or "None",
            "global_expertise": round(self.global_expertise, 2),
            "per_mission_multiplier": self.per_mission_multiplier,
            "hours_survived": self.hours_survived,
            "mission_success_count": self.mission_success_count,
            "total_effectiveness": round(self.total_effectiveness(), 2)
        }

# =============================================================================
# Helper Functions
# =============================================================================

def get_set_bonus(specialization_name: str, set_count: int) -> Dict[str, str]:
    """Retrieve set bonus for a given specialization and count (2-5)."""
    spec = next((s for s in NPC_SPECIALIZATIONS if s.name == specialization_name), None)
    if spec:
        return spec.set_bonuses.get(set_count, {})
    return {}

def simulate_bunker_stacking(specialization_name: str, num_npcs: int = 4) -> Dict[str, str]:
    """Simulate stacking bonuses for player + NPCs of same type (max 5 total)."""
    set_count = 1 + num_npcs  # Player counts as 1
    return get_set_bonus(specialization_name, set_count)

def simulate_discovery(zone_risk: str = "low") -> str:
    """Simulate NPC discovery based on rarity chance (scaled by zone risk)."""
    chances = [r.discovery_chance for r in NPC_RARITIES]
    if zone_risk == "low":
        chances[0] *= 1.5  # Common more likely
    elif zone_risk == "high":
        chances[-1] *= 2.0  # Legendary more likely
    total = sum(chances)
    probs = [c / total for c in chances]
    return random.choices([r.name for r in NPC_RARITIES], probs)[0]

# Quick test (run file directly)
if __name__ == "__main__":
    print("=== NPC Model Test ===")
    print("Random discovery (high risk):", simulate_discovery("high"))
    
    print("\nSurvivalist set of 5 bonuses:")
    print(simulate_bunker_stacking("Survivalist", 4))
    
    npc = NPC(rarity_name="Rare", specialization_name="Tactician")
    for _ in range(30):
        npc.advance_hour()
    print("\nSample NPC after 30 hours:")
    print(npc.status_report())