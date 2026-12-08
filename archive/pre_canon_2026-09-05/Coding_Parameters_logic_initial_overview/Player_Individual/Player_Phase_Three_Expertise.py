import math
import random

# =============================================================================
# Constants for Phase Three Simulation
# =============================================================================

# Time and activity assumptions (increased for mid-game progression)
HOURS_PER_DAY = 1.4  # Average daily playtime (normal activity rate)
TURNS_PER_HOUR = 22  # Approximate turns per hour of play
PHASE_MAX_DAYS = 180  # Max Phase 3 duration (6 months)

# Risk parameters (further increased for precarious phase)
BASE_RISK_PER_HOUR = 0.0012  # Combined base risk (alien, starvation, PvP, other)
RISK_MITIGATION_PER_PERCENT = 0.00005  # Expertise reduces risk

# Expertise parameters (strong diminishing returns, cap for long survivors)
EXPERTISE_K_FACTOR_PHASE3 = 0.04  # Even slower tuning for double sqrt curve
NEW_PLAYER_START_EXPERTISE = 49.0  # Base % for players starting in Phase Three
EXPERTISE_CAP_PERCENT = 300.0     # Max global expertise for capped veterans
PER_SKILL_MULTIPLIER_CAP = 4      # Max daily multiplier per skill
PER_SKILL_MULTIPLIER_PER_USE = 1  # +1x per successful use

# Legendary item bonus for capped players
CAPPED_LEGENDARY_BONUS = 2.0      # 2x multiplier on legendary drop rates

# Item rarity base rates (per successful activity; harder mid-game)
RARITY_BASE_RATES = {
    'common': 0.85,
    'uncommon': 0.18,
    'rare': 0.05,
    'epic': 0.010,
    'legendary': 0.0015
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
BASE_TURNS_PER_ACTIVITY = 5  # Base turns needed (harder activities in Phase Three)
MIN_TURNS_PER_ACTIVITY = 1  # Floor for speed
EFFICIENCY_CAP = 7.0  # Max effectiveness multiplier (slight increase)

# Manufacturing outcome base rates (always common unless expertise applied)
MANUFACTURING_BASE_RATES = {
    'common': 1.0,     # Guaranteed base
    'uncommon': 0.0,
    'rare': 0.0,
    'epic': 0.0,
    'legendary': 0.0
}

# Manufacturing boost factors (expertise impacts higher qualities more)
MANUFACTURING_BOOST_FACTORS = {
    'common': 0.0,     # No boost needed
    'uncommon': 0.4,
    'rare': 0.8,
    'epic': 1.2,
    'legendary': 1.6
}

# Persistence tech carryover (variable % based on tech quality; randomized in sim)
PERSISTENCE_TECH_DISCOVERED = True  # Assume discovered for sim; toggle as needed
CARRYOVER_PERCENT_MIN = 10.0       # Min % carryover
CARRYOVER_PERCENT_MAX = 50.0       # Max % carryover (varies by tech quality)

# =============================================================================
# Functions
# =============================================================================

def calculate_global_expertise(hours_survived: float) -> float:
    """Global expertise bonus with strong diminishing returns (double sqrt curve)."""
    return min(EXPERTISE_CAP_PERCENT, math.sqrt(math.sqrt(hours_survived)) * EXPERTISE_K_FACTOR_PHASE3 * 100)


def calculate_total_effectiveness(global_expertise: float, per_skill_multiplier: float) -> float:
    """Total effectiveness for speed/efficiency."""
    return min(EFFICIENCY_CAP, 1 + (global_expertise / 100)) * per_skill_multiplier


def adjust_drop_rate(base_rate: float, effectiveness: float, rarity_factor: float, is_capped: bool = False) -> float:
    """Adjusted drop rate with expertise boost (additive, capped)."""
    boost = (effectiveness / 100) * rarity_factor
    adjusted = min(base_rate + boost, base_rate + 0.5)  # Cap +50% to base
    if is_capped and rarity_factor == RARITY_BOOST_FACTORS['legendary']:
        adjusted *= CAPPED_LEGENDARY_BONUS
    return min(1.0, adjusted)


def simulate_activity_success(effectiveness: float) -> bool:
    """Determine if an activity succeeds (scaled by effectiveness)."""
    base_success = 0.60  # Lower base than earlier phases
    adjusted_success = min(1.0, base_success + (effectiveness - 100) / 200)
    return random.random() < adjusted_success


def simulate_item_drops(effectiveness: float, is_capped: bool) -> Dict[str, bool]:
    """Simulate drops for all rarities."""
    drops = {}
    for rarity, base_rate in RARITY_BASE_RATES.items():
        factor = RARITY_BOOST_FACTORS[rarity]
        adjusted_rate = adjust_drop_rate(base_rate, effectiveness, factor, is_capped)
        drops[rarity] = random.random() < adjusted_rate
    return drops


def simulate_manufacturing_outcome(effectiveness: float) -> str:
    """Simulate manufacturing rarity outcome (starts common, expertise boosts higher)."""
    outcomes = list(MANUFACTURING_BASE_RATES.keys())
    probs = []
    for rarity in outcomes:
        base = MANUFACTURING_BASE_RATES[rarity]
        factor = MANUFACTURING_BOOST_FACTORS[rarity]
        adjusted = base + (effectiveness / 100) * factor
        probs.append(adjusted)
    
    # Normalize probabilities
    total_prob = sum(probs)
    if total_prob == 0:
        return 'common'  # Fallback
    probs = [p / total_prob for p in probs]
    
    return random.choices(outcomes, probs)[0]


def simulate_player_lifespan(
    carryover_expertise: float = 0.0,  # From Phase Two (if survived)
    is_new_player: bool = False        # Starts at 49% if True
) -> Dict:
    """Simulate a single player's Phase 3 experience."""
    hours_survived = 0.0
    daily_multiplier = 1.0  # Starts at 1x, increases with uses
    skill_uses_today = 0
    day = 0
    
    # Apply starting expertise
    if is_new_player:
        global_expertise = NEW_PLAYER_START_EXPERTISE
    else:
        global_expertise = carryover_expertise
    
    # Track if capped
    is_capped = global_expertise >= EXPERTISE_CAP_PERCENT
    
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
            
            # Update global expertise (adds to starting/carryover)
            current_global = calculate_global_expertise(hours_survived) + global_expertise
            is_capped = current_global >= EXPERTISE_CAP_PERCENT
            
            # Total effectiveness
            effectiveness = calculate_total_effectiveness(current_global, daily_multiplier)
            
            # Simulate activity (e.g., raid/collaborate/manufacture)
            if simulate_activity_success(effectiveness):
                skill_uses_today += 1
                if skill_uses_today <= PER_SKILL_MULTIPLIER_CAP:
                    daily_multiplier += PER_SKILL_MULTIPLIER_PER_USE
                
                # Item drops and manufacturing
                drops = simulate_item_drops(effectiveness, is_capped)
                manufacturing_rarity = simulate_manufacturing_outcome(effectiveness)
            
            # Hourly death check
            risk = max(BASE_RISK_PER_HOUR - (current_global * RISK_MITIGATION_PER_PERCENT), 0.0001)
            if random.random() < risk:
                # Simulate persistence tech carryover if discovered
                if PERSISTENCE_TECH_DISCOVERED:
                    carryover = random.uniform(CARRYOVER_PERCENT_MIN, CARRYOVER_PERCENT_MAX) / 100 * current_global
                else:
                    carryover = 0.0
                
                return {
                    'hours_survived': hours_survived,
                    'days_survived': day,
                    'final_global_expertise': current_global,
                    'final_effectiveness': effectiveness,
                    'phase_completion_percent': min(100, (day / PHASE_MAX_DAYS) * 100),
                    'carryover_after_death': carryover,
                    'is_capped': is_capped
                }
    
    # Survived full phase
    return {
        'hours_survived': hours_survived,
        'days_survived': day,
        'final_global_expertise': calculate_global_expertise(hours_survived) + global_expertise,
        'final_effectiveness': calculate_total_effectiveness(
            calculate_global_expertise(hours_survived) + global_expertise, daily_multiplier
        ),
        'phase_completion_percent': 100,
        'carryover_after_death': 0.0,  # No death
        'is_capped': is_capped
    }


def run_monte_carlo(num_players: int = 1000, carryover: float = 42.1, new_player_ratio: float = 0.5) -> Dict:
    """Run simulation for cohort of players (mix of carryover and new)."""
    lifespans = []
    completions = 0
    total_expertise = 0
    total_effectiveness = 0
    capped_count = 0
    total_carryover = 0
    
    for _ in range(num_players):
        is_new = random.random() < new_player_ratio
        result = simulate_player_lifespan(carryover_expertise=carryover if not is_new else 0.0, is_new_player=is_new)
        lifespans.append(result['hours_survived'])
        if result['phase_completion_percent'] >= 80:  # "Completion" threshold
            completions += 1
        total_expertise += result['final_global_expertise']
        total_effectiveness += result['final_effectiveness']
        if result['is_capped']:
            capped_count += 1
        total_carryover += result['carryover_after_death']
    
    avg_lifespan = sum(lifespans) / num_players
    completion_rate = (completions / num_players) * 100
    avg_expertise = total_expertise / num_players
    avg_effectiveness = total_effectiveness / num_players
    capped_rate = (capped_count / num_players) * 100
    avg_carryover = total_carryover / num_players
    
    return {
        'avg_lifespan_hours': round(avg_lifespan, 1),
        'avg_lifespan_days': round(avg_lifespan / 24, 1),
        'completion_rate_percent': round(completion_rate, 1),
        'avg_final_expertise_percent': round(avg_expertise, 1),
        'avg_final_effectiveness_percent': round(avg_effectiveness, 1),
        'capped_rate_percent': round(capped_rate, 1),
        'avg_carryover_after_death': round(avg_carryover, 1)
    }


# =============================================================================
# Example Usage
# =============================================================================

if __name__ == "__main__":
    # Assume 50% new players, 42.1% carryover for survivors from Phase Two
    results = run_monte_carlo(1000, carryover=42.1, new_player_ratio=0.5)
    print("Phase 3 Simulation Results (1,000 Players):")
    print(f"Average Lifespan: {results['avg_lifespan_hours']} hours (~{results['avg_lifespan_days']} days)")
    print(f"Phase Completion Rate (80%+): {results['completion_rate_percent']}%")
    print(f"Average Final Expertise: {results['avg_final_expertise_percent']}%")
    print(f"Average Final Effectiveness: {results['avg_final_effectiveness_percent']}%")
    print(f"Capped Players Rate: {results['capped_rate_percent']}%")
    print(f"Average Carryover After Death: {results['avg_carryover_after_death']}%")