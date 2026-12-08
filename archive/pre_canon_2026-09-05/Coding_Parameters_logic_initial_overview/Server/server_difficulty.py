import math

# Constants and Base Values
# These can be tuned or extended later as more variables are added to the game engine.

# Base rates and multipliers
BASE_PVE_KILLS_PER_PLAYER_PER_DAY = 1.7  # Daily PvE kills per active player
BASE_ALIEN_STUN_RATE = 0.004  # 0.4% base stun rate for aliens
ALIEN_STUN_TIER_BOOST = 0.0006  # +0.06% per tech tier for alien stun
BASE_HUMAN_STUN_RATE = 0.002  # 0.2% base stun rate for humans
HUMAN_STUN_POP_BOOST = 0.5  # Human stun boost factor for log(P)

# Tier requirements as percentages of active players (P), cumulative for tiers 1-4
TIER_PCT = [0.03, 0.08, 0.15, 0.25]  # [3%, 8%, 15%, 25%]

# Monthly growth factor for tier requirements
MONTHLY_TIER_GROWTH = 0.035  # 3.5% increase per month

# Generation creep parameters
BASE_GEN_CREEP_PER_MONTH = 0.22  # Base alien generation advance per month
GEN_CREEP_PROG_PENALTY_MULT = 1.5  # Multiplier if monthly progress <75%
GEN_CREEP_RATIO_PENALTY_MULT = 1.25  # Multiplier if capture ratio <2.0
EXTINCTION_BIAS_FACTOR = 0.03  # Bias towards extinction based on HAS

# Lag penalty
LAG_PENALTY_MULT = 3.0  # Multiplier if ratio <1.4

# Difficulty multiplier parameters
DIFF_RATIO_EXPONENT = 1.2
DIFF_GEN_EXPONENT_BASE = 1.14

# Overrun thresholds
OVERRUN_GEN_THRESHOLD = 4.5
OVERRUN_DIFF_THRESHOLD = 4.0

# Human Advantage Score (HAS) parameters
HAS_MAX_ADVANTAGE = 55  # Max sustainable human advantage on 0-100 scale
HAS_PRESSURE_DIVISOR = 5  # Divisor for Balance Pressure calculation

# Adaptation for HAS > max
HAS_ADAPT_STUN_MULT_BASE = 1.5  # Base multiplier for human stun when HAS >55
HAS_ADAPT_EXPONENT = 1.2  # Exponent for adaptation strength

# Passive human captures per month
PASSIVE_HUMAN_CAPS_FACTOR = 0.0045  # Base factor
PASSIVE_HUMAN_CAPS_GEN_EXPONENT = 0.75  # Gen scaling exponent

# PvP base captures per month
PVP_BASE_FACTOR = 0.09  # Base factor for PvP-driven human captures

# Progress threshold for penalties (as %)
PROGRESS_PENALTY_THRESHOLD = 0.75  # 75% monthly progress to avoid penalty

# Ratio thresholds
RATIO_PENALTY_THRESHOLD = 2.0  # Ratio < this triggers gen creep mult
LAG_RATIO_THRESHOLD = 1.4  # Ratio < this triggers lag penalty

# Functions for Server Logic
# These can be called in the game engine to compute real-time values.

def calculate_has(alien_captures: float, human_captures: float) -> float:
    """
    Calculate Human Advantage Score (HAS).
    :param alien_captures: Total alien captures.
    :param human_captures: Total human captures.
    :return: HAS on a 0-100 scale.
    """
    total_captures = alien_captures + human_captures
    if total_captures == 0:
        return 50.0  # Neutral start
    return 100 * (alien_captures / total_captures)

def calculate_balance_pressure(has: float) -> float:
    """
    Calculate Balance Pressure (BP) when HAS <= max advantage.
    :param has: Current Human Advantage Score.
    :return: BP value (>=0).
    """
    return max(0, (HAS_MAX_ADVANTAGE - has) / HAS_PRESSURE_DIVISOR)

def calculate_tier_requirement(tier: int, active_players: int, months_elapsed: int, bp: float) -> float:
    """
    Calculate required captures for a given tech tier, scaled by P, months, and BP.
    :param tier: Tech tier (1-4).
    :param active_players: Current active players (P).
    :param months_elapsed: Months since server start.
    :param bp: Current Balance Pressure.
    :return: Required alien captures for this tier.
    """
    if tier < 1 or tier > len(TIER_PCT):
        raise ValueError("Tier must be between 1 and 4")
    base_pct = TIER_PCT[tier - 1]
    growth_factor = 1 + (MONTHLY_TIER_GROWTH * months_elapsed)
    bp_multiplier = 1 + (0.2 * bp)
    return base_pct * active_players * growth_factor * bp_multiplier

def calculate_gen_advance(current_gen: float, monthly_progress: float, capture_ratio: float, has: float) -> float:
    """
    Calculate monthly alien generation advance (creep).
    :param current_gen: Current alien generation level.
    :param monthly_progress: Progress towards tier req (0-1).
    :param capture_ratio: Alien captures / human captures.
    :param has: Current HAS.
    :return: Delta to add to current_gen this month.
    """
    creep = BASE_GEN_CREEP_PER_MONTH
    if monthly_progress < PROGRESS_PENALTY_THRESHOLD:
        creep *= GEN_CREEP_PROG_PENALTY_MULT
    if capture_ratio < RATIO_PENALTY_THRESHOLD:
        creep *= GEN_CREEP_RATIO_PENALTY_MULT
    extinction_bias = EXTINCTION_BIAS_FACTOR * (has / HAS_MAX_ADVANTAGE)
    creep += extinction_bias
    return creep

def calculate_diff_multiplier(capture_ratio: float, current_gen: float) -> float:
    """
    Calculate difficulty multiplier.
    :param capture_ratio: Alien captures / human captures.
    :param current_gen: Current alien generation.
    :return: Diff mult (>=1).
    """
    if capture_ratio == 0:
        return 1.0
    ratio_term = (1 / capture_ratio) ** DIFF_RATIO_EXPONENT
    gen_term = DIFF_GEN_EXPONENT_BASE ** (current_gen - 1)
    return max(1, ratio_term * gen_term)

def check_lag_penalty(capture_ratio: float) -> float:
    """
    Apply lag penalty multiplier if applicable.
    :param capture_ratio: Alien captures / human captures.
    :return: Penalty multiplier (1.0 or LAG_PENALTY_MULT).
    """
    return LAG_PENALTY_MULT if capture_ratio < LAG_RATIO_THRESHOLD else 1.0

def calculate_adapted_human_stun(has: float, base_human_stun: float = BASE_HUMAN_STUN_RATE) -> float:
    """
    Adjust human stun rate if HAS exceeds max advantage.
    :param has: Current HAS.
    :param base_human_stun: Base human stun rate.
    :return: Adjusted human stun rate.
    """
    if has <= HAS_MAX_ADVANTAGE:
        return base_human_stun
    excess = (has - HAS_MAX_ADVANTAGE) / (100 - HAS_MAX_ADVANTAGE)  # Normalize to 0-1
    adapt_strength = excess ** HAS_ADAPT_EXPONENT
    return base_human_stun * (HAS_ADAPT_STUN_MULT_BASE + adapt_strength)

def calculate_passive_human_captures(active_players: int, current_gen: float) -> float:
    """
    Calculate monthly passive human captures (alien hunts).
    :param active_players: Current P.
    :param current_gen: Current alien generation.
    :return: Estimated passive human captures this month.
    """
    days_in_month = 30  # Assumption
    gen_scale = current_gen ** PASSIVE_HUMAN_CAPS_GEN_EXPONENT
    return PASSIVE_HUMAN_CAPS_FACTOR * active_players * days_in_month * gen_scale

def calculate_pvp_human_captures(active_players: int, human_stun_rate: float) -> float:
    """
    Calculate monthly PvP-driven human captures.
    :param active_players: Current P.
    :param human_stun_rate: Current human stun rate.
    :return: Estimated PvP human captures this month.
    """
    days_in_month = 30  # Assumption
    return PVP_BASE_FACTOR * active_players * days_in_month * human_stun_rate

def calculate_alien_stun_rate(tech_tier: int, active_players: int) -> float:
    """
    Calculate current alien stun rate, scaled by tier and population.
    :param tech_tier: Current tech tier.
    :param active_players: Current P.
    :return: Alien stun rate (probability).
    """
    tier_boost = ALIEN_STUN_TIER_BOOST * tech_tier
    pop_boost = math.log(active_players + 1) if active_players > 0 else 0  # Avoid log(0)
    return BASE_ALIEN_STUN_RATE + tier_boost + pop_boost

def calculate_human_stun_rate(active_players: int) -> float:
    """
    Calculate base human stun rate, scaled by population.
    :param active_players: Current P.
    :return: Human stun rate (probability).
    """
    pop_boost = HUMAN_STUN_POP_BOOST * math.log(active_players + 1) if active_players > 0 else 0
    return BASE_HUMAN_STUN_RATE + pop_boost

def check_overrun(current_gen: float, diff_mult: float) -> bool:
    """
    Check if overrun conditions are met.
    :param current_gen: Current alien generation.
    :param diff_mult: Current difficulty multiplier.
    :return: True if overrun triggered.
    """
    return current_gen >= OVERRUN_GEN_THRESHOLD or diff_mult >= OVERRUN_DIFF_THRESHOLD

# Example Usage (for testing/reference)
if __name__ == "__main__":
    # Sample values
    alien_caps = 285000
    human_caps = 235000
    active_p = 10248
    months = 10
    tier = 2
    monthly_prog = 0.92
    tech_tier = 1
    current_gen = 3.7

    has = calculate_has(alien_caps, human_caps)
    bp = calculate_balance_pressure(has)
    tier_req = calculate_tier_requirement(tier, active_p, months, bp)
    capture_ratio = alien_caps / human_caps if human_caps > 0 else 0
    gen_delta = calculate_gen_advance(current_gen, monthly_prog, capture_ratio, has)
    diff_mult = calculate_diff_multiplier(capture_ratio, current_gen)
    lag_mult = check_lag_penalty(capture_ratio)
    adapted_human_stun = calculate_adapted_human_stun(has)
    passive_human = calculate_passive_human_captures(active_p, current_gen)
    pvp_human = calculate_pvp_human_captures(active_p, adapted_human_stun)
    alien_stun = calculate_alien_stun_rate(tech_tier, active_p)
    human_stun = calculate_human_stun_rate(active_p)
    is_overrun = check_overrun(current_gen + gen_delta, diff_mult)

    print(f"HAS: {has}")
    print(f"BP: {bp}")
    print(f"Tier {tier} Req: {tier_req}")
    print(f"Gen Delta: {gen_delta}")
    print(f"Diff Mult: {diff_mult}")
    print(f"Lag Mult: {lag_mult}")
    print(f"Adapted Human Stun: {adapted_human_stun}")
    print(f"Passive Human Caps/Mo: {passive_human}")
    print(f"PvP Human Caps/Mo: {pvp_human}")
    print(f"Alien Stun Rate: {alien_stun}")
    print(f"Human Stun Rate: {human_stun}")
    print(f"Overrun: {is_overrun}")