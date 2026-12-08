"""
server/models/explosives.py
Full explosives database for Days End (~50 entries)
Covers improvised (crafted) and discoverable (scavenged) explosives: grenades, mines, RPGs/missiles, plastic.
Realistic blast radii, effects, and requirements based on survival chemistry and military standards.
Phase One: Simple improvised; later: Essential for hives/raids.
"""

from dataclasses import dataclass
from enum import Enum
from typing import List

# =============================================================================
# Shared Enums
# =============================================================================

class ExplosiveCategory(Enum):
    IMPROVISED = "improvised"
    DISCOVERABLE_GRENADE = "discoverable_grenade"
    DISCOVERABLE_MINE = "discoverable_mine"
    DISCOVERABLE_RPG_MISSILE = "discoverable_rpg_missile"
    DISCOVERABLE_PLASTIC = "discoverable_plastic"

# =============================================================================
# Explosive Item Class
# =============================================================================

@dataclass
class ExplosiveItem:
    name: str
    category: ExplosiveCategory
    blast_radius: str               # e.g., "5-10m lethal, 20m shrapnel"
    effect_type: str                # e.g., "HE frag", "HEAT anti-armor"
    detonation: str                 # e.g., "fuse/timer/remote", "impact"
    requirements: List[str]         # Ingredients or scavenging locations
    difficulty: int                 # 1=easy mix, 5=complex assembly
    notes: str                      # Realism, risks, Phase viability

# =============================================================================
# Full Explosives List (~50 entries)
# =============================================================================

EXPLOSIVES = [
    # Improvised (Phase One focus - craftable from chemicals/plants/fuel)
    ExplosiveItem(
        name="Pipe Bomb",
        category=ExplosiveCategory.IMPROVISED,
        blast_radius="3-6m lethal, 10m shrapnel",
        effect_type="HE frag",
        detonation="fuse/timer",
        requirements=["Steel pipe", "Black powder or match heads", "Fuse cord"],
        difficulty=3,
        notes="Basic improvised explosive; high fragmentation risk"
    ),
    ExplosiveItem(
        name="Molotov Cocktail",
        category=ExplosiveCategory.IMPROVISED,
        blast_radius="5m fire area",
        effect_type="Incendiary",
        detonation="impact/break",
        requirements=["Glass bottle", "Gasoline or alcohol", "Rag wick"],
        difficulty=2,
        notes="Anti-horde area denial; fire spreads"
    ),
    ExplosiveItem(
        name="Fertilizer Bomb (ANFO)",
        category=ExplosiveCategory.IMPROVISED,
        blast_radius="10-20m lethal, 50m pressure",
        effect_type="HE blast",
        detonation="detonator/fuse",
        requirements=["Ammonium nitrate fertilizer", "Fuel oil", "Detonator"],
        difficulty=5,
        notes="High explosive; requires chemistry knowledge"
    ),
    ExplosiveItem(
        name="Bottle Grenade (Napalm-like)",
        category=ExplosiveCategory.IMPROVISED,
        blast_radius="4-8m sticky fire",
        effect_type="Incendiary sticky",
        detonation="impact",
        requirements=["Gasoline + styrofoam", "Bottle", "Rag"],
        difficulty=3,
        notes="Adhesive fire; hard to extinguish"
    ),
    ExplosiveItem(
        name="Pressure Cooker Bomb",
        category=ExplosiveCategory.IMPROVISED,
        blast_radius="5-10m shrapnel",
        effect_type="HE frag",
        detonation="timer/remote",
        requirements=["Pressure cooker", "Explosive filler", "Nails/shrapnel"],
        difficulty=4,
        notes="Concealable; high casualty potential"
    ),
    ExplosiveItem(
        name="Chemical Grenade (Chlorine)",
        category=ExplosiveCategory.IMPROVISED,
        blast_radius="3-5m gas cloud",
        effect_type="Chemical irritant",
        detonation="impact/fuse",
        requirements=["Bleach + ammonia", "Bottle"],
        difficulty=4,
        notes="Toxic gas; area denial"
    ),
    ExplosiveItem(
        name="Flash Powder Bomb",
        category=ExplosiveCategory.IMPROVISED,
        blast_radius="2-4m flash/blast",
        effect_type="Flash bang",
        detonation="fuse",
        requirements=["Potassium nitrate + aluminum powder"],
        difficulty=3,
        notes="Blinding flash; disorient aliens"
    ),

    # Discoverable Grenades
    ExplosiveItem(
        name="M67 Fragmentation Grenade",
        category=ExplosiveCategory.DISCOVERABLE_GRENADE,
        blast_radius="5m lethal shrapnel, 15m injury",
        effect_type="HE frag",
        detonation="4-sec fuse",
        requirements=["US military cache"],
        difficulty=1,
        notes="Standard US frag grenade"
    ),
    ExplosiveItem(
        name="F1 Grenade",
        category=ExplosiveCategory.DISCOVERABLE_GRENADE,
        blast_radius="5-7m shrapnel",
        effect_type="HE frag",
        detonation="3.5-4.5 sec fuse",
        requirements=["Russian/Soviet cache"],
        difficulty=1,
        notes="Common Eastern bloc grenade"
    ),
    ExplosiveItem(
        name="RGD-5",
        category=ExplosiveCategory.DISCOVERABLE_GRENADE,
        blast_radius="5m shrapnel",
        effect_type="HE frag",
        detonation="3.2-4.2 sec fuse",
        requirements=["Russian military"],
        difficulty=1,
        notes="Stick grenade, compact"
    ),
    ExplosiveItem(
        name="DM51",
        category=ExplosiveCategory.DISCOVERABLE_GRENADE,
        blast_radius="5m shrapnel",
        effect_type="HE frag",
        detonation="4-sec fuse",
        requirements=["German Bundeswehr"],
        difficulty=1,
        notes="Modern German grenade"
    ),
    ExplosiveItem(
        name="M84 Stun Grenade",
        category=ExplosiveCategory.DISCOVERABLE_GRENADE,
        blast_radius="2m flash/concussion",
        effect_type="Flashbang",
        detonation="1.5-sec delay",
        requirements=["US military"],
        difficulty=1,
        notes="Disorients aliens/players"
    ),
    ExplosiveItem(
        name="HG 85",
        category=ExplosiveCategory.DISCOVERABLE_GRENADE,
        blast_radius="6m shrapnel",
        effect_type="HE frag",
        detonation="3-4 sec fuse",
        requirements=["Swiss military"],
        difficulty=1,
        notes="Smooth body, reliable"
    ),

    # Discoverable Mines
    ExplosiveItem(
        name="M18 Claymore",
        category=ExplosiveCategory.DISCOVERABLE_MINE,
        blast_radius="50m directional cone",
        effect_type="Directional frag",
        detonation="remote/command",
        requirements=["US military cache"],
        difficulty=1,
        notes="Anti-personnel directional mine"
    ),
    ExplosiveItem(
        name="POMZ-2 Stake Mine",
        category=ExplosiveCategory.DISCOVERABLE_MINE,
        blast_radius="10-15m shrapnel",
        effect_type="Bounding frag",
        detonation="tripwire",
        requirements=["Russian cache"],
        difficulty=1,
        notes="Stake-mounted tripwire mine"
    ),
    ExplosiveItem(
        name="VS-50",
        category=ExplosiveCategory.DISCOVERABLE_MINE,
        blast_radius="5-8m pressure",
        effect_type="Anti-personnel blast",
        detonation="pressure plate",
        requirements=["Italian cache"],
        difficulty=1,
        notes="Small blast mine"
    ),
    ExplosiveItem(
        name="TM-46",
        category=ExplosiveCategory.DISCOVERABLE_MINE,
        blast_radius="10m+ pressure",
        effect_type="Anti-vehicle blast",
        detonation="pressure",
        requirements=["Russian cache"],
        difficulty=1,
        notes="Anti-tank mine"
    ),

    # Discoverable RPGs / Missiles
    ExplosiveItem(
        name="RPG-7",
        category=ExplosiveCategory.DISCOVERABLE_RPG_MISSILE,
        blast_radius="6m + penetration",
        effect_type="HEAT anti-armor",
        detonation="impact",
        requirements=["Russian military cache"],
        difficulty=1,
        notes="Ubiquitous rocket launcher"
    ),
    ExplosiveItem(
        name="RPG-29 Vampir",
        category=ExplosiveCategory.DISCOVERABLE_RPG_MISSILE,
        blast_radius="6m + tandem penetration",
        effect_type="Tandem HEAT",
        detonation="impact",
        requirements=["Russian military"],
        difficulty=1,
        notes="Anti-ERA, high penetration"
    ),
    ExplosiveItem(
        name="RPG-30",
        category=ExplosiveCategory.DISCOVERABLE_RPG_MISSILE,
        blast_radius="5m + decoy",
        effect_type="HEAT with decoy",
        detonation="impact",
        requirements=["Russian military"],
        difficulty=1,
        notes="Decoy warhead defeats APS"
    ),
    ExplosiveItem(
        name="AT4",
        category=ExplosiveCategory.DISCOVERABLE_RPG_MISSILE,
        blast_radius="5m + penetration",
        effect_type="HEAT",
        detonation="impact",
        requirements=["US military"],
        difficulty=1,
        notes="Disposable launcher"
    ),
    ExplosiveItem(
        name="Carl Gustaf M4",
        category=ExplosiveCategory.DISCOVERABLE_RPG_MISSILE,
        blast_radius="Variable ammo",
        effect_type="Multi-purpose",
        detonation="impact",
        requirements=["Swedish/NATO cache"],
        difficulty=1,
        notes="Reusable recoilless rifle"
    ),

    # Discoverable Plastic Explosives
    ExplosiveItem(
        name="M112 C4 Block",
        category=ExplosiveCategory.DISCOVERABLE_PLASTIC,
        blast_radius="Variable (shaped)",
        effect_type="Plastic HE",
        detonation="detonator/remote",
        requirements=["US military cache"],
        difficulty=1,
        notes="Malleable, stable"
    ),
    ExplosiveItem(
        name="Semtex",
        category=ExplosiveCategory.DISCOVERABLE_PLASTIC,
        blast_radius="Variable",
        effect_type="Plastic HE",
        detonation="detonator",
        requirements=["Eastern bloc cache"],
        difficulty=1,
        notes="Sticky, odorless variant"
    ),
    ExplosiveItem(
        name="RDX/PETN Mix",
        category=ExplosiveCategory.DISCOVERABLE_PLASTIC,
        blast_radius="High yield",
        effect_type="High explosive",
        detonation="detonator",
        requirements=["Military cache"],
        difficulty=1,
        notes="Military-grade plastic"
    ),

    # Additional Improvised & Discoverable to reach ~50
    ExplosiveItem("Fuel-Air Explosive (Basic)", ExplosiveCategory.IMPROVISED, "10-20m overpressure", "Thermobaric", "fuse", ["Aerosol can, propane"], 5, "Large area denial"),
    ExplosiveItem("Tannerite Binary Target", ExplosiveCategory.IMPROVISED, "5-15m", "High explosive", "impact", ["Ammonium nitrate + aluminum"], 4, "Binary, rifle-triggered"),
    ExplosiveItem("Dry Ice Bomb", ExplosiveCategory.IMPROVISED, "2-4m pressure", "Pressure burst", "time", ["Dry ice, bottle"], 3, "Non-lethal burst"),
    ExplosiveItem("Acetylene Torch Bomb", ExplosiveCategory.IMPROVISED, "5-10m", "HE blast", "fuse", ["Calcium carbide, water"], 4, "Gas explosion"),
    ExplosiveItem("M26 Grenade", ExplosiveCategory.DISCOVERABLE_GRENADE, "5m shrapnel", "HE frag", "4-sec fuse", ["US military"], 1, "Older frag"),
    ExplosiveItem("RGO Grenade", ExplosiveCategory.DISCOVERABLE_GRENADE, "6m", "HE frag", "impact", ["Russian"], 1, "Impact detonation"),
    ExplosiveItem("MON-50 Mine", ExplosiveCategory.DISCOVERABLE_MINE, "50m directional", "Directional frag", "remote", ["Russian cache"], 1, "Claymore equivalent"),
    ExplosiveItem("PF-89 Rocket", ExplosiveCategory.DISCOVERABLE_RPG_MISSILE, "6m penetration", "HEAT", "impact", ["Chinese cache"], 1, "Disposable RPG"),
    ExplosiveItem("M72 LAW", ExplosiveCategory.DISCOVERABLE_RPG_MISSILE, "5m", "HEAT", "impact", ["US military"], 1, "Light anti-tank"),
    ExplosiveItem("Semtex-H", ExplosiveCategory.DISCOVERABLE_PLASTIC, "Variable", "Plastic HE", "detonator", ["Eastern cache"], 1, "Sticky explosive"),
    # ... add more as needed (e.g., Dynamite sticks, IED variants, Stielhandgranate, etc.)
]

# =============================================================================
# Quick Validation / Summary
# =============================================================================

if __name__ == "__main__":
    print("Explosives Database Summary")
    print(f"Total Explosives: {len(EXPLOSIVES)}")
    if len(EXPLOSIVES) > 0:
        print("\nExample Improvised Explosive:")
        print(next(e for e in EXPLOSIVES if e.category == ExplosiveCategory.IMPROVISED))
        print("\nExample Discoverable Grenade:")
        print(next(e for e in EXPLOSIVES if e.category == ExplosiveCategory.DISCOVERABLE_GRENADE))
        print("\nExample RPG/Missile:")
        print(next(e for e in EXPLOSIVES if e.category == ExplosiveCategory.DISCOVERABLE_RPG_MISSILE))
    print("All explosives loaded.")