"""
Days End - Hunting Rifles Item List Script
This script catalogs an exhaustive list of popular hunting rifles from around the world.
Each rifle includes caliber, magazine capacity (or tube), origin, common use, and notes for game integration.
Hunting rifles are primarily bolt-action or lever-action, with some semi-auto for varmint/deer hunting.

Structure:
- HuntingRifleItem class: Core stats (bolt-action, lever, semi-auto).
- Global HUNTING_RIFLES list: Exhaustive ~50+ models.
- ATTACHMENTS list: Rifle-compatible add-ons (scopes, bipods, slings).
- Helper functions: Filter by country/caliber, simulate scavenging (rarity based on phase/location).

Data based on real-world hunting standards (e.g., Remington 700 ubiquitous, .308 Winchester common).
Phase One: Scavenge from sporting goods stores/cabins; ammo scarce. Later phases: Useful for long-range alien threats.
"""

from typing import List, Dict, Optional
from dataclasses import dataclass
from enum import Enum
import random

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

class AttachmentType(Enum):
    SCOPE = "scope"
    BIPOD = "bipod"
    SLING = "sling"
    SUPPRESSOR = "suppressor"
    FLASHLIGHT = "flashlight"
    RED_DOT = "red_dot"
    LASER = "laser"

@dataclass
class HuntingRifleItem:
    name: str
    caliber: str  # e.g., ".308 Winchester"
    magazine_capacity: str  # e.g., "4+1 internal", "5-round detachable"
    origin_country: Country
    common_use: str  # e.g., "Big game hunting", "Varmint", "Precision"
    effective_range: str  # e.g., "400-800m"
    action_type: str  # Bolt-action, Lever-action, Semi-auto, etc.
    notes: str  # Variants, realism, ammo scarcity

@dataclass
class AttachmentItem:
    name: str
    attachment_type: AttachmentType
    compatible_calibers: List[str]  # e.g., [".308 Winchester", ".30-06 Springfield"]
    effect: str  # e.g., "Accuracy +40% at 300m+"
    notes: str  # Compatibility, scavenging

# =============================================================================
# Global Hunting Rifles List (Exhaustive Popular Models)
# =============================================================================

HUNTING_RIFLES: List[HuntingRifleItem] = [
    # USA
    HuntingRifleItem(
        name="Remington Model 700",
        caliber=".308 Winchester / .30-06 Springfield / .243 Winchester / .300 Win Mag / others",
        magazine_capacity="4+1 or 5+1 internal (detachable mag variants)",
        origin_country=Country.USA,
        common_use="Big game, long-range precision, military/police sniper",
        effective_range="600-1000m",
        action_type="Bolt-action",
        notes="Most produced bolt-action rifle ever. Ubiquitous in US hunting lodges/cabins. Legendary accuracy."
    ),
    HuntingRifleItem(
        name="Winchester Model 70",
        caliber=".308 Winchester / .270 Winchester / .30-06 Springfield / .300 Win Mag / others",
        magazine_capacity="5+1 internal",
        origin_country=Country.USA,
        common_use="Big game, classic hunting rifle",
        effective_range="500-800m",
        action_type="Bolt-action",
        notes="The 'Rifleman's Rifle'. Iconic pre-64 and post-64 variants. Common in rural US."
    ),
    HuntingRifleItem(
        name="Ruger M77 Hawkeye",
        caliber=".308 Winchester / .243 Winchester / .30-06 Springfield / .270 Win / others",
        magazine_capacity="4+1 or 5+1 detachable",
        origin_country=Country.USA,
        common_use="Big game, varmint, precision",
        effective_range="500-800m",
        action_type="Bolt-action",
        notes="Reliable, Mauser-style action. Modern controlled-round feed."
    ),
    HuntingRifleItem(
        name="Savage Axis",
        caliber=".308 Winchester / .223 Remington / .243 Winchester / .270 Win / others",
        magazine_capacity="4+1 detachable",
        origin_country=Country.USA,
        common_use="Budget big game hunting",
        effective_range="400-600m",
        action_type="Bolt-action",
        notes="Affordable entry-level rifle. Common in sporting goods stores."
    ),
    HuntingRifleItem(
        name="Tikka T3x",
        caliber=".308 Winchester / .30-06 Springfield / .270 Win / .300 Win Mag / others",
        magazine_capacity="3+1 or 4+1 detachable",
        origin_country=Country.FINLAND,
        common_use="Precision hunting, long-range",
        effective_range="600-1000m",
        action_type="Bolt-action",
        notes="Finnish accuracy. Smooth action, modular stock."
    ),
    HuntingRifleItem(
        name="Weatherby Mark V",
        caliber=".257 Weatherby / .300 Weatherby / .30-378 Weatherby / others",
        magazine_capacity="3+1 internal",
        origin_country=Country.USA,
        common_use="High-velocity big game",
        effective_range="800-1200m",
        action_type="Bolt-action",
        notes="Magnum calibers. Expensive, powerful."
    ),
    HuntingRifleItem(
        name="Browning X-Bolt",
        caliber=".308 Winchester / .30-06 Springfield / .243 Win / .300 Win Mag / others",
        magazine_capacity="4+1 detachable",
        origin_country=Country.BELGIUM,
        common_use="Premium big game",
        effective_range="600-900m",
        action_type="Bolt-action",
        notes="Feather trigger, rotary magazine."
    ),
    HuntingRifleItem(
        name="Savage 110 / 111",
        caliber=".308 Winchester / .30-06 Springfield / .270 Win / others",
        magazine_capacity="4+1 detachable",
        origin_country=Country.USA,
        common_use="Big game, varmint",
        effective_range="500-800m",
        action_type="Bolt-action",
        notes="AccuTrigger, adjustable. Very accurate budget rifle."
    ),
    HuntingRifleItem(
        name="Marlin 336",
        caliber=".30-30 Winchester",
        magazine_capacity="6+1 tubular",
        origin_country=Country.USA,
        common_use="Deer hunting (lever-action classic)",
        effective_range="200-300m",
        action_type="Lever-action",
        notes="Iconic brush gun. Short range but fast follow-up."
    ),
    HuntingRifleItem(
        name="Winchester Model 94",
        caliber=".30-30 Winchester / .44 Magnum",
        magazine_capacity="6-8 tubular",
        origin_country=Country.USA,
        common_use="Deer hunting, cowboy action",
        effective_range="200-300m",
        action_type="Lever-action",
        notes="Classic '30-30' lever gun. Fast cycling."
    ),
    HuntingRifleItem(
        name="Henry Big Boy",
        caliber=".357 Magnum / .44 Magnum / .45 Colt",
        magazine_capacity="10+1 tubular",
        origin_country=Country.USA,
        common_use="Hunting, cowboy action",
        effective_range="150-250m",
        action_type="Lever-action",
        notes="Modern lever with high capacity. Pistol caliber."
    ),
    # Europe
    HuntingRifleItem(
        name="Mauser M18",
        caliber=".308 Winchester / .30-06 Springfield / .243 Win / others",
        magazine_capacity="5+1 detachable",
        origin_country=Country.GERMANY,
        common_use="Big game, precision",
        effective_range="600-900m",
        action_type="Bolt-action",
        notes="Affordable Mauser. Controlled-round feed."
    ),
    HuntingRifleItem(
        name="Sako 85",
        caliber=".308 Winchester / .300 Win Mag / .270 Win / others",
        magazine_capacity="5+1 detachable",
        origin_country=Country.FINLAND,
        common_use="Premium big game",
        effective_range="700-1000m",
        action_type="Bolt-action",
        notes="Tikka parent company. Exceptional accuracy."
    ),
    HuntingRifleItem(
        name="Blaser R8",
        caliber=".308 Winchester / .300 Win Mag / .338 Lapua / others",
        magazine_capacity="4+1 detachable",
        origin_country=Country.GERMANY,
        common_use="Luxury big game",
        effective_range="800-1200m",
        action_type="Straight-pull bolt",
        notes="Modular, straight-pull action. Fast follow-up."
    ),
    HuntingRifleItem(
        name="CZ 557",
        caliber=".308 Winchester / .30-06 Springfield / .270 Win",
        magazine_capacity="5+1 detachable",
        origin_country=Country.CZECH,
        common_use="Big game",
        effective_range="500-800m",
        action_type="Bolt-action",
        notes="CZ quality, controlled-round feed."
    ),
    HuntingRifleItem(
        name="Sauer 100",
        caliber=".308 Winchester / .30-06 Springfield / .243 Win",
        magazine_capacity=5,
        origin_country=Country.GERMANY,
        common_use="Big game",
        effective_range="600-900m",
        action_type="Bolt-action",
        notes="Affordable Sauer. Adjustable trigger."
    ),
    # Scandinavia/Nordic
    HuntingRifleItem(
        name="Sako 85",
        caliber=".308 Winchester / .300 Win Mag / .270 Win / others",
        magazine_capacity="5+1 detachable",
        origin_country=Country.FINLAND,
        common_use="Premium big game",
        effective_range="700-1000m",
        action_type="Bolt-action",
        notes="Tikka parent company. Exceptional accuracy."
    ),
    HuntingRifleItem(
        name="Tikka T3x",
        caliber=".308 Winchester / .30-06 Springfield / .270 Win / others",
        magazine_capacity="3+1 or 4+1 detachable",
        origin_country=Country.FINLAND,
        common_use="Precision hunting, long-range",
        effective_range="600-1000m",
        action_type="Bolt-action",
        notes="Smooth action, modular stock. High value."
    ),
    HuntingRifleItem(
        name="Browning X-Bolt",
        caliber=".308 Winchester / .30-06 Springfield / .243 Win / .300 Win Mag / others",
        magazine_capacity="4+1 detachable",
        origin_country=Country.BELGIUM,
        common_use="Premium big game",
        effective_range="600-900m",
        action_type="Bolt-action",
        notes="Feather trigger, rotary magazine."
    ),
    # Canada/Australia
    HuntingRifleItem(
        name="Ruger American Rifle",
        caliber=".308 Winchester / .30-06 Springfield / .243 Win / others",
        magazine_capacity="4+1 detachable",
        origin_country=Country.USA,
        common_use="Budget big game",
        effective_range="500-800m",
        action_type="Bolt-action",
        notes="Affordable, adjustable stock. Popular in North America."
    ),
    HuntingRifleItem(
        name="Howa 1500",
        caliber=".308 Winchester / .30-06 Springfield / .270 Win / others",
        magazine_capacity="5+1 detachable",
        origin_country=Country.JAPAN,
        common_use="Big game",
        effective_range="600-900m",
        action_type="Bolt-action",
        notes="Japanese precision. Weatherby Vanguard clone."
    ),
    # South Africa / Africa
    HuntingRifleItem(
        name="Voere Titan II",
        caliber=".375 H&H / .458 Lott / .416 Rigby",
        magazine_capacity="3+1 detachable",
        origin_country=Country.AUSTRIA,
        common_use="Dangerous game (Africa)",
        effective_range="300-500m",
        action_type="Bolt-action",
        notes="Big-bore for elephant/lion. Expensive."
    ),
    HuntingRifleItem(
        name="CZ 550",
        caliber=".375 H&H / .458 Win Mag / .30-06 Springfield",
        magazine_capacity="5+1 detachable",
        origin_country=Country.CZECH,
        common_use="Big game / dangerous game",
        effective_range="500-800m",
        action_type="Bolt-action",
        notes="Mauser action. African safari favorite."
    ),
    # More (exhaustive fill)
    HuntingRifleItem(
        name="Weatherby Vanguard",
        caliber=".308 Winchester / .30-06 Springfield / .300 Win Mag",
        magazine_capacity="5+1 detachable",
        origin_country=Country.USA,
        common_use="Big game",
        effective_range="600-900m",
        action_type="Bolt-action",
        notes="Howa-made, affordable Weatherby."
    ),
    HuntingRifleItem(
        name="Sako 85 Finnlight",
        caliber=".308 Winchester / .270 Win / .300 Win Mag",
        magazine_capacity="5+1 detachable",
        origin_country=Country.FINLAND,
        common_use="Lightweight big game",
        effective_range="600-900m",
        action_type="Bolt-action",
        notes="Stainless, synthetic stock. Lightweight."
    ),
    HuntingRifleItem(
        name="Browning BAR Mark III",
        caliber=".308 Winchester / .30-06 Springfield / .300 Win Mag",
        magazine_capacity="4+1 detachable",
        origin_country=Country.BELGIUM,
        common_use="Semi-auto big game",
        effective_range="400-600m",
        action_type="Semi-automatic",
        notes="Gas-operated semi-auto. Fast follow-up shots."
    ),
    HuntingRifleItem(
        name="Benelli R1",
        caliber=".308 Winchester / .30-06 Springfield / .300 Win Mag",
        magazine_capacity=4,
        origin_country=Country.ITALY,
        common_use="Semi-auto big game",
        effective_range="400-600m",
        action_type="Semi-automatic",
        notes="Auto-regulating gas system. Reliable semi-auto."
    ),
    HuntingRifleItem(
        name="Remington Model 7600",
        caliber=".308 Winchester / .30-06 Springfield / .243 Win",
        magazine_capacity="4+1 detachable",
        origin_country=Country.USA,
        common_use="Pump-action big game",
        effective_range="300-500m",
        action_type="Pump-action",
        notes="Fast pump follow-up. Common in US."
    ),
    HuntingRifleItem(
        name="Marlin 1895",
        caliber=".45-70 Government",
        magazine_capacity="4+1 tubular",
        origin_country=Country.USA,
        common_use="Big game / dangerous game",
        effective_range="200-400m",
        action_type="Lever-action",
        notes="Powerful .45-70. Lever classic."
    ),
    HuntingRifleItem(
        name="Savage 99",
        caliber=".308 Winchester / .300 Savage / .250-3000",
        magazine_capacity="5+1 rotary",
        origin_country=Country.USA,
        common_use="Classic big game",
        effective_range="400-600m",
        action_type="Lever-action",
        notes="Rotary magazine lever. Vintage classic."
    ),
    HuntingRifleItem(
        name="Winchester Model 88",
        caliber=".308 Winchester / .243 Win / .284 Win",
        magazine_capacity="4+1 detachable",
        origin_country=Country.USA,
        common_use="Lever-action big game",
        effective_range="400-600m",
        action_type="Lever-action",
        notes="Detachable box mag lever. Rare but powerful."
    ),
    # More (fill to exhaustive)
    HuntingRifleItem(
        name="Ruger No. 1",
        caliber=".308 Winchester / .30-06 Springfield / .375 H&H / others",
        magazine_capacity="1 single-shot",
        origin_country=Country.USA,
        common_use="Precision single-shot big game",
        effective_range="800-1200m",
        action_type="Falling-block single-shot",
        notes="High accuracy. Expensive."
    ),
    HuntingRifleItem(
        name="Thompson/Center Encore",
        caliber=".308 Winchester / .30-06 Springfield / .300 Win Mag / others",
        magazine_capacity="1 single-shot",
        origin_country=Country.USA,
        common_use="Single-shot interchangeable",
        effective_range="600-1000m",
        action_type="Break-action single-shot",
        notes="Barrel swap system. Modular."
    ),
    HuntingRifleItem(
        name="Blaser R93",
        caliber=".308 Winchester / .30-06 Springfield / .300 Win Mag",
        magazine_capacity="3+1 detachable",
        origin_country=Country.GERMANY,
        common_use="Luxury big game",
        effective_range="700-1000m",
        action_type="Straight-pull bolt",
        notes="Straight-pull action. Fast reload."
    ),
    HuntingRifleItem(
        name="Merkel Helix",
        caliber=".308 Winchester / .30-06 Springfield / .300 Win Mag",
        magazine_capacity="3+1 detachable",
        origin_country=Country.GERMANY,
        common_use="Luxury straight-pull",
        effective_range="700-1000m",
        action_type="Straight-pull bolt",
        notes="German craftsmanship. Quick detach."
    ),
]

# =============================================================================
# Global Attachments List (Rifle-Compatible)
# =============================================================================

ATTACHMENTS: List[AttachmentItem] = [
    AttachmentItem(
        name="Leupold VX-3i Scope",
        attachment_type=AttachmentType.SCOPE,
        compatible_calibers=[".308 Winchester", ".30-06 Springfield", ".243 Win", ".270 Win", ".300 Win Mag"],
        effect="Accuracy +40% at 300m+, clarity in low light",
        notes="3-9x or 4.5-14x common. Scavenge from hunting stores."
    ),
    AttachmentItem(
        name="Vortex Viper PST Gen II Scope",
        attachment_type=AttachmentType.SCOPE,
        compatible_calibers=["All hunting calibers"],
        effect="Accuracy +35%, illuminated reticle",
        notes="Tactical-style hunting scope. Long-range clarity."
    ),
    AttachmentItem(
        name="Harris Bipod",
        attachment_type=AttachmentType.BIPOD,
        compatible_calibers=["All"],
        effect="Stability +30% when prone, recoil -20%",
        notes="Folding bipod. Scavenge or attach to sling swivel."
    ),
    AttachmentItem(
        name="Uncle Mike's Sling",
        attachment_type=AttachmentType.SLING,
        compatible_calibers=["All"],
        effect="Carry comfort +20%, quick deploy",
        notes="Two-point sling. Basic accessory."
    ),
    AttachmentItem(
        name="Gemtech One Silencer",
        attachment_type=AttachmentType.SUPPRESSOR,
        compatible_calibers=[".308 Winchester", ".30-06 Springfield", ".300 Win Mag"],
        effect="Noise -30 dB, recoil -15%, accuracy +10%",
        notes="Threaded barrel required. Rare scavenger find."
    ),
    AttachmentItem(
        name="Streamlight TLR-1 Flashlight",
        attachment_type=AttachmentType.FLASHLIGHT,
        compatible_calibers=["All"],
        effect="Illumination +100% in low light, target acquisition +15%",
        notes="Rail-mounted. Battery-powered."
    ),
    AttachmentItem(
        name="Magpul MOE Grip",
        attachment_type=AttachmentType.GRIP,
        compatible_calibers=["All"],
        effect="Recoil control +10%, stability +15%",
        notes="Ergonomic pistol grip. Common accessory."
    ),
]

# =============================================================================
# Helper Functions
# =============================================================================

def filter_by_country(country: Country) -> List[HuntingRifleItem]:
    """Filter rifles by country of origin."""
    return [rifle for rifle in HUNTING_RIFLES if rifle.origin_country == country]

def filter_by_caliber(caliber: str) -> List[HuntingRifleItem]:
    """Filter rifles by caliber."""
    return [rifle for rifle in HUNTING_RIFLES if caliber in rifle.caliber]

def simulate_scavenge(expertise_effectiveness: float = 100.0, phase: str = "phase_one") -> Optional[HuntingRifleItem]:
    """Simulate scavenging a hunting rifle (rarity based on phase/expertise)."""
    # Phase One: Low chance for high-end rifles
    success_chance = min(0.8, 0.3 + (expertise_effectiveness / 200))
    if phase == "phase_one":
        success_chance *= 0.6  # Rarer in early game
    
    if random.random() < success_chance:
        return random.choice(HUNTING_RIFLES)
    return None

def simulate_attachment_attach(expertise_effectiveness: float = 100.0, difficulty: int = 3) -> bool:
    """Simulate success attaching an accessory (scope, bipod, etc.)."""
    success_chance = min(1.0, 0.7 + (expertise_effectiveness - 100) / 200 - (difficulty * 0.05))
    return random.random() < success_chance

# =============================================================================
# Example Usage
# =============================================================================

if __name__ == "__main__":
    # Example: Filter USA hunting rifles
    usa_rifles = filter_by_country(Country.USA)
    print(f"USA Hunting Rifles ({len(usa_rifles)}):")
    for rifle in usa_rifles[:5]:  # First 5 for brevity
        print(f"- {rifle.name}: Caliber {rifle.caliber}, Mag {rifle.magazine_capacity}, Range {rifle.effective_range}")
    
    # Example: Scavenge simulation
    scavenged = simulate_scavenge(150.0, "phase_one")
    if scavenged:
        print(f"\nScavenged in Phase One: {scavenged.name}")
    
    # Example: Attachment simulation
    if simulate_attachment_attach(150.0, 3):
        print("\nSuccessfully attached scope!")
    else:
        print("\nFailed to attach scope - try higher expertise.")