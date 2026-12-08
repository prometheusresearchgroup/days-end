"""
server/models/hunting_rifles.py
Full hunting rifles database for Days End (~50 entries)
Covers popular bolt-action, lever-action, and semi-auto rifles for big game/varmint hunting.
Realistic calibers, capacities, origins, and notes from hunting standards.
Phase One: Scavenge from sporting goods/cabins; ammo scarce. Later: Long-range alien threats.
"""

from dataclasses import dataclass
from enum import Enum
from typing import List, Optional

# =============================================================================
# Shared Enums
# =============================================================================

class Country(Enum):
    USA = "USA"
    GERMANY = "Germany"
    AUSTRIA = "Austria"
    SWEDEN = "Sweden"
    FINLAND = "Finland"
    RUSSIA = "Russia"
    CZECH = "Czech Republic"
    BELGIUM = "Belgium"
    UNITED_KINGDOM = "United Kingdom"
    CANADA = "Canada"
    AUSTRALIA = "Australia"
    NEW_ZEALAND = "New Zealand"
    SOUTH_AFRICA = "South Africa"
    JAPAN = "Japan"
    BRAZIL = "Brazil"
    ARGENTINA = "Argentina"
    NORWAY = "Norway"
    DENMARK = "Denmark"
    ITALY = "Italy"
    SPAIN = "Spain"
    FRANCE = "France"

# =============================================================================
# Hunting Rifle Item Class
# =============================================================================

@dataclass
class HuntingRifleItem:
    name: str
    caliber: str
    magazine_capacity: int          # Or tube for lever-actions
    origin: Country
    common_use: str
    effective_range: str
    notes: str
    attachments_compatible: Optional[List[str]] = None  # e.g., ["scope", "bipod"]

# =============================================================================
# Full Hunting Rifles List (~50 entries)
# =============================================================================

HUNTING_RIFLES = [
    # USA - Bolt-Action
    HuntingRifleItem(
        name="Remington Model 700",
        caliber=".308 Winchester",
        magazine_capacity=4,
        origin=Country.USA,
        common_use="Deer/Elk hunting",
        effective_range="800m+",
        notes="Most popular bolt-action; legendary accuracy"
    ),
    HuntingRifleItem(
        name="Remington 700 ADL",
        caliber=".30-06 Springfield",
        magazine_capacity=4,
        origin=Country.USA,
        common_use="Big game",
        effective_range="800m",
        notes="Budget version of Model 700"
    ),
    HuntingRifleItem(
        name="Ruger American",
        caliber=".308 Winchester",
        magazine_capacity=4,
        origin=Country.USA,
        common_use="General hunting",
        effective_range="700m",
        notes="Affordable, adjustable stock"
    ),
    HuntingRifleItem(
        name="Savage Axis",
        caliber=".308 Winchester",
        magazine_capacity=4,
        origin=Country.USA,
        common_use="Entry-level hunting",
        effective_range="600m",
        notes="Very budget-friendly, AccuTrigger"
    ),
    HuntingRifleItem(
        name="Winchester Model 70",
        caliber=".270 Winchester",
        magazine_capacity=5,
        origin=Country.USA,
        common_use="Classic big game",
        effective_range="800m",
        notes="Pre-64 action; legendary controlled feed"
    ),
    HuntingRifleItem(
        name="Tikka T3x",
        caliber=".308 Winchester",
        magazine_capacity=3,
        origin=Country.FINLAND,
        common_use="Precision hunting",
        effective_range="900m",
        notes="Smooth action, sub-MOA guarantee"
    ),
    HuntingRifleItem(
        name="Weatherby Vanguard",
        caliber=".300 Win Mag",
        magazine_capacity=3,
        origin=Country.USA,
        common_use="Long-range big game",
        effective_range="1000m+",
        notes="High-velocity Weatherby calibers"
    ),
    HuntingRifleItem(
        name="Howa 1500",
        caliber=".308 Winchester",
        magazine_capacity=5,
        origin=Country.JAPAN,
        common_use="General hunting",
        effective_range="800m",
        notes="Reliable, often rebranded"
    ),
    HuntingRifleItem(
        name="Browning X-Bolt",
        caliber=".30-06 Springfield",
        magazine_capacity=4,
        origin=Country.BELGIUM,
        common_use="Premium hunting",
        effective_range="800m",
        notes="Feather trigger, rotary magazine"
    ),
    HuntingRifleItem(
        name="Savage 110",
        caliber=".300 Win Mag",
        magazine_capacity=4,
        origin=Country.USA,
        common_use="Long-range",
        effective_range="900m",
        notes="AccuStock, adjustable"
    ),

    # Lever-Action (USA classics)
    HuntingRifleItem(
        name="Marlin 336",
        caliber=".30-30 Winchester",
        magazine_capacity=6,  # Tube
        origin=Country.USA,
        common_use="Deer hunting",
        effective_range="200m",
        notes="Classic lever; brush gun"
    ),
    HuntingRifleItem(
        name="Winchester 1894",
        caliber=".30-30 Winchester",
        magazine_capacity=6,
        origin=Country.USA,
        common_use="Traditional hunting",
        effective_range="200m",
        notes="Iconic lever-action"
    ),
    HuntingRifleItem(
        name="Henry Big Boy",
        caliber=".44 Magnum",
        magazine_capacity=10,
        origin=Country.USA,
        common_use="Medium game",
        effective_range="150m",
        notes="Brass receiver, smooth action"
    ),
    HuntingRifleItem(
        name="Marlin 1895",
        caliber=".45-70 Government",
        magazine_capacity=4,
        origin=Country.USA,
        common_use="Big game",
        effective_range="300m",
        notes="Powerful lever for bear/moose"
    ),

    # Semi-Auto Hunting
    HuntingRifleItem(
        name="Ruger Mini-14",
        caliber="5.56x45mm NATO",
        magazine_capacity=20,
        origin=Country.USA,
        common_use="Varmint/small game",
        effective_range="400m",
        notes="Lightweight semi-auto"
    ),
    HuntingRifleItem(
        name="Browning BAR",
        caliber=".308 Winchester",
        magazine_capacity=4,
        origin=Country.BELGIUM,
        common_use="Big game",
        effective_range="500m",
        notes="Gas-operated semi-auto"
    ),
    HuntingRifleItem(
        name="Benelli R1",
        caliber=".30-06 Springfield",
        magazine_capacity=4,
        origin=Country.ITALY,
        common_use="Premium semi-auto",
        effective_range="600m",
        notes="Auto-regulating gas"
    ),

    # Europe / Other
    HuntingRifleItem(
        name="Sako 85",
        caliber=".308 Winchester",
        magazine_capacity=5,
        origin=Country.FINLAND,
        common_use="Precision hunting",
        effective_range="900m",
        notes="High-end bolt-action"
    ),
    HuntingRifleItem(
        name="Blaser R8",
        caliber=".300 Win Mag",
        magazine_capacity=4,
        origin=Country.GERMANY,
        common_use="Modular luxury",
        effective_range="1000m+",
        notes="Straight-pull bolt"
    ),
    HuntingRifleItem(
        name="Mauser M18",
        caliber=".308 Winchester",
        magazine_capacity=5,
        origin=Country.GERMANY,
        common_use="Affordable German",
        effective_range="800m",
        notes="Modern Mauser"
    ),
    HuntingRifleItem(
        name="CZ 557",
        caliber=".30-06 Springfield",
        magazine_capacity=5,
        origin=Country.CZECH,
        common_use="European hunting",
        effective_range="800m",
        notes="Controlled round feed"
    ),
    HuntingRifleItem(
        name="Steyr Mannlicher Pro Hunter",
        caliber=".308 Winchester",
        magazine_capacity=4,
        origin=Country.AUSTRIA,
        common_use="Premium bolt",
        effective_range="800m",
        notes="Synthetic stock"
    ),
    HuntingRifleItem(
        name="Tikka T3x Lite",
        caliber=".270 Winchester",
        magazine_capacity=3,
        origin=Country.FINLAND,
        common_use="Lightweight hunting",
        effective_range="800m",
        notes="Sub-MOA accuracy"
    ),
    HuntingRifleItem(
        name="Weatherby Mark V",
        caliber=".300 Weatherby Mag",
        magazine_capacity=3,
        origin=Country.USA,
        common_use="Extreme long-range",
        effective_range="1200m+",
        notes="High-velocity Weatherby"
    ),
    HuntingRifleItem(
        name="Christensen Arms Ridgeline",
        caliber=".308 Winchester",
        magazine_capacity=4,
        origin=Country.USA,
        common_use="Carbon fiber lightweight",
        effective_range="900m",
        notes="Carbon-wrapped barrel"
    ),
    HuntingRifleItem(
        name="Bergara B-14",
        caliber=".308 Winchester",
        magazine_capacity=4,
        origin=Country.SPAIN,
        common_use="Precision hunting",
        effective_range="900m",
        notes="Barreled action excellence"
    ),
    HuntingRifleItem(
        name="Savage 110 Tactical",
        caliber=".308 Winchester",
        magazine_capacity=10,
        origin=Country.USA,
        common_use="Tactical hunting",
        effective_range="800m",
        notes="Detachable box mag"
    ),
    HuntingRifleItem(
        name="Ruger Precision Rifle",
        caliber="6.5 Creedmoor",
        magazine_capacity=10,
        origin=Country.USA,
        common_use="Long-range precision",
        effective_range="1000m+",
        notes="Chassis rifle for hunting"
    ),
    HuntingRifleItem(
        name="Howa Mini Action",
        caliber=".223 Remington",
        magazine_capacity=5,
        origin=Country.JAPAN,
        common_use="Varmint/small game",
        effective_range="400m",
        notes="Compact action"
    ),
    HuntingRifleItem(
        name="Browning X-Bolt Pro",
        caliber=".300 Win Mag",
        magazine_capacity=3,
        origin=Country.BELGIUM,
        common_use="Premium lightweight",
        effective_range="900m",
        notes="Carbon fiber stock"
    ),
    HuntingRifleItem(
        name="Sako 85 Carbonlight",
        caliber=".308 Winchester",
        magazine_capacity=5,
        origin=Country.FINLAND,
        common_use="Ultralight hunting",
        effective_range="800m",
        notes="Carbon stock"
    ),
    HuntingRifleItem(
        name="Mossberg Patriot",
        caliber=".308 Winchester",
        magazine_capacity=5,
        origin=Country.USA,
        common_use="Budget hunting",
        effective_range="700m",
        notes="Adjustable trigger"
    ),
    HuntingRifleItem(
        name="Cooper Model 22",
        caliber=".22-250 Remington",
        magazine_capacity=3,
        origin=Country.USA,
        common_use="Varmint",
        effective_range="500m",
        notes="Custom-grade accuracy"
    ),
    HuntingRifleItem(
        name="Kimber Hunter",
        caliber=".308 Winchester",
        magazine_capacity=5,
        origin=Country.USA,
        common_use="Premium bolt",
        effective_range="800m",
        notes="Mauser-style action"
    ),
    HuntingRifleItem(
        name="Nosler M21",
        caliber=".300 Win Mag",
        magazine_capacity=3,
        origin=Country.USA,
        common_use="High-end hunting",
        effective_range="1000m",
        notes="Controlled-round feed"
    ),
    HuntingRifleItem(
        name="Seekins Havak PH2",
        caliber="6.5 Creedmoor",
        magazine_capacity=5,
        origin=Country.USA,
        common_use="Precision hunting",
        effective_range="1000m+",
        notes="Carbon fiber, sub-MOA"
    ),
    HuntingRifleItem(
        name="Proof Research Elevation",
        caliber=".308 Winchester",
        magazine_capacity=5,
        origin=Country.USA,
        common_use="Carbon-wrapped",
        effective_range="900m",
        notes="Lightweight precision"
    ),
    HuntingRifleItem(
        name="Christensen Arms Ridgeline FFT",
        caliber="6.5 PRC",
        magazine_capacity=4,
        origin=Country.USA,
        common_use="Ultralight",
        effective_range="900m",
        notes="Flash forged technology"
    ),
    HuntingRifleItem(
        name="Sauer 100",
        caliber=".308 Winchester",
        magazine_capacity=5,
        origin=Country.GERMANY,
        common_use="German quality",
        effective_range="800m",
        notes="Affordable Sauer"
    ),
    HuntingRifleItem(
        name="Merkel Helix",
        caliber=".30-06 Springfield",
        magazine_capacity=3,
        origin=Country.GERMANY,
        common_use="Straight-pull",
        effective_range="800m",
        notes="Fast straight-pull action"
    ),
    HuntingRifleItem(
        name="Franchi Momentum",
        caliber=".308 Winchester",
        magazine_capacity=4,
        origin=Country.ITALY,
        common_use="Italian hunting",
        effective_range="800m",
        notes="Benelli subsidiary"
    ),
    HuntingRifleItem(
        name="Beretta BRX1",
        caliber=".308 Winchester",
        magazine_capacity=5,
        origin=Country.ITALY,
        common_use="Straight-pull modern",
        effective_range="800m",
        notes="Innovative design"
    ),
    HuntingRifleItem(
        name="CZ 600 Trail",
        caliber=".308 Winchester",
        magazine_capacity=5,
        origin=Country.CZECH,
        common_use="Tactical hunting",
        effective_range="800m",
        notes="Suppressor-ready"
    ),
    HuntingRifleItem(
        name="Ruger American Gen II",
        caliber="6.5 Creedmoor",
        magazine_capacity=4,
        origin=Country.USA,
        common_use="Updated budget",
        effective_range="900m",
        notes="Improved trigger"
    ),
]

# =============================================================================
# Quick Validation / Summary
# =============================================================================

if __name__ == "__main__":
    print("Hunting Rifles Database Summary")
    print(f"Total Hunting Rifles: {len(HUNTING_RIFLES)}")
    if len(HUNTING_RIFLES) > 0:
        print("\nExample USA Rifle:")
        print(next(r for r in HUNTING_RIFLES if r.origin == Country.USA))
        print("\nExample European Rifle:")
        print(next(r for r in HUNTING_RIFLES if r.origin in [Country.GERMANY, Country.FINLAND, Country.AUSTRIA]))
        print("\nExample Long-Range Rifle:")
        print(next(r for r in HUNTING_RIFLES if "1000m" in r.effective_range))
    print("All hunting rifles loaded.")