import math

# Constants and Base Values for Generational Iterations
# Integrated with server logic concepts from previous parameters script.
# This script focuses on generational thresholds, time acceleration, and progression simulation.
# It can be used as a reference for game engine build, with variables extendable.

# Time Acceleration Ratio
# Ideal: 1 real day = 25 in-game days (compresses 75 real years into ~3 server years)
REAL_TO_INGAME_DAY_RATIO = 25

# Days in a real month/year (approximations for simulation)
DAYS_IN_REAL_MONTH = 30
DAYS_IN_REAL_YEAR = 365

# Derived in-game time constants
DAYS_IN_INGAME_MONTH = DAYS_IN_REAL_MONTH * REAL_TO_INGAME_DAY_RATIO
DAYS_IN_INGAME_YEAR = DAYS_IN_REAL_YEAR * REAL_TO_INGAME_DAY_RATIO

# Generational Thresholds
# Based on cumulative gen creep (from previous script's calculate_gen_advance).
# Each gen represents a lifecycle iteration, grounded in biology:
# - Gen 1-2: Initial/epigenetic shifts (1-3 gens real basis)
# - Gen 3-4: Trait/morphological changes (13-50 gens)
# - Gen 5-6+: Full adaptation (50-200 gens compressed)
# Thresholds scaled for multi-year server life (1-3 real years to full genesis if unbalanced).

GENERATIONAL_THRESHOLDS = [
    {"gen": 1, "creep_min": 0.0, "creep_max": 1.0, "months_min": 1, "months_max": 5,
     "changes": "Translucent skin, light weakness, basic humanoid.",
     "narrative": "Initial takeover; 99% infected.",
     "real_basis": "Baseline infection; nematode hijack (2-3 mo maturation)."},
    {"gen": 2, "creep_min": 1.0, "creep_max": 2.0, "months_min": 5, "months_max": 9,
     "changes": "Shed host shell; spikes/spitters, faster.",
     "narrative": "Hives form; abductions rise.",
     "real_basis": "1st rewrite; epigenetic shifts in 1-3 gens."},
    {"gen": 3, "creep_min": 2.0, "creep_max": 3.0, "months_min": 9, "months_max": 14,
     "changes": "Chameleon, wall-climb; fungi hybrids.",
     "narrative": "Aggression surges; adaptations to UV.",
     "real_basis": "Trait changes in 13-50 gens (e.g., songless crickets)."},
    {"gen": 4, "creep_min": 3.0, "creep_max": 4.0, "months_min": 14, "months_max": 18,
     "changes": "Sonar jamming, regen boost; hive networks.",
     "narrative": "Human mods needed; ethical conflicts.",
     "real_basis": "50-100 gens for morphology (e.g., lizard limbs)."},
    {"gen": 5, "creep_min": 4.0, "creep_max": 5.0, "months_min": 18, "months_max": 23,
     "changes": "Projectile evos, IR countermeasures.",
     "narrative": "Equilibrium teeters; comet echoes.",
     "real_basis": "100-200 gens for full adaptation."},
    {"gen": 6, "creep_min": 5.0, "creep_max": float('inf'), "months_min": 23, "months_max": float('inf'),
     "changes": "Independent, non-human; planet seeding.",
     "narrative": "Overrun risk peaks.",
     "real_basis": "Compressed extreme evo (millennia in nature, labs in gens)."}
]

# Biological Assumptions for Realism
# Per-generation cycle: ~1 year real (9 mo gestation + 3-6 mo maturity, accelerated by parasites)
# Total gens to true form: 6-8 (compressed from 50-100 real gens)
REAL_GEN_CYCLE_YEARS = 1  # Real-world years per generation cycle
COMPRESSED_GENS_TO_TRUE_FORM = 6  # In-game compression of 50-100 real gens

# Functions for Generational Logic
# These integrate with previous script (e.g., use gen_advance from params script).

def real_to_ingame_days(real_days: int) -> int:
    """
    Convert real-world days to in-game days based on ratio.
    :param real_days: Real-world days.
    :return: In-game days.
    """
    return real_days * REAL_TO_INGAME_DAY_RATIO

def ingame_to_real_days(ingame_days: int) -> int:
    """
    Convert in-game days to real-world days.
    :param ingame_days: In-game days.
    :return: Real-world days.
    """
    return math.ceil(ingame_days / REAL_TO_INGAME_DAY_RATIO)

def estimate_real_years_to_true_form() -> float:
    """
    Estimate real-world years to full genesis based on biological cycles.
    :return: Estimated years.
    """
    # Midpoint of 50-100 gens * cycle years
    avg_gens = 75
    return avg_gens * REAL_GEN_CYCLE_YEARS

def estimate_server_years_to_true_form() -> float:
    """
    Estimate server (real) years to full genesis with compression and ratio.
    :return: Estimated server years.
    """
    real_years = estimate_real_years_to_true_form()
    ingame_days = real_years * DAYS_IN_REAL_YEAR
    server_days = ingame_to_real_days(ingame_days)
    return server_days / DAYS_IN_REAL_YEAR

def get_current_generation(cumulative_creep: float) -> dict:
    """
    Determine current alien generation based on cumulative creep.
    :param cumulative_creep: Total gen creep accumulated.
    :return: Dictionary of the matching generation details.
    """
    for gen_data in GENERATIONAL_THRESHOLDS:
        if gen_data["creep_min"] <= cumulative_creep < gen_data["creep_max"]:
            return gen_data
    # Default to highest if exceeded
    return GENERATIONAL_THRESHOLDS[-1]

def simulate_monthly_creep(months_elapsed: int, base_creep_per_month: float = 0.22,
                           monthly_progress: float = 0.92, capture_ratio: float = 5.6,
                           has: float = 54.8) -> float:
    """
    Simulate cumulative gen creep over months (integrates with previous calculate_gen_advance logic).
    Assumes base_creep_per_month from params script; can link directly.
    :param months_elapsed: Total months since server start.
    :param base_creep_per_month: Base creep rate.
    :param monthly_progress: Example monthly progress (0-1).
    :param capture_ratio: Example capture ratio.
    :param has: Example HAS.
    :return: Cumulative creep after months.
    """
    cumulative_creep = 0.0
    for month in range(1, months_elapsed + 1):
        # Placeholder for full integration; use calculate_gen_advance from params script
        creep_delta = base_creep_per_month
        if monthly_progress < 0.75:  # PROGRESS_PENALTY_THRESHOLD
            creep_delta *= 1.5  # GEN_CREEP_PROG_PENALTY_MULT
        if capture_ratio < 2.0:  # RATIO_PENALTY_THRESHOLD
            creep_delta *= 1.25  # GEN_CREEP_RATIO_PENALTY_MULT
        extinction_bias = 0.03 * (has / 55)  # EXTINCTION_BIAS_FACTOR / HAS_MAX_ADVANTAGE
        creep_delta += extinction_bias
        cumulative_creep += creep_delta
    return cumulative_creep

def get_generation_by_month(months_elapsed: int) -> dict:
    """
    Estimate generation by real server months (using typical creep).
    :param months_elapsed: Real server months.
    :return: Generation details.
    """
    cumulative_creep = simulate_monthly_creep(months_elapsed)
    return get_current_generation(cumulative_creep)

# Example Usage (for testing/reference)
if __name__ == "__main__":
    # Sample simulation
    months = 12  # Example: 1 real server year
    cumulative_creep = simulate_monthly_creep(months)
    current_gen = get_current_generation(cumulative_creep)
    
    print(f"After {months} real months:")
    print(f"Cumulative Creep: {cumulative_creep:.2f}")
    print(f"Current Generation: {current_gen['gen']}")
    print(f"Changes: {current_gen['changes']}")
    print(f"Narrative: {current_gen['narrative']}")
    print(f"Real Basis: {current_gen['real_basis']}")
    
    # Time compression examples
    real_years_to_genesis = estimate_real_years_to_true_form()
    server_years_to_genesis = estimate_server_years_to_true_form()
    print(f"\nEstimated Real-World Years to True Form: {real_years_to_genesis}")
    print(f"Estimated Server (Real) Years to True Form: {server_years_to_genesis:.2f}")
    
    # Convert example times
    real_days = 365  # 1 real year
    ingame_days = real_to_ingame_days(real_days)
    print(f"{real_days} real days = {ingame_days} in-game days")