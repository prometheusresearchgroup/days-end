import math
import random

# =============================================================================
# Constants for Phase One Simulation
# =============================================================================

# Time and activity assumptions
HOURS_PER_DAY = 1.2  # Average daily playtime (normal activity rate)
TURNS_PER_HOUR = 18  # Approximate turns per hour of play
PHASE_MAX_DAYS = 180  # Max Phase 1 duration (6 months)

# Risk parameters (tuned for balance)
BASE_RISK_PER_HOUR = 0.0008  # Combined base risk (alien, starvation, PvP, other)
RISK_MITIGATION_PER_PERCENT = 0.00005  # Expertise reduces risk

# Expertise parameters (diminishing returns)
EXPERTISE_K_FACTOR = 0.1  # Tuning constant for sqrt curve
PER_SKILL_MULTIPLIER_CAP = 4  # Max daily multiplier per skill
PER_SKILL_MULTIPLIER_PER_USE = 1  # +1x per successful use

# Item rarity base rates (per successful activity)
RARITY_BASE_RATES = {
    'common': 0.95,
    'uncommon': 0.25,
    'rare': 0.08,
    'epic': 0.015,
    'legendary': 0.003
}

# Rarity boost factors (higher tiers benefit more from expertise)
RARITY_BOOST_FACTORS = {
    'common': 0.2,
    'uncommon': 0.5,
    'rare': 1.0,
    'epic': 1.5,
    'legendary': 2.0
}

# Efficiency base and caps
BASE_TURNS_PER_ACTIVITY = 3  # Base turns needed for an activity
MIN_TURNS_PER_ACTIVITY = 1  # Floor for speed
EFFICIENCY_CAP = 5.0  # Max effectiveness multiplier

# =============================================================================
# Functions
# =============================================================================

def calculate_global_expertise(hours_survived: float) -> float:
    """Global expertise bonus with diminishing returns (sqrt curve)."""
    return math.sqrt(hours_survived) * EXPERTISE_K_FACTOR * 100


def calculate_total_effectiveness(global_expertise: float, per_skill_multiplier: float) -> float:
    """Total effectiveness for speed/efficiency."""
    return max(1.0, 1 + (global_expertise / 100)) * per_skill_multiplier


def adjust_drop_rate(base_rate: float, effectiveness: float, rarity_factor: float) -> float:
    """Adjusted drop rate with expertise boost (additive, capped)."""
    boost = (effectiveness / 100) * rarity_factor
    return min(base_rate + boost, base_rate + 0.5)  # Cap +50% to base


def simulate_activity_success(effectiveness: float) -> bool:
    """Determine if an activity succeeds (scaled by effectiveness)."""
    base_success = 0.7
    adjusted_success = min(1.0, base_success + (effectiveness - 100) / 200)
    return random.random() < adjusted_success


def simulate_item_drops(effectiveness: float) -> Dict[str, bool]:
    """Simulate drops for all rarities."""
    drops = {}
    for rarity, base_rate in RARITY_BASE_RATES.items():
        factor = RARITY_BOOST_FACTORS[rarity]
        adjusted_rate = adjust_drop_rate(base_rate, effectiveness, factor)
        drops[rarity] = random.random() < adjusted_rate
    return drops


def simulate_player_lifespan() -> Dict:
    """Simulate a single player's Phase 1 experience."""
    hours_survived = 0.0
    daily_multiplier = 1.0  # Starts at 1x, increases with uses
    skill_uses_today = 0
    day = 0
    
    while hours_survived < PHASE_MAX_DAYS * 24:  # Cap at phase max
        day += 1
        daily_hours = random.normalvariate(HOURS_PER_DAY, 0.3)  # Variance
        if daily_hours <= 0:
            continue
        
        # Reset daily multiplier
        daily_multiplier = 1.0
        skill_uses_today = 0
        
        for hour in range(int(daily_hours)):
            hours_survived += 1
            
            # Global expertise
            global_expertise = calculate_global_expertise(hours_survived)
            
            # Total effectiveness
            effectiveness = calculate_total_effectiveness(global_expertise, daily_multiplier)
            
            # Simulate activity (e.g., forage/explore)
            if simulate_activity_success(effectiveness):
                skill_uses_today += 1
                if skill_uses_today <= PER_SKILL_MULTIPLIER_CAP:
                    daily_multiplier += PER_SKILL_MULTIPLIER_PER_USE
                
                # Item drops (for this activity)
                drops = simulate_item_drops(effectiveness)
            
            # Hourly death check
            risk = max(BASE_RISK_PER_HOUR - (global_expertise * RISK_MITIGATION_PER_PERCENT), 0.0001)
            if random.random() < risk:
                return {
                    'hours_survived': hours_survived,
                    'days_survived': day,
                    'final_global_expertise': global_expertise,
                    'final_effectiveness': effectiveness,
                    'phase_completion_percent': min(100, (day / PHASE_MAX_DAYS) * 100)
                }
    
    # Survived full phase
    return {
        'hours_survived': hours_survived,
        'days_survived': day,
        'final_global_expertise': calculate_global_expertise(hours_survived),
        'final_effectiveness': calculate_total_effectiveness(
            calculate_global_expertise(hours_survived), daily_multiplier
        ),
        'phase_completion_percent': 100
    }


def run_monte_carlo(num_players: int = 1000) -> Dict:
    """Run simulation for cohort of players."""
    lifespans = []
    completions = 0
    total_expertise = 0
    total_effectiveness = 0
    
    for _ in range(num_players):
        result = simulate_player_lifespan()
        lifespans.append(result['hours_survived'])
        if result['phase_completion_percent'] >= 80:  # "Completion" threshold
            completions += 1
        total_expertise += result['final_global_expertise']
        total_effectiveness += result['final_effectiveness']
    
    avg_lifespan = sum(lifespans) / num_players
    completion_rate = (completions / num_players) * 100
    avg_expertise = total_expertise / num_players
    avg_effectiveness = total_effectiveness / num_players
    
    return {
        'avg_lifespan_hours': round(avg_lifespan, 1),
        'avg_lifespan_days': round(avg_lifespan / 24, 1),
        'completion_rate_percent': round(completion_rate, 1),
        'avg_final_expertise_percent': round(avg_expertise, 1),
        'avg_final_effectiveness_percent': round(avg_effectiveness, 1)
    }


# =============================================================================
# Example Usage
# =============================================================================

if __name__ == "__main__":
    results = run_monte_carlo(1000)
    print("Phase 1 Simulation Results (1,000 Players):")
    print(f"Average Lifespan: {results['avg_lifespan_hours']} hours (~{results['avg_lifespan_days']} days)")
    print(f"Phase Completion Rate (80%+): {results['completion_rate_percent']}%")
    print(f"Average Final Expertise: {results['avg_final_expertise_percent']}%")
    print(f"Average Final Effectiveness: {results['avg_final_effectiveness_percent']}%")