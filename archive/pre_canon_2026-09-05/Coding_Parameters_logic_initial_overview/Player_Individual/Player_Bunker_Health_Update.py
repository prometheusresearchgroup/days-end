# Add to previous Bunker class

def update_health_score(self, days_passed: float):
    needs = self.total_daily_needs()
    supply_days_water = self.water_l / needs['water_l'] if needs['water_l'] > 0 else float('inf')
    supply_days_calories = self.calories / needs['calories'] if needs['calories'] > 0 else float('inf')
    
    daily_drain = 0
    
    # Water
    excess_water_per_person = (self.water_l - (BASE_WATER_L_PER_DAY * self.total_occupants)) / self.total_occupants if self.total_occupants > 0 else 0
    if supply_days_water >= 1.0:
        if excess_water_per_person >= HYGIENE_EXCESS_WATER_L_PER_PERSON:
            daily_drain += 8  # Good hygiene bonus
        else:
            daily_drain -= 5  # Mild hygiene debuff
    else:
        daily_drain -= 12  # Insufficient water
    
    # Calories
    if supply_days_calories >= 1.0:
        daily_drain += 3  # Good food bonus
    else:
        daily_drain -= 8  # Hunger debuff
    
    # Apply
    self.health_score += daily_drain * days_passed
    self.health_score = max(0, min(100, self.health_score))
    
    # Infection only if poor hygiene or unclean water
    if excess_water_per_person < HYGIENE_EXCESS_WATER_L_PER_PERSON or self.water_quality < 0.8:
        if random.random() < 0.35 * days_passed:
            self.infection_days_left = random.randint(3, 7)
    
    # No death risk if above minimums
    if supply_days_water >= 1.0 and supply_days_calories >= 1.0:
        # Safe zone: no lethal drain
        pass
    else:
        # Only apply lethal risk if chronically below
        if supply_days_water < 0.7:
            self.health_score -= 5 * days_passed  # Dehydration drain
        if supply_days_calories < 0.6:
            self.health_score -= 3 * days_passed  # Starvation drain

    # Wipe check remains (health <20 for 3+ days)