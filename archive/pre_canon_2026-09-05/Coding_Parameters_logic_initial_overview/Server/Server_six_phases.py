import math
from dataclasses import dataclass
from typing import Dict, List, Optional

# =============================================================================
# Constants & Configuration
# =============================================================================

# Time acceleration (real day → in-game days)
REAL_TO_INGAME_DAY_RATIO = 25

# Player modeling - conservative for new indie studio (mobile survival genre)
PLAYER_MODEL = {
    "launch_peak": {"min": 5000, "max": 10000, "months": 0.5},   # First 2 weeks
    "early_decay": {"min": 2000, "max": 5000, "months": 3},     # Months 1-3
    "sustained_low": {"min": 1000, "max": 3000, "months": 6},   # Months 4-9
    "flush_zone": {"min": 0, "max": 1000, "months": float('inf')}  # After ~6-9 mo if no growth
}

# Phase configuration
PHASE_MAX_MONTHS = 6.0
BASE_PHASE_MONTHS = 2.75          # At 10k players
TARGET_P_FOR_BASE = 10000
LOW_P_THRESHOLD = 5000
LOW_P_FLUSH_MULTIPLIER = 1.8      # Creep acceleration when P < 5000

# Generational thresholds (cumulative creep)
GENERATIONAL_THRESHOLDS: List[Dict] = [
    {"gen": 1, "creep_min": 0.0, "creep_max": 1.0, "name": "Nematode Hosts"},
    {"gen": 2, "creep_min": 1.0, "creep_max": 2.0, "name": "Rebirth"},
    {"gen": 3, "creep_min": 2.0, "creep_max": 3.0, "name": "Gen 3 - Chameleon Climbers"},
    {"gen": 4, "creep_min": 3.0, "creep_max": 4.0, "name": "Gen 4 - Sonar Networks"},
    {"gen": 5, "creep_min": 4.0, "creep_max": 5.0, "name": "Gen 5 - Evolved Projectiles"},
    {"gen": 6, "creep_min": 5.0, "creep_max": float('inf'), "name": "True Form"}
]

# Creep parameters
BASE_CREEP_PER_MONTH = 0.22
GEN_CREEP_PROG_PENALTY_MULT = 1.5
GEN_CREEP_RATIO_PENALTY_MULT = 1.25
EXTINCTION_BIAS_FACTOR = 0.03
HAS_MAX_ADVANTAGE = 55.0

# =============================================================================
# Core Functions
# =============================================================================

def get_phase_duration(active_players: float, phase_number: int = 1) -> float:
    """
    Calculate real-server months for a phase.
    Inverse scale to active players + max rollout cap.
    Low-P (<5000) adds flush acceleration via creep (handled in gen advance).
    """
    if active_players <= 0:
        return PHASE_MAX_MONTHS
    
    # Base scaling
    scale_factor = TARGET_P_FOR_BASE / max(active_players, 1)
    duration = BASE_PHASE_MONTHS * scale_factor
    
    # Apply max rollout cap
    duration = min(PHASE_MAX_MONTHS, duration)
    
    return duration


def estimate_server_months_to_phase(phase_number: int, avg_p: float) -> float:
    """
    Cumulative real months to reach the start of a given phase.
    """
    if phase_number < 1:
        return 0.0
    
    total_months = 0.0
    for p in range(1, phase_number + 1):
        total_months += get_phase_duration(avg_p, p)
    return total_months


def get_current_generation(cumulative_creep: float) -> Dict:
    """Find current alien generation based on cumulative creep."""
    for gen_data in GENERATIONAL_THRESHOLDS:
        if gen_data["creep_min"] <= cumulative_creep < gen_data["creep_max"]:
            return gen_data
    return GENERATIONAL_THRESHOLDS[-1]


def calculate_creep_delta(
    monthly_progress: float = 0.92,
    capture_ratio: float = 5.6,
    has: float = 54.8,
    active_players: float = 10000.0
) -> float:
    """Monthly gen creep with low-P flush acceleration."""
    creep = BASE_CREEP_PER_MONTH
    
    # Progress and ratio penalties
    if monthly_progress < 0.75:
        creep *= GEN_CREEP_PROG_PENALTY_MULT
    if capture_ratio < 2.0:
        creep *= GEN_CREEP_RATIO_PENALTY_MULT
    
    # Extinction bias
    extinction_bias = EXTINCTION_BIAS_FACTOR * (has / HAS_MAX_ADVANTAGE)
    creep += extinction_bias
    
    # Low-P flush acceleration
    if active_players < LOW_P_THRESHOLD:
        creep *= LOW_P_FLUSH_MULTIPLIER
    
    return creep


def simulate_server_lifetime(
    initial_p: float = 8000.0,
    months_to_simulate: int = 36,
    p_decay_rate: float = 0.12  # ~12% monthly decay after launch peak
) -> List[Dict]:
    """
    Simple simulation of server progression over months.
    Returns list of monthly snapshots.
    """
    results = []
    current_p = initial_p
    cumulative_creep = 0.0
    current_month = 0
    
    while current_month < months_to_simulate:
        current_month += 1
        
        # Decay player count (simplified exponential decay)
        if current_month > 1:
            current_p *= (1 - p_decay_rate)
            current_p = max(current_p, 500)  # Floor to avoid zero
        
        # Creep this month
        creep_delta = calculate_creep_delta(
            active_players=current_p,
            monthly_progress=0.92,          # Placeholder - tune later
            capture_ratio=5.6,
            has=54.8
        )
        cumulative_creep += creep_delta
        
        gen_info = get_current_generation(cumulative_creep)
        phase_approx = min(6, math.floor(cumulative_creep) + 1)
        
        results.append({
            "month": current_month,
            "active_players": round(current_p),
            "cumulative_creep": round(cumulative_creep, 2),
            "generation": gen_info["gen"],
            "gen_name": gen_info["name"],
            "phase_approx": phase_approx,
            "creep_this_month": round(creep_delta, 3)
        })
        
        # Early stop on overrun (example condition)
        if gen_info["gen"] >= 6 and cumulative_creep >= 6.0:
            print(f"Overrun triggered at month {current_month}")
            break
    
    return results


# =============================================================================
# Example Usage / Testing
# =============================================================================

if __name__ == "__main__":
    print("Single-server progression simulation (conservative decay)")
    print(f"Time ratio: 1 real day = {REAL_TO_INGAME_DAY_RATIO} in-game days\n")
    
    sim_results = simulate_server_lifetime(
        initial_p=8000.0,          # Conservative launch peak
        months_to_simulate=36,
        p_decay_rate=0.12          # ~12% monthly decay
    )
    
    # Print key milestones
    print("Month | Players | Creep | Gen | Phase Approx")
    print("-" * 50)
    for entry in sim_results[::3]:  # Every 3 months for readability
        print(f"{entry['month']:5} | {entry['active_players']:7} | "
              f"{entry['cumulative_creep']:5.2f} | {entry['generation']} | "
              f"Phase {entry['phase_approx']}")
    
    final = sim_results[-1]
    print(f"\nFinal state at month {final['month']}: "
          f"Gen {final['generation']} ({final['gen_name']}), "
          f"~{final['active_players']} active players")