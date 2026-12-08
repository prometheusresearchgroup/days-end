import math
import random
from datetime import datetime, timedelta

# =============================================================================
# Bunker Resource Constants (Phase One - Survival Baseline)
# =============================================================================

# Per person per real-world day
BASE_WATER_L_PER_DAY = 2.2       # WHO minimum + light hygiene
BASE_CALORIES_PER_DAY = 1300     # Sedentary survival minimum
BASE_HEAT_WOOD_KG_PER_DAY = 3.0  # Small fire shared

# NPC mission extra consumption (per NPC per day of mission)
MISSION_EXTRA = {
    'light':    {'calories': 400, 'water': 0.5},
    'moderate': {'calories': 800, 'water': 1.0},
    'heavy':    {'calories': 1200, 'water': 1.8},
    'technical': {'calories': 600, 'water': 0.8}
}

# Desertion thresholds and probabilities
DESERTION_FOOD_DAYS_THRESHOLD = 3.0
DESERTION_CHANCE_BASE = 0.25     # 25% base when <3 days food
DESERTION_CHANCE_PER_DAY_BELOW = 0.10  # +10% per day below threshold

# Starting bunker example (tunable)
STARTING_WATER_L = 50.0
STARTING_CALORIES = 25000.0
STARTING_WOOD_KG = 60.0
MAX_BUNKER_OCCUPANTS = 8  # Including player

# =============================================================================
# Bunker State Class
# =============================================================================

class Bunker:
    def __init__(self, player_count=1, npcs=0, mission_assignments=None):
        self.player_count = player_count
        self.npcs = npcs
        self.total_occupants = player_count + npcs
        
        # Stockpiles
        self.water_l = STARTING_WATER_L
        self.calories = STARTING_CALORIES
        self.wood_kg = STARTING_WOOD_KG
        
        # Mission assignments (dict: mission_type -> count of NPCs)
        self.mission_assignments = mission_assignments or {}
        self.last_update = datetime.utcnow()

    def total_daily_needs(self):
        """Calculate baseline + mission extra consumption per real day."""
        baseline_water = BASE_WATER_L_PER_DAY * self.total_occupants
        baseline_calories = BASE_CALORIES_PER_DAY * self.total_occupants
        baseline_heat = BASE_HEAT_WOOD_KG_PER_DAY * self.total_occupants  # shared scaling
        
        extra_calories = 0
        extra_water = 0
        
        for mission_type, count in self.mission_assignments.items():
            if mission_type in MISSION_EXTRA:
                extra_calories += MISSION_EXTRA[mission_type]['calories'] * count
                extra_water += MISSION_EXTRA[mission_type]['water'] * count
        
        return {
            'water_l': baseline_water + extra_water,
            'calories': baseline_calories + extra_calories,
            'wood_kg': baseline_heat
        }

    def days_of_supply(self):
        """Days remaining based on current stock and daily needs."""
        needs = self.total_daily_needs()
        if needs['calories'] <= 0:
            return float('inf')
        return {
            'water': self.water_l / needs['water_l'] if needs['water_l'] > 0 else float('inf'),
            'calories': self.calories / needs['calories'] if needs['calories'] > 0 else float('inf'),
            'wood': self.wood_kg / needs['wood_kg'] if needs['wood_kg'] > 0 else float('inf')
        }

    def update(self, days_passed: float):
        """Advance bunker state by real days (offline or online)."""
        if days_passed <= 0:
            return
        
        needs = self.total_daily_needs()
        
        # Consume resources
        self.water_l -= needs['water_l'] * days_passed
        self.calories -= needs['calories'] * days_passed
        self.wood_kg -= needs['wood_kg'] * days_passed
        
        # Clamp to zero
        self.water_l = max(0, self.water_l)
        self.calories = max(0, self.calories)
        self.wood_kg = max(0, self.wood_kg)
        
        # Desertion check (only on calories shortage)
        supply_days = self.days_of_supply()['calories']
        if supply_days < DESERTION_FOOD_DAYS_THRESHOLD and self.npcs > 0:
            desperation_days = DESERTION_FOOD_DAYS_THRESHOLD - supply_days
            chance = DESERTION_CHANCE_BASE + (desperation_days * DESERTION_CHANCE_PER_DAY_BELOW)
            chance = min(0.60, chance)  # Cap at 60%
            
            deserters = 0
            for _ in range(self.npcs):
                if random.random() < chance:
                    deserters += 1
            
            if deserters > 0:
                self.npcs -= deserters
                self.total_occupants -= deserters
                print(f"{deserters} NPC(s) deserted due to imminent starvation. Remaining NPCs: {self.npcs}")

    def status_report(self):
        """Current state summary."""
        supply = self.days_of_supply()
        return {
            'occupants': self.total_occupants,
            'npcs': self.npcs,
            'water_l': round(self.water_l, 1),
            'calories': round(self.calories, 0),
            'wood_kg': round(self.wood_kg, 1),
            'days_water': round(supply['water'], 1),
            'days_calories': round(supply['calories'], 1),
            'days_wood': round(supply['wood'], 1)
        }


# =============================================================================
# Example Simulation: Player offline for N days
# =============================================================================

def simulate_offline_scenario(initial_npcs=4, days_offline=10, mission_assignments=None):
    bunker = Bunker(player_count=1, npcs=initial_npcs, mission_assignments=mission_assignments or {})
    
    print("Starting bunker state:")
    print(bunker.status_report())
    print()
    
    bunker.update(days_offline)
    
    print(f"After {days_offline} real days offline:")
    print(bunker.status_report())
    
    return bunker


# Run example
if __name__ == "__main__":
    # Example 1: No missions, 10 days offline
    print("=== Example 1: No missions, 10 days offline ===\n")
    simulate_offline_scenario(initial_npcs=4, days_offline=10)
    
    print("\n" + "="*50 + "\n")
    
    # Example 2: 2 NPCs on light foraging, 12 days offline
    print("=== Example 2: 2 NPCs on light foraging, 12 days offline ===\n")
    missions = {'light': 2}
    simulate_offline_scenario(initial_npcs=4, days_offline=12, mission_assignments=missions)