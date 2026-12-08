"""
server/logic/bunkers.py
Core bunker simulation logic for Days End
Handles resource consumption, health score updates, infection, desertion, and wipe checks.
"""

import random
from datetime import datetime, timedelta
from typing import Dict, Optional

from server.config import (
    BASE_WATER_L_PER_DAY,
    BASE_CALORIES_PER_DAY,
    BASE_HEAT_WOOD_KG_PER_DAY,
    HYGIENE_EXCESS_WATER_L_PER_PERSON,
    INSUFFICIENT_WATER_DRAIN,
    UNCLEAN_WATER_DRAIN,
    INSUFFICIENT_FOOD_DRAIN,
    POOR_HYGIENE_DRAIN,
    EXCESS_WATER_BONUS,
    GOOD_FOOD_BONUS,
    INFECTION_CHANCE_BASE,
    INFECTION_CHANCE_WITH_POOR_HYGIENE,
    INFECTION_DURATION_DAYS,
    INFECTION_DEBUFF_EFFECTIVENESS,
    MEDICINE_RESTORE,
    WIPE_HEALTH_THRESHOLD,
    WIPE_DAYS_BELOW,
    DESERTION_FOOD_DAYS_THRESHOLD,
    DESERTION_CHANCE_BASE,
    DESERTION_CHANCE_PER_DAY_BELOW,
)

# Mission extra consumption (per NPC per day of mission)
MISSION_EXTRA = {
    'light': {'calories': 400, 'water': 0.5},
    'moderate': {'calories': 800, 'water': 1.0},
    'heavy': {'calories': 1200, 'water': 1.8},
    'technical': {'calories': 600, 'water': 0.8}
}


def calculate_daily_needs(bunker) -> Dict[str, float]:
    """
    Calculate total daily resource needs for the bunker.
    Includes base per-person + mission extras.
    """
    total_occupants = bunker.player_count + bunker.npcs
    
    base_needs = {
        'water_l': BASE_WATER_L_PER_DAY * total_occupants,
        'calories': BASE_CALORIES_PER_DAY * total_occupants,
        'wood_kg': BASE_HEAT_WOOD_KG_PER_DAY * total_occupants
    }
    
    # Add mission extras
    for mission_type, count in bunker.mission_assignments.items():
        extra = MISSION_EXTRA.get(mission_type, {'calories': 0, 'water': 0})
        base_needs['calories'] += extra['calories'] * count
        base_needs['water_l'] += extra['water'] * count
    
    return base_needs


def calculate_days_of_supply(bunker) -> Dict[str, float]:
    """
    Calculate how many days of each resource remain.
    Returns infinity if infinite supply (e.g., no consumption).
    """
    needs = calculate_daily_needs(bunker)
    
    return {
        'water': bunker.water_l / needs['water_l'] if needs['water_l'] > 0 else float('inf'),
        'calories': bunker.calories / needs['calories'] if needs['calories'] > 0 else float('inf'),
        'wood': bunker.wood_kg / needs['wood_kg'] if needs['wood_kg'] > 0 else float('inf')
    }


def update_bunker_resources(bunker, days_passed: float):
    """
    Consume resources over time (real days).
    Clamps to zero, does not handle health yet.
    """
    needs = calculate_daily_needs(bunker)
    
    bunker.water_l -= needs['water_l'] * days_passed
    bunker.calories -= needs['calories'] * days_passed
    bunker.wood_kg -= needs['wood_kg'] * days_passed
    
    bunker.water_l = max(0, bunker.water_l)
    bunker.calories = max(0, bunker.calories)
    bunker.wood_kg = max(0, bunker.wood_kg)


def update_bunker_health(bunker, days_passed: float):
    """
    Update health score based on water, food, hygiene, and infection.
    Applies daily drain/bonuses and wipe check.
    """
    supply_days = calculate_days_of_supply(bunker)
    daily_drain = 0.0
    
    # Water & Hygiene
    excess_water_per_person = (
        (bunker.water_l - (BASE_WATER_L_PER_DAY * bunker.total_occupants))
        / bunker.total_occupants if bunker.total_occupants > 0 else 0
    )
    
    if supply_days['water'] >= 1.0:
        if excess_water_per_person >= HYGIENE_EXCESS_WATER_L_PER_PERSON:
            daily_drain += EXCESS_WATER_BONUS      # Good hygiene
        else:
            daily_drain -= POOR_HYGIENE_DRAIN      # Mild hygiene debuff
    else:
        daily_drain -= INSUFFICIENT_WATER_DRAIN    # Severe water shortage
    
    # Food
    if supply_days['calories'] >= 1.0:
        daily_drain += GOOD_FOOD_BONUS
    else:
        daily_drain -= INSUFFICIENT_FOOD_DRAIN
    
    # Apply drain
    bunker.health_score += daily_drain * days_passed
    bunker.health_score = max(0, min(100, bunker.health_score))
    
    # Infection risk
    if (excess_water_per_person < HYGIENE_EXCESS_WATER_L_PER_PERSON or
        bunker.water_quality < 0.8):
        infection_chance = INFECTION_CHANCE_WITH_POOR_HYGIENE if excess_water_per_person < HYGIENE_EXCESS_WATER_L_PER_PERSON else INFECTION_CHANCE_BASE
        if random.random() < infection_chance * days_passed:
            bunker.infection_days_left = random.randint(3, 7)
    
    # Lethal drain if critically low
    if supply_days['water'] < 0.7:
        bunker.health_score -= 5 * days_passed
    if supply_days['calories'] < 0.6:
        bunker.health_score -= 3 * days_passed
    
    bunker.health_score = max(0, bunker.health_score)
    
    # Wipe check
    if bunker.health_score < WIPE_HEALTH_THRESHOLD:
        bunker.days_below_wipe += days_passed
        if bunker.days_below_wipe >= WIPE_DAYS_BELOW:
            trigger_bunker_wipe(bunker)
    else:
        bunker.days_below_wipe = 0


def trigger_bunker_wipe(bunker):
    """
    Execute bunker wipe: reset resources, lose NPCs, set health to 0.
    (Can be extended with player death / permadeath logic)
    """
    bunker.water_l = 0
    bunker.calories = 0
    bunker.wood_kg = 0
    bunker.npcs = 0
    bunker.total_occupants = bunker.player_count
    bunker.health_score = 0
    bunker.infection_days_left = 0
    bunker.days_below_wipe = 0
    print("[BUNKER WIPE] Critical failure - bunker lost. NPCs deserted or died.")


def use_medicine_in_bunker(bunker):
    """
    Apply medicine to cure infection and restore health.
    """
    if bunker.infection_days_left > 0:
        bunker.health_score += MEDICINE_RESTORE
        bunker.health_score = min(100, bunker.health_score)
        bunker.infection_days_left = 0
        print("Medicine used - infection cured, health restored.")
    else:
        print("No active infection to treat.")


def check_npc_desertion(bunker, days_passed: float):
    """
    Check for NPC desertion due to chronic low food.
    """
    supply_days = calculate_days_of_supply(bunker)
    if supply_days['calories'] < DESERTION_FOOD_DAYS_THRESHOLD and bunker.npcs > 0:
        days_below = DESERTION_FOOD_DAYS_THRESHOLD - supply_days['calories']
        desertion_chance = DESERTION_CHANCE_BASE + (DESERTION_CHANCE_PER_DAY_BELOW * days_below)
        desertion_chance *= days_passed  # Scale with time
        
        if random.random() < desertion_chance:
            num_desert = max(1, random.randint(1, min(3, bunker.npcs)))
            bunker.npcs -= num_desert
            bunker.total_occupants -= num_desert
            print(f"[DESERTION] {num_desert} NPC(s) deserted due to starvation. Remaining NPCs: {bunker.npcs}")


def update_bunker(bunker, days_passed: float = 1.0):
    """
    Full daily/periodic update: resources → desertion → health → wipe check.
    Call this when advancing real time (offline progress, daily tick, etc.).
    """
    update_bunker_resources(bunker, days_passed)
    check_npc_desertion(bunker, days_passed)
    update_bunker_health(bunker, days_passed)


def bunker_status_report(bunker) -> Dict:
    """
    Generate a full status summary for UI or logging.
    """
    supply = calculate_days_of_supply(bunker)
    return {
        "occupants": bunker.total_occupants,
        "players": bunker.player_count,
        "npcs": bunker.npcs,
        "water_l": round(bunker.water_l, 1),
        "calories": round(bunker.calories, 0),
        "wood_kg": round(bunker.wood_kg, 1),
        "health_score": round(bunker.health_score, 1),
        "infection_days_left": round(bunker.infection_days_left, 1),
        "days_below_wipe_threshold": round(bunker.days_below_wipe, 1),
        "days_of_water": round(supply['water'], 1) if supply['water'] != float('inf') else "∞",
        "days_of_calories": round(supply['calories'], 1) if supply['calories'] != float('inf') else "∞",
        "days_of_wood": round(supply['wood'], 1) if supply['wood'] != float('inf') else "∞",
        "mission_assignments": bunker.mission_assignments
    }


# =============================================================================
# Quick Test / Demo
# =============================================================================

if __name__ == "__main__":
    print("=== Bunker Logic Test ===\n")
    
    # Create a stub bunker instance (you'll replace this with real model later)
    class StubBunker:
        def __init__(self):
            self.player_count = 1
            self.npcs = 3
            self.total_occupants = 4
            self.water_l = 50.0
            self.calories = 25000.0
            self.wood_kg = 60.0
            self.health_score = 100.0
            self.infection_days_left = 0.0
            self.water_quality = 1.0
            self.days_below_wipe = 0.0
            self.mission_assignments = {'light': 1}  # 1 NPC on light mission

    bunker = StubBunker()
    
    print("Initial status:")
    print(bunker_status_report(bunker))
    
    print("\nSimulating 5 real days offline...")
    update_bunker(bunker, days_passed=5.0)
    
    print("\nAfter 5 days:")
    print(bunker_status_report(bunker))
    
    if bunker.infection_days_left > 0:
        print("\nUsing medicine:")
        use_medicine_in_bunker(bunker)
        print(bunker_status_report(bunker))