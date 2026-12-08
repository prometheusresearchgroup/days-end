import math
import random

# =============================================================================
# Constants for Phase Four Simulation
# =============================================================================

# Time and activity assumptions (mid-late game)
HOURS_PER_DAY = 1.5  # Average daily playtime (normal activity rate)
TURNS_PER_HOUR = 24  # Approximate turns per hour of play
PHASE_MAX_DAYS = 180  # Max Phase 4 duration (6 months)

# Risk parameters (stable mid-game)
BASE_RISK_PER_HOUR = 0.0011  # Combined base risk
RISK_MITIGATION_PER_PERCENT = 0.00005  # Expertise reduces risk

# Expertise parameters (same as Phase Three, with lock)
EXPERTISE_K_FACTOR_PHASE4 = 0.04  # Slow tuning for double sqrt curve
NEW_PLAYER_START_EXPERTISE = 49.0  # Base % for players starting in Phase Four
EXPERTISE_CAP_PERCENT = 300.0     # Max global expertise
PER_SKILL_MULTIPLIER_CAP = 4      # Max daily multiplier per skill
PER_SKILL_MULTIPLIER_PER_USE = 1  # +1x per successful use

# Legendary item bonus for capped players
CAPPED_LEGENDARY_BONUS = 2.0      # 2x multiplier on legendary drop rates

# NPC bonus (efficiency/contribution)
NPC_EFFICIENCY_BOOST_PER_10_PERCENT = 0.5  # +0.5% NPC boost per 10% player expertise

# Item rarity base rates (per successful activity; mid-game difficulty)
RARITY_BASE_RATES = {
    'common': 0.80,
    'uncommon': 0.15,
    'rare': 0.04,
    'epic': 0.008,
    'legendary': 0.001
}

# Rarity boost factors
RARITY_BOOST_FACTORS = {
    'common': 0.2,
    'uncommon': 0.5,
    'rare': 1.0,
    'epic': 1.5,
    'legendary': 2.0
}

# Efficiency base and caps
BASE_TURNS_PER_ACTIVITY = 6  # Base turns needed (harder late-game)
MIN_TURNS_PER_ACTIVITY = 1  # Floor for speed
EFFICIENCY_CAP = 8.0  # Max effectiveness multiplier

# Manufacturing outcome base rates
MANUFACTURING_BASE_RATES = {
    'common': 1.0,
    'uncommon': 0.0,
    'rare': 0.0,
    'epic': 0.0,
    'legendary': 0.0
}

# Manufacturing boost factors
MANUFACTURING_BOOST_FACTORS = {
    'common': 0.0,
    'uncommon': 0.4,
    'rare': 0.8,
    'epic': 1.2,
    'legendary': 1.6
}

# Persistence tech carryover (from Phase Three; variable %)
PERSISTENCE_TECH_DISCOVERED = True
CARRYOVER_PERCENT_MIN = 10.0
CARRYOVER_PERCENT_MAX = 50.0

# =============================================================================
# Functions
# =============================================================================

def calculate_global_expertise(hours_survived: float) -> float:
    """Global expertise bonus with strong diminishing returns."""
    return min(EXPERTISE_CAP_PERCENT, math.sqrt(math.sqrt(hours_survived)) * EXPERTISE_K_FACTOR_PHASE4 * 100)


def calculate_total_effectiveness(global_expertise: float, per_skill_multiplier: float) -> float:
    """Total effectiveness for speed/efficiency."""
    return min(EFFICIENCY_CAP, 1 + (global_expertise / 100)) * per_skill_multiplier


def adjust_drop_rate(base_rate: float, effectiveness: float, rarity_factor: float, is_capped: bool = False) -> float:
    """Adjusted drop rate with expertise boost."""
    boost = (effectiveness / 100) * rarity_factor
    adjusted = min(base_rate + boost, base_rate + 0.5)
    if is_capped and rarity_factor == RARITY_BOOST_FACTORS['legendary']:
        adjusted *= CAPPED_LEGENDARY_BONUS
    return min(1.0, adjusted)


def simulate_activity_success(effectiveness: float) -> bool:
    """Determine if an activity succeeds."""
    base_success = 0.55  # Lower base for late-game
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
    """Simulate manufacturing rarity outcome."""
    outcomes = list(MANUFACTURING_BASE_RATES.keys())
    probs = []
    for rarity in outcomes:
        base = MANUFACTURING_BASE_RATES[rarity]
        factor = MANUFACTURING_BOOST_FACTORS[rarity]
        adjusted = base + (effectiveness / 100) * factor
        probs.append(adjusted)
    
    total_prob = sum(probs)
    if total_prob == 0:
        return 'common'
    probs = [p / total_prob for p in probs]
    
    return random.choices(outcomes, probs)[0]


def calculate_npc_efficiency_boost(global_expertise: float) -> float:
    """NPC efficiency/contribution boost."""
    return (global_expertise / 10) * NPC_EFFICIENCY_BOOST_PER_10_PERCENT


def simulate_player_lifespan(
    carryover_expertise: float = 0.0,  # From Phase Three
    is_new_player: bool = False        # Starts at 49% if True
) -> Dict:
    """Simulate a single player's Phase 4 experience."""
    hours_survived = 0.0
    daily_multiplier = 1.0
    skill_uses_today = 0
    day = 0
    
    # Apply starting expertise
    if is_new_player:
        global_expertise = NEW_PLAYER_START_EXPERTISE
    else:
        global_expertise = carryover_expertise
    
    # Check for expertise lock (if carryover at cap from Phase Three)
    has_lock = carryover_expertise >= EXPERTISE_CAP_PERCENT
    locked_expertise = carryover_expertise if has_lock else 0.0
    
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
            
            # Update global expertise (adds to starting/carryover, or locked if applicable)
            additional_expertise = calculate_global_expertise(hours_survived)
            current_global = locked_expertise + additional_expertise if has_lock else global_expertise + additional_expertise
            is_capped = current_global >= EXPERTISE_CAP_PERCENT
            
            # Total effectiveness
            effectiveness = calculate_total_effectiveness(current_global, daily_multiplier)
            
            # Simulate activity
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
                # Persistence tech carryover if discovered
                if PERSISTENCE_TECH_DISCOVERED:
                    carryover = random.uniform(CARRYOVER_PERCENT_MIN, CARRYOVER_PERCENT_MAX) / 100 * current_global
                else:
                    carryover = 0.0
                
                # Expertise lock overrides reset if active
                if has_lock:
                    carryover = locked_expertise
                
                return {
                    'hours_survived': hours_survived,
                    'days_survived': day,
                    'final_global_expertise': current_global,
                    'final_effectiveness': effectiveness,
                    'phase_completion_percent': min(100, (day / PHASE_MAX_DAYS) * 100),
                    'carryover_after_death': carryover,
                    'is_capped': is_capped,
                    'has_lock': has_lock,
                    'npc_efficiency_boost': calculate_npc_efficiency_boost(current_global)
                }
    
    # Survived full phase
    return {
        'hours_survived': hours_survived,
        'days_survived': day,
        'final_global_expertise': locked_expertise + calculate_global_expertise(hours_survived) if has_lock else global_expertise + calculate_global_expertise(hours_survived),
        'final_effectiveness': calculate_total_effectiveness(
            locked_expertise + calculate_global_expertise(hours_survived) if has_lock else global_expertise + calculate_global_expertise(hours_survived), daily_multiplier
        ),
        'phase_completion_percent': 100,
        'carryover_after_death': 0.0,  # No death
        'is_capped': is_capped,
        'has_lock': has_lock,
        'npc_efficiency_boost': calculate_npc_efficiency_boost(
            locked_expertise + calculate_global_expertise(hours_survived) if has_lock else global_expertise + calculate_global_expertise(hours_survived)
        )
    }


def run_monte_carlo(num_players: int = 1000, carryover: float = 54.7, new_player_ratio: float = 0.5, lock_rate: float = 0.06) -> Dict:
    """Run simulation for cohort of players (mix of carryover, new, and locked)."""
    lifespans = []
    completions = 0
    total_expertise = 0
    total_effectiveness = 0
    capped_count = 0
    locked_count = 0
    total_carryover = 0
    total_npc_boost = 0
    
    for _ in range(num_players):
        is_new = random.random() < new_player_ratio
        has_lock = random.random() < lock_rate and not is_new  # Only carryover can have lock
        result = simulate_player_lifespan(carryover_expertise=carryover if not is_new else 0.0, is_new_player=is_new)
        result['has_lock'] = has_lock  # Override for sim
        lifespans.append(result['hours_survived'])
        if result['phase_completion_percent'] >= 80:
            completions += 1
        total_expertise += result['final_global_expertise']
        total_effectiveness += result['final_effectiveness']
        if result['is_capped']:
            capped_count += 1
        if result['has_lock']:
            locked_count += 1
        total_carryover += result['carryover_after_death']
        total_npc_boost += result['npc_efficiency_boost']
    
    avg_lifespan = sum(lifespans) / num_players
    completion_rate = (completions / num_players) * 100
    avg_expertise = total_expertise / num_players
    avg_effectiveness = total_effectiveness / num_players
    capped_rate = (capped_count / num_players) * 100
    locked_rate = (locked_count / num_players) * 100
    avg_carryover = total_carryover / num_players
    avg_npc_boost = total_npc_boost / num_players
    
    return {
        'avg_lifespan_hours': round(avg_lifespan, 1),
        'avg_lifespan_days': round(avg_lifespan / 24, 1),
        'completion_rate_percent': round(completion_rate, 1),
        'avg_final_expertise_percent': round(avg_expertise, 1),
        'avg_final_effectiveness_percent': round(avg_effectiveness, 1),
        'capped_rate_percent': round(capped_rate, 1),
        'locked_rate_percent': round(locked_rate, 1),
        'avg_carryover_after_death': round(avg_carryover, 1),
        'avg_npc_efficiency_boost': round(avg_npc_boost, 1)
    }


# =============================================================================
# Example Usage
# =============================================================================

if __name__ == "__main__":
    # Assume 50% new players, 54.7% carryover for survivors from Phase Three, ~6% locked
    results = run_monte_carlo(1000, carryover=54.7, new_player_ratio=0.5, lock_rate=0.06)
    print("Phase 4 Simulation Results (1,000 Players):")
    print(f"Average Lifespan: {results['avg_lifespan_hours']} hours (~{results['avg_lifespan_days']} days)")
    print(f"Phase Completion Rate (80%+): {results['completion_rate_percent']}%")
    print(f"Average Final Expertise: {results['avg_final_expertise_percent']}%")
    print(f"Average Final Effectiveness: {results['avg_final_effectiveness_percent']}%")
    print(f"Capped Players Rate: {results['capped_rate_percent']}%")
    print(f"Locked Players Rate: {results['locked_rate_percent']}%")
    print(f"Average Carryover After Death: {results['avg_carryover_after_death']}%")
    print(f"Average NPC Efficiency Boost: {results['avg_npc_efficiency_boost']}%")