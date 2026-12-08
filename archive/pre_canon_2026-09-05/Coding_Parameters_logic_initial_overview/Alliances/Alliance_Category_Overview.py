"""
Days End - Alliance Size and Freeloader Penalty Calculator
This script models alliance size bonuses and penalties, including the freeloader phantom member rule with a 1-week grace period.
- Fixed +50% research/production bonus for actual members 5–10.
- Freeloader = +1 phantom to Effective Size after grace (visible and automatic labeling).
- Special rule: At actual size 5, any freeloader revokes bonus and sets Effective Size to 11+.
- Penalties uncapped and multiplicative for Effective Size >10.
- Modular design: Classes/functions for easy reference in future scripts (e.g., bonuses, unlocking tiers).
- Freeloader labeling formula placeholder (exact criteria to be decided; triggers grace period).

Use this as a foundation; import into other scripts for alliance simulations.
"""

from typing import Dict

class Alliance:
    def __init__(self, actual_members: int = 5):
        self.actual_members = max(2, min(actual_members, 15))  # Min 2 founders, cap 15 for practicality
        self.freeloaders = 0  # Set via set_freeloaders after grace
        self.grace_days_remaining = 0  # Starts at 7 when labeling triggered

    def trigger_freeloader_label(self, potential_freeloaders: int):
        """Trigger labeling for potential freeloaders (automatic formula check). Starts grace period."""
        # Placeholder for labeling formula (exact criteria TBD)
        # Example: if value_score < min_threshold or inactivity > 7 days:
        self.freeloaders = potential_freeloaders
        self.grace_days_remaining = 7  # 1-week grace
        print(f"Freeloader labeling triggered for {potential_freeloaders} members. Grace period: 7 days remaining.")

    def advance_day(self):
        """Simulate a real-world day passing (for grace period countdown)."""
        if self.grace_days_remaining > 0:
            self.grace_days_remaining -= 1
            if self.grace_days_remaining == 0:
                print("Grace period ended. Penalties now active.")

    @property
    def effective_size(self) -> int:
        """Calculate Effective Size for penalties (after grace)."""
        if self.grace_days_remaining > 0:
            return self.actual_members  # No phantom during grace
        if self.actual_members == 5 and self.freeloaders > 0:
            # Special rule: Jump to 11+ for 5-member with freeloaders
            return 11 + (self.freeloaders - 1)
        else:
            # Normal: Add freeloaders
            return self.actual_members + self.freeloaders

    @property
    def research_production_bonus(self) -> float:
        """Fixed +50% bonus only for actual 5-10 (revoked if 5 + freeloaders after grace)."""
        if self.grace_days_remaining > 0:
            return 0.50 if 5 <= self.actual_members <= 10 else 0.0  # Normal during grace
        if 5 <= self.actual_members <= 10:
            if self.actual_members == 5 and self.freeloaders > 0:
                return 0.0  # Revoked for 5 + freeloaders
            return 0.50
        return 0.0

    @property
    def food_water_drain_multiplier(self) -> float:
        """+0.2x per extra beyond 10 Effective Size."""
        if self.grace_days_remaining > 0:
            return 1.0
        extra = max(0, self.effective_size - 10)
        return 1.0 + 0.2 * extra

    @property
    def resource_depletion_multiplier(self) -> float:
        """+0.3x per extra beyond 10 Effective Size."""
        if self.grace_days_remaining > 0:
            return 1.0
        extra = max(0, self.effective_size - 10)
        return 1.0 + 0.3 * extra

    @property
    def research_speed_penalty(self) -> float:
        """-15% per extra beyond 10 Effective Size (cumulative)."""
        if self.grace_days_remaining > 0:
            return 0.0
        extra = max(0, self.effective_size - 10)
        return -0.15 * extra

    def status_report(self) -> Dict[str, float]:
        """Return current alliance status (post-grace penalties applied)."""
        return {
            "actual_members": self.actual_members,
            "freeloaders": self.freeloaders,
            "grace_days_remaining": self.grace_days_remaining,
            "effective_size": self.effective_size,
            "research_production_bonus_percent": self.research_production_bonus * 100,
            "food_water_drain_mult": self.food_water_drain_multiplier,
            "resource_depletion_mult": self.resource_depletion_multiplier,
            "research_speed_penalty_percent": self.research_speed_penalty * 100,
            "adjusted_research_days": round(30 / (1 + self.research_production_bonus) * (1 + self.research_speed_penalty), 1)  # Base 30 days sync
        }


# =============================================================================
# Example Usage & Testing
# =============================================================================

if __name__ == "__main__":
    print("=== Alliance Freeloader Penalty Simulation Examples ===\n")

    # Test cases: (actual_members, freeloaders, days_advanced for grace simulation)
    test_cases = [
        (5, 0, 0),   # Optimal small, no grace needed
        (5, 1, 6),   # 5 + 1, during grace (day 6 < 7: no penalty)
        (5, 1, 8),   # 5 + 1, post-grace (day 8 > 7: bonus revoked + 11 penalties)
        (5, 2, 8),   # 5 + 2, post-grace (effective 12)
        (6, 1, 8),   # 6 + 1, post-grace (effective 11)
        (7, 2, 8),   # 7 + 2, post-grace (effective 12)
        (10, 0, 0),  # Peak optimal
        (10, 1, 8),  # 10 + 1, post-grace (effective 11)
        (10, 3, 8),  # 10 + 3, post-grace (effective 13)
        (15, 0, 0),  # Already oversized
        (15, 2, 8),  # 15 + 2, post-grace (effective 17)
    ]

    for actual, freeloaders, days in test_cases:
        alliance = Alliance(actual_members=actual)
        alliance.trigger_freeloader_label(freeloaders)  # Starts grace
        alliance.advance_day(days)  # Simulate days passing
        
        status = alliance.status_report()

        print(f"Actual: {actual} | Freeloaders: {freeloaders} | Grace Left: {status['grace_days_remaining']} | Effective: {status['effective_size']}")
        print(f"  Bonus: {status['research_production_bonus_percent']:.0f}%")
        print(f"  Food/Water Drain: {status['food_water_drain_mult']:.2f}x")
        print(f"  Resource Depletion: {status['resource_depletion_mult']:.2f}x")
        print(f"  Research Penalty: {status['research_speed_penalty_percent']:.0f}%")
        print(f"  Adjusted Research Days (base 30): {status['adjusted_research_days']}")
        print("-" * 60)
```<|control12|>```python
"""
Days End - Alliance Size and Freeloader Penalty Calculator
This script models alliance size bonuses and penalties, including the freeloader phantom member rule with a 1-week grace period.
- Fixed +50% research/production bonus for actual members 5–10.
- Freeloader = +1 phantom to Effective Size after grace (visible and automatic labeling).
- Special rule: At actual size 5, any freeloader revokes bonus and sets Effective Size to 11+.
- Penalties uncapped and multiplicative for Effective Size >10.
- Modular design: Classes/functions for easy reference in future scripts (e.g., bonuses, unlocking tiers).
- Freeloader labeling formula placeholder (exact criteria to be decided; triggers grace period).

Use this as a foundation; import into other scripts for alliance simulations.
"""

from typing import Dict

class Alliance:
    def __init__(self, actual_members: int = 5):
        self.actual_members = max(2, min(actual_members, 15))  # Min 2 founders, cap 15 for practicality
        self.freeloaders = 0  # Set via set_freeloaders after grace
        self.grace_days_remaining = 0  # Starts at 7 when labeling triggered

    def trigger_freeloader_label(self, potential_freeloaders: int):
        """Trigger labeling for potential freeloaders (automatic formula check). Starts grace period."""
        # Placeholder for labeling formula (exact criteria TBD)
        # Example: if value_score < min_threshold or inactivity > 7 days:
        self.freeloaders = potential_freeloaders
        self.grace_days_remaining = 7  # 1-week grace
        print(f"Freeloader labeling triggered for {potential_freeloaders} members. Grace period: 7 days remaining.")

    def advance_day(self):
        """Simulate a real-world day passing (for grace period countdown)."""
        if self.grace_days_remaining > 0:
            self.grace_days_remaining -= 1
            if self.grace_days_remaining == 0:
                print("Grace period ended. Penalties now active.")

    @property
    def effective_size(self) -> int:
        """Calculate Effective Size for penalties (after grace)."""
        if self.grace_days_remaining > 0:
            return self.actual_members  # No phantom during grace
        if self.actual_members == 5 and self.freeloaders > 0:
            # Special rule: Jump to 11+ for 5-member with freeloaders
            return 11 + (self.freeloaders - 1)
        else:
            # Normal: Add freeloaders
            return self.actual_members + self.freeloaders

    @property
    def research_production_bonus(self) -> float:
        """Fixed +50% bonus only for actual 5-10 (revoked if 5 + freeloaders after grace)."""
        if self.grace_days_remaining > 0:
            return 0.50 if 5 <= self.actual_members <= 10 else 0.0  # Normal during grace
        if 5 <= self.actual_members <= 10:
            if self.actual_members == 5 and self.freeloaders > 0:
                return 0.0  # Revoked for 5 + freeloaders
            return 0.50
        return 0.0

    @property
    def food_water_drain_multiplier(self) -> float:
        """+0.2x per extra beyond 10 Effective Size."""
        if self.grace_days_remaining > 0:
            return 1.0
        extra = max(0, self.effective_size - 10)
        return 1.0 + 0.2 * extra

    @property
    def resource_depletion_multiplier(self) -> float:
        """+0.3x per extra beyond 10 Effective Size."""
        if self.grace_days_remaining > 0:
            return 1.0
        extra = max(0, self.effective_size - 10)
        return 1.0 + 0.3 * extra

    @property
    def research_speed_penalty(self) -> float:
        """-15% per extra beyond 10 Effective Size (cumulative)."""
        if self.grace_days_remaining > 0:
            return 0.0
        extra = max(0, self.effective_size - 10)
        return -0.15 * extra

    def status_report(self) -> Dict[str, float]:
        """Return current alliance status (post-grace penalties applied)."""
        return {
            "actual_members": self.actual_members,
            "freeloaders": self.freeloaders,
            "grace_days_remaining": self.grace_days_remaining,
            "effective_size": self.effective_size,
            "research_production_bonus_percent": self.research_production_bonus * 100,
            "food_water_drain_mult": self.food_water_drain_multiplier,
            "resource_depletion_mult": self.resource_depletion_multiplier,
            "research_speed_penalty_percent": self.research_speed_penalty * 100,
            "adjusted_research_days": round(30 / (1 + self.research_production_bonus) * (1 + self.research_speed_penalty), 1)  # Base 30 days sync
        }


# =============================================================================
# Example Usage & Testing
# =============================================================================

if __name__ == "__main__":
    print("=== Alliance Size & Freeloader Penalty Simulation Examples ===\n")

    # Test cases: (actual_members, freeloaders, days_advanced for grace simulation)
    test_cases = [
        (5, 0, 0),   # Optimal small, no grace needed
        (5, 1, 6),   # 5 + 1, during grace (day 6 < 7: no penalty)
        (5, 1, 8),   # 5 + 1, post-grace (day 8 > 7: bonus revoked + 11 penalties)
        (5, 2, 8),   # 5 + 2, post-grace (effective 12)
        (6, 1, 8),   # 6 + 1, post-grace (effective 11)
        (7, 2, 8),   # 7 + 2, post-grace (effective 12)
        (10, 0, 0),  # Peak optimal
        (10, 1, 8),  # 10 + 1, post-grace (effective 11)
        (10, 3, 8),  # 10 + 3, post-grace (effective 13)
        (15, 0, 0),  # Already oversized
        (15, 2, 8),  # 15 + 2, post-grace (effective 17)
    ]

    for actual, freeloaders, days in test_cases:
        alliance = Alliance(actual_members=actual)
        alliance.trigger_freeloader_label(freeloaders)  # Starts grace
        for _ in range(days):
            alliance.advance_day()  # Simulate days passing
        
        status = alliance.status_report()

        print(f"Actual: {actual} | Freeloaders: {freeloaders} | Grace Left: {status['grace_days_remaining']} | Effective: {status['effective_size']}")
        print(f"  Bonus: {status['research_production_bonus_percent']:.0f}%")
        print(f"  Food/Water Drain: {status['food_water_drain_mult']:.2f}x")
        print(f"  Resource Depletion: {status['resource_depletion_mult']:.2f}x")
        print(f"  Research Penalty: {status['research_speed_penalty_percent']:.0f}%")
        print(f"  Adjusted Research Days (base 30): {status['adjusted_research_days']}")
        print("-" * 60)