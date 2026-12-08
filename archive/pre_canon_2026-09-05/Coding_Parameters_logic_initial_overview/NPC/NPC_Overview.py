"""
Days End - NPC Rarity and Expertise Simulation Script
This script models NPCs in Phase One, including rarity tiers, expertise progression, and mission risks.
- All NPCs start at 0% expertise, regardless of rarity.
- Expertise grows slowly (0.3% per real hour survived, mission-based multipliers).
- Cap at 70% for all.
- No starting modifiers/traits (left blank/open for later assignment).
- Discovery chance as specified.
- Missions: Risk of death or equipment loss; success adds multipliers.
- Individualized: No shared bonuses; each NPC has own expertise.

Structure:
- NPCRarity class: Discovery chance and open trait/modifier slots.
- NPC class: Expertise simulation, mission running, risks.
- Global NPC_RARITIES list: Common to Legendary.
- Helper functions: Simulate discovery, expertise growth, mission success/risks.
"""

from typing import List, Dict, Optional
from dataclasses import dataclass
import random

# =============================================================================
# NPC Rarity Class (Discovery and Open Traits/Modifiers)
# =============================================================================

@dataclass
class NPCRarity:
    name: str
    discovery_chance: float  # % chance in high-risk zones (scales down in low-risk)
    starting_expertise: float = 0.0  # Always 0%
    starting_traits: Optional[List[str]] = None  # Blank/open for later
    starting_modifiers: Optional[Dict[str, float]] = None  # Blank/open for later (e.g., {'death_risk_reduction': -0.05})
    notes: str = ""

# Global NPC Rarity List
NPC_RARITIES: List[NPCRarity] = [
    NPCRarity(
        name="Common",
        discovery_chance=80.0,
        notes="Basic labor; easy to find in safe/low-risk zones (urban ruins, starting areas)."
    ),
    NPCRarity(
        name="Uncommon",
        discovery_chance=15.0,
        notes="Slight edge; found in moderate-risk zones (forests, suburbs)."
    ),
    NPCRarity(
        name="Rare",
        discovery_chance=4.0,
        notes="Valuable; appear in higher-risk areas (early hives, abandoned labs)."
    ),
    NPCRarity(
        name="Epic",
        discovery_chance=0.9,
        notes="Rare discoveries; typically in dangerous or hidden zones (underground, restricted areas)."
    ),
    NPCRarity(
        name="Legendary",
        discovery_chance=0.1,
        notes="Extremely rare; end-Phase One or later zones (high-risk hives, special events). Worth swapping for."
    ),
]

# =============================================================================
# NPC Class (Expertise Progression and Mission Simulation)
# =============================================================================

class NPC:
    def __init__(self, rarity_name: str = "Common"):
        # Find rarity
        self.rarity = next((r for r in NPC_RARITIES if r.name == rarity_name), NPC_RARITIES[0])  # Default Common
        
        # Expertise
        self.global_expertise = self.rarity.starting_expertise  # Always 0
        self.per_mission_multiplier = 1.0  # Starts at 1x
        self.hours_survived = 0.0  # Real hours
        self.mission_success_count = 0  # For tracking
        
        # Caps and rates
        self.expertise_cap = 70.0
        self.global_rate_per_hour = 0.003  # 0.3%
        self.multiplier_per_success = 1.0  # +1x per success
        self.multiplier_daily_cap = 2.0  # Max ×2 daily

    def advance_hour(self):
        """Simulate 1 real hour survived (offline or online)."""
        self.hours_survived += 1
        additional = math.sqrt(self.hours_survived) * 0.03  # Diminishing curve
        self.global_expertise = min(self.expertise_cap, self.global_expertise + additional)

    def run_mission(self, difficulty: int = 3) -> Dict:
        """Simulate a mission: Success adds multiplier; failure risks death/equipment loss."""
        # Success chance (base 60% - difficulty adjustment)
        success_chance = max(0.1, 0.6 - (difficulty * 0.05))
        
        if random.random() < success_chance:
            self.mission_success_count += 1
            if self.per_mission_multiplier < self.multiplier_daily_cap:
                self.per_mission_multiplier += self.multiplier_per_success
            return {"success": True, "outcome": "Mission complete - +multiplier"}
        else:
            # Failure: 10-40% death, 10-25% equipment loss
            death_risk = random.uniform(0.1, 0.4)
            equipment_loss_risk = random.uniform(0.1, 0.25)
            
            if random.random() < death_risk:
                return {"success": False, "outcome": "NPC death - permanent loss"}
            elif random.random() < equipment_loss_risk:
                return {"success": False, "outcome": "Equipment loss - repair cost"}
            return {"success": False, "outcome": "Failure - no loss, but no gain"}

    def reset_daily_multiplier(self):
        """Reset per-mission multiplier at end of real day."""
        self.per_mission_multiplier = 1.0

    def total_effectiveness(self) -> float:
        """Total effectiveness (global + multiplier)."""
        return (1 + (self.global_expertise / 100)) * self.per_mission_multiplier

    def status_report(self) -> Dict:
        """Current NPC status."""
        return {
            "rarity": self.rarity.name,
            "global_expertise": self.global_expertise,
            "per_mission_multiplier": self.per_mission_multiplier,
            "hours_survived": self.hours_survived,
            "mission_success_count": self.mission_success_count,
            "total_effectiveness": self.total_effectiveness()
        }

# =============================================================================
# Helper Functions
# =============================================================================

def simulate_discovery(zone_risk: str = "low") -> str:
    """Simulate NPC discovery based on rarity chance (scaled by zone risk)."""
    chances = [r.discovery_chance for r in NPC_RARITIES]
    if zone_risk == "low":
        chances[0] *= 1.5  # Common more likely in safe zones
    elif zone_risk == "high":
        chances[-1] *= 2.0  # Legendary more likely in dangerous zones
    
    # Normalize
    total = sum(chances)
    probs = [c / total for c in chances]
    
    return random.choices([r.name for r in NPC_RARITIES], probs)[0]

# =============================================================================
# Example Usage
# =============================================================================

if __name__ == "__main__":
    # Example: Create Rare NPC and simulate 100 hours + 3 missions
    npc = NPC(rarity_name="Rare")
    for _ in range(100):
        npc.advance_hour()
    
    print("After 100 hours:")
    print(npc.status_report())
    
    # Simulate 3 missions
    for i in range(3):
        result = npc.run_mission(difficulty=3)
        print(f"Mission {i+1}: {result['outcome']}")
    
    print("\nAfter missions:")
    print(npc.status_report())
    
    # Reset daily
    npc.reset_daily_multiplier()
    print("\nAfter daily reset:")
    print(npc.status_report())
    
    # Discovery sim
    discovered = simulate_discovery("high")
    print(f"\nDiscovered NPC rarity in high-risk zone: {discovered}")