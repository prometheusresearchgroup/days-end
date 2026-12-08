from dataclasses import dataclass, field
from typing import Dict

@dataclass
class Alliance:
    actual_members: int = 5
    freeloaders: int = 0
    grace_days_remaining: int = 0

    def __post_init__(self):
        self.actual_members = max(2, min(self.actual_members, 15))

    @property
    def effective_size(self) -> int:
        if self.actual_members == 5 and self.freeloaders > 0:
            return 11 + (self.freeloaders - 1)
        return self.actual_members + self.freeloaders

    @property
    def research_production_bonus(self) -> float:
        if 5 <= self.actual_members <= 10 and not (self.actual_members == 5 and self.freeloaders > 0):
            return 0.50
        return 0.0

    @property
    def food_water_drain_mult(self) -> float:
        over = max(0, self.effective_size - 10)
        return 1.0 + (0.20 * over)

    @property
    def resource_depletion_mult(self) -> float:
        over = max(0, self.effective_size - 10)
        return 1.0 + (0.30 * over)

    @property
    def research_speed_penalty(self) -> float:
        over = max(0, self.effective_size - 10)
        return 0.15 * over

    def trigger_freeloader_label(self, count: int):
        self.freeloaders = max(0, count)
        self.grace_days_remaining = 7

    def advance_day(self):
        if self.grace_days_remaining > 0:
            self.grace_days_remaining -= 1

    def status_report(self) -> Dict:
        return {
            'effective_size': self.effective_size,
            'research_production_bonus_percent': self.research_production_bonus * 100,
            'food_water_drain_mult': self.food_water_drain_mult,
            'resource_depletion_mult': self.resource_depletion_mult,
            'research_speed_penalty_percent': self.research_speed_penalty * 100,
            'grace_days_remaining': self.grace_days_remaining,
            'adjusted_research_days': round(30 / (1 + self.research_production_bonus) * (1 + self.research_speed_penalty), 1)
        }