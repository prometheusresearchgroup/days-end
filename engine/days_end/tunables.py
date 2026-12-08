"""Packet-local rates. Not canon. Named piles are canon; these numbers are not."""

# Occupant-day of each named pile (water, calories, wood).
UNITS_PER_PERSON_REAL_DAY = 1.0
# First 7 real days, if the hole was left provisioned (>= 7 occupant-days).
MERCY_DRAIN = 0.1
PROVISIONED_DAYS = 7.0
# Compounding after two weeks (spoil / hygiene pressure).
COMPOUND_AFTER_DAYS = 14.0
COMPOUND_EXTRA = 0.15
# Month-scale thin ruin.
RUIN_AFTER_DAYS = 30.0
THIN_SUPPLY_DAYS = 3.0
# Session: a forage tree spends an afternoon of world time.
FORAGE_AFTERNOON_HOURS = 4.0
# Post-light glow, minutes (overview).
GLOW_MINUTES = 3.0
# Default starting piles: provisioned for casual week-1 mercy.
DEFAULT_PILE = 14.0
DEFAULT_BUNKER_NAME = "Hole-1"
