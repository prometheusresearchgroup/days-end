"""
Days End - Alliance Size & Freeloader Penalty Calculator
This script models alliance size bonuses and penalties, including the freeloader phantom member rule.
- Fixed +50% research/production bonus for actual members 5–10.
- Freeloader = +1 phantom to Effective Size after 1-week grace.
- Special rule: At actual size 5, any freeloader revokes bonus and sets Effective Size to 11+.
- Penalties are uncapped and multiplicative for sizes >10.
"""

class Alliance:
    def __init__(self, actual_members: int = 5):
        self.actual_members = max(2, actual_members)  # Minimum 2 founders
        self.freeloaders = 0  # Updated via external labeling system

    def set_freeloaders(self, count: int):
        """Set number of freeloaders (after grace period)."""
        self.freeloaders = max(0, count)

    @property
    def effective_size(self) -> int:
        """Calculate Effective Size for penalties."""
        if self.actual_members == 5 and self.freeloaders > 0:
            # Special rule: Any freeloader in a 5-member alliance forces Effective Size 11+
            return 11 + (self.freeloaders - 1)
        else:
            # Normal case: Add freeloaders to actual size
            return self.actual_members + self.freeloaders

    @property
    def research_production_bonus(self) -> float:
        """Fixed +50% bonus only when actual members are 5–10."""
        if 5 <= self.actual_members <= 10:
            # Bonus revoked if any freeloaders in a 5-member alliance
            if self.actual_members == 5 and self.freeloaders > 0:
                return 0.0
            return 0.50
        return 0.0

    @property
    def food_water_drain_multiplier(self) -> float:
        """+0.2x per extra beyond 10 Effective Size."""
        extra = max(0, self.effective_size - 10)
        return 1.0 + 0.2 * extra

    @property
    def resource_depletion_multiplier(self) -> float:
        """+0.3x per extra beyond 10 Effective Size."""
        extra = max(0, self.effective_size - 10)
        return 1.0 + 0.3 * extra

    @property
    def research_speed_penalty(self) -> float:
        """-15% per extra beyond 10 Effective Size (cumulative)."""
        extra = max(0, self.effective_size - 10)
        return -0.15 * extra

    def status_report(self) -> dict:
        """Return current alliance status."""
        return {
            "actual_members": self.actual_members,
            "freeloaders": self.freeloaders,
            "effective_size": self.effective_size,
            "research_production_bonus": f"{self.research_production_bonus * 100:.0f}%",
            "food_water_drain_mult": f"{self.food_water_drain_multiplier:.2f}x",
            "resource_depletion_mult": f"{self.resource_depletion_multiplier:.2f}x",
            "research_speed_penalty": f"{self.research_speed_penalty * 100:.0f}%",
            "research_days_adjusted": round(30 / (1 + self.research_production_bonus) * (1 + self.research_speed_penalty), 1)
        }


# =============================================================================
# Example Usage & Testing
# =============================================================================

if __name__ == "__main__":
    print("=== Alliance Size & Freeloader Penalty Examples ===\n")

    # Test cases
    test_cases = [
        (5, 0),   # Optimal small
        (5, 1),   # 5 + 1 freeloader (bonus revoked + 11 penalties)
        (5, 2),   # 5 + 2 freeloaders
        (6, 1),   # 6 + 1 freeloader (normal phantom)
        (10, 0),  # Peak optimal
        (10, 1),  # 10 + 1 freeloader
        (10, 3),  # 10 + 3 freeloaders
        (15, 0),  # Already oversized
        (15, 2),  # 15 + 2 freeloaders
    ]

    for actual, freeloaders in test_cases:
        alliance = Alliance(actual_members=actual)
        alliance.set_freeloaders(freeloaders)
        status = alliance.status_report()

        print(f"Actual: {actual} | Freeloaders: {freeloaders} | Effective: {status['effective_size']}")
        print(f"  Bonus: {status['research_production_bonus']}")
        print(f"  Food/Water Drain: {status['food_water_drain_mult']}")
        print(f"  Resource Depletion: {status['resource_depletion_mult']}")
        print(f"  Research Penalty: {status['research_speed_penalty']}")
        print(f"  Adjusted Research Days (base 30): {status['research_days_adjusted']}")
        print("-" * 60)