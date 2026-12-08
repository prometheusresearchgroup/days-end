import random
from datetime import datetime, timedelta

# =============================================================================
# Bunker Resource & Health Constants (Phase One)
# =============================================================================

# Per person per real-world day
BASE_WATER_L_PER_DAY = 2.2
BASE_CALORIES_PER_DAY = 1300
BASE_HEAT_WOOD_KG_PER_DAY = 3.0

# Hygiene excess water minimum
HYGIENE_EXCESS_WATER_L_PER_PERSON = 2.5  # For washing to prevent infections

# Health drain factors (per day)
INSUFFICIENT_WATER_DRAIN = -10
UNCLEAN_WATER_DRAIN = -15
INSUFFICIENT_FOOD_DRAIN = -10
POOR_HYGIENE_DRAIN = -12

# Positive modifiers
EXCESS_WATER_BONUS = 8  # Good hygiene
GOOD_FOOD_BONUS = 3      # Balanced intake

# Infection risk
INFECTION_CHANCE_BASE = 0.35
INFECTION_CHANCE_WITH_POOR_HYGIENE = 0.45
INFECTION_DURATION_DAYS = random.randint(3, 7)
INFECTION_DEBUFF_EFFECTIVENESS = -30  # % debuff

# Medicine/plant cure
MEDICINE_RESTORE = 40

# Bunker wipe threshold
WIPE_HEALTH_THRESHOLD = 20
WIPE_DAYS_BELOW = 3

# =============================================================================
# Bunker State Class (Extended with Health Score)
# =============================================================================

class Bunker:
    def __init__(self, player_count=1, npcs=0):
        self.player_count = player_count
        self.npcs = npcs
        self.total_occupants = player_count + npcs
        
        # Stockpiles (example starting)
        self.water_l = 50.0
        self.calories = 25000.0
        self.wood_kg = 60.0
        
        # Health score
        self.health_score = 100.0
        self.days_below_wipe = 0
        self.infection_days_left = 0
        
        # Water quality (0-1, 1=clean)
        self.water_quality = 1.0  # Assume clean at start
        
        # Last update time
        self.last_update = datetime.utcnow()

    def total_daily_needs(self):
        """Calculate baseline consumption per real day."""
        return {
            'water_l': BASE_WATER_L_PER_DAY * self.total_occupants,
            'calories': BASE_CALORIES_PER_DAY * self.total_occupants,
            'wood_kg': BASE_HEAT_WOOD_KG_PER_DAY * self.total_occupants
        }

    def update_health_score(self, days_passed: float):
        """Update health score based on resources and hygiene."""
        needs = self.total_daily_needs()
        supply_days = self.water_l / needs['water_l'] if needs['water_l'] > 0 else float('inf')
        food_days = self.calories / needs['calories'] if needs['calories'] > 0 else float('inf')
        
        daily_drain = 0
        
        # Water risks
        if supply_days < 1.0:
            daily_drain += INSUFFICIENT_WATER_DRAIN
        if self.water_quality < 0.8:  # Unclean
            daily_drain += UNCLEAN_WATER_DRAIN
        
        # Food risks
        if food_days < 1.0:
            daily_drain += INSUFFICIENT_FOOD_DRAIN
        
        # Hygiene risks
        excess_water_per_person = (self.water_l - (BASE_WATER_L_PER_DAY * self.total_occupants)) / self.total_occupants if self.total_occupants > 0 else 0
        if excess_water_per_person < HYGIENE_EXCESS_WATER_L_PER_PERSON:
            daily_drain += POOR_HYGIENE_DRAIN
        else:
            daily_drain += EXCESS_WATER_BONUS  # Hygiene bonus
        
        # Food quality bonus (assume good for sim)
        daily_drain += GOOD_FOOD_BONUS
        
        # Apply drain
        self.health_score += daily_drain * days_passed
        self.health_score = max(0, min(100, self.health_score))
        
        # Infection check
        infection_chance = INFECTION_CHANCE_BASE
        if excess_water_per_person < HYGIENE_EXCESS_WATER_L_PER_PERSON:
            infection_chance = INFECTION_CHANCE_WITH_POOR_HYGIENE
        if random.random() < infection_chance * days_passed:
            self.infection_days_left = random.randint(3, 7)
        
        # Infection debuff if active
        if self.infection_days_left > 0:
            self.health_score += INFECTION_DEBUFF_EFFECTIVENESS * days_passed / self.infection_days_left
            self.infection_days_left -= days_passed
        
        # Wipe check
        if self.health_score < WIPE_HEALTH_THRESHOLD:
            self.days_below_wipe += days_passed
            if self.days_below_wipe >= WIPE_DAYS_BELOW:
                print("Bunker wipe triggered: Health too low for too long.")
        else:
            self.days_below_wipe = 0

    def use_medicine(self):
        """Resolve infection with medicine/plants."""
        if self.infection_days_left > 0:
            self.health_score += MEDICINE_RESTORE
            self.infection_days_left = 0
            print("Infection cured with medicine/plants.")

    def update(self, days_passed: float):
        """Advance bunker state by real days."""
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
        
        # Update health score (including hygiene/infection risks)
        self.update_health_score(days_passed)

    def status_report(self):
        """Current state summary."""
        needs = self.total_daily_needs()
        return {
            'occupants': self.total_occupants,
            'water_l': round(self.water_l, 1),
            'calories': round(self.calories, 0),
            'wood_kg': round(self.wood_kg, 1),
            'health_score': round(self.health_score, 1),
            'infection_days_left': round(self.infection_days_left, 1),
            'days_to_wipe': self.days_below_wipe,
            'daily_needs': needs
        }


# =============================================================================
# Example Simulation: Offline for N days
# =============================================================================

def simulate_offline_scenario(days_offline=10):
    bunker = Bunker(player_count=1, npcs=3)  # Example with 3 NPCs
    
    print("Starting bunker state:")
    print(bunker.status_report())
    print()
    
    bunker.update(days_offline)
    
    print(f"After {days_offline} real days offline:")
    print(bunker.status_report())
    
    # Example medicine use if infected
    if bunker.infection_days_left > 0:
        bunker.use_medicine()
        print("\nAfter using medicine:")
        print(bunker.status_report())
    
    return bunker


# Run example
if __name__ == "__main__":
    simulate_offline_scenario(days_offline=8)