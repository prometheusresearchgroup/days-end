"""
market_capture_targets.py
Reference sheet for conservative min-max player estimates per country in Days End
Used for business planning, market share tracking, and comparing against actual users.
Estimates are for 2025-2026 launch period (indie P2E survival mobile game).
"""

from typing import Dict, Tuple, Optional

# Country → (min_players, max_players) conservative estimates
# Based on mobile gamer base × 0.01–0.05% capture × crypto/P2E multiplier
MARKET_TARGETS: Dict[str, Tuple[int, int]] = {
    "USA":          (24000, 48000),     # High spending, NFT interest
    "Russia":       (6000, 18000),
    "China":        (32000, 65000),     # Massive base, restricted crypto
    "Brazil":       (20000, 50000),     # Strong P2E, 21% crypto
    "Iran":         (4000, 12000),
    "Israel":       (1000, 2000),
    "Nigeria":      (12000, 20000),     # High P2E, 19% crypto
    "Japan":        (15000, 30000),     # High mobile revenue
    "Thailand":     (8000, 16000),      # 17.5% crypto, high sessions
    "Greece":       (600, 1200),
    "Italy":        (3000, 6000),
    "France":       (3500, 7000),
    "Spain":        (2500, 5000),
    "England":      (4000, 12000),
    "Argentina":    (4000, 8000),       # 17.6% crypto (inflation)
    "Vietnam":      (18000, 30000),     # Top APAC P2E, 21% crypto
    "Philippines":  (15000, 25000),     # Axie hub, 22% crypto
    "Mexico":       (8000, 24000),
    "Egypt":        (14000, 28000),     # MENA leader
    "Morocco":      (2000, 4000),
    "Algeria":      (1500, 3000),
    "Lebanon":      (150, 450),         # Diaspora-driven
    "Saudi Arabia": (5000, 10000),      # Vision 2030, high revenue
}

# Total projected range across all countries
TOTAL_MIN = sum(min_val for min_val, max_val in MARKET_TARGETS.values())
TOTAL_MAX = sum(max_val for min_val, max_val in MARKET_TARGETS.values())

print(f"Global estimated players (conservative): {TOTAL_MIN:,} – {TOTAL_MAX:,}")

def compare_actual_users(country: str, actual_users: int) -> Dict[str, any]:
    """
    Compare actual users in a country against target min-max.
    
    Args:
        country (str): Country name (must match MARKET_TARGETS keys)
        actual_users (int): Current number of active/registered users
        
    Returns:
        Dict with comparison metrics
    """
    if country not in MARKET_TARGETS:
        return {"error": f"Country '{country}' not found in targets"}
    
    min_target, max_target = MARKET_TARGETS[country]
    
    capture_low = (actual_users / min_target * 100) if min_target > 0 else 0
    capture_high = (actual_users / max_target * 100) if max_target > 0 else 0
    
    status = "Below target" if actual_users < min_target else \
             "On target" if min_target <= actual_users <= max_target else \
             "Exceeding target"
    
    return {
        "country": country,
        "actual_users": actual_users,
        "target_min": min_target,
        "target_max": max_target,
        "capture_vs_min": round(capture_low, 2),
        "capture_vs_max": round(capture_high, 2),
        "status": status,
        "gap_to_min": max(0, min_target - actual_users),
        "gap_to_max": max(0, max_target - actual_users)
    }

# Example usage / testing
if __name__ == "__main__":
    print("\n=== Market Capture Comparison Examples ===\n")
    
    # Example: Early launch data
    print(compare_actual_users("Philippines", 12000))
    print(compare_actual_users("USA", 35000))
    print(compare_actual_users("Vietnam", 8000))
    print(compare_actual_users("Saudi Arabia", 3000))
    
    # Total global summary
    print(f"\nTotal target range across all countries: {TOTAL_MIN:,} – {TOTAL_MAX:,}")