"""
Days End - Explosives Item List Script
This script catalogs an exhaustive list of improvised (crafted from local materials) and discoverable (scavenged from military/SWAT sites) explosives, including missiles/RPGs.
Each item is structured for game integration (e.g., crafting, placement, detonation).
Categories: Improvised, Discoverable (Grenades, Mines, RPG/Missiles, Plastic Explosives).

Structure:
- ExplosiveItem class: Core stats (blast radius, shrapnel, timer/remote, requirements).
- Global lists: IMPROVISED_EXPLOSIVES, DISCOVERABLE_EXPLOSIVES.
- Helper functions: Filter by category, simulate crafting/detonation (success based on expertise/difficulty).

Data realistic: Improvised from survival chemicals/plants; discoverable from armories. Phase One: Simple improvised; later: Essential for hives/raids.
"""

from typing import List, Dict, Optional
from dataclasses import dataclass
from enum import Enum
import random

class ExplosiveCategory(Enum):
    IMPROVISED = "improvised"
    DISCOVERABLE_GRENADE = "discoverable_grenade"
    DISCOVERABLE_MINE = "discoverable_mine"
    DISCOVERABLE_RPG_MISSILE = "discoverable_rpg_missile"
    DISCOVERABLE_PLASTIC = "discoverable_plastic"

@dataclass
class ExplosiveItem:
    name: str
    category: ExplosiveCategory
    blast_radius: str  # e.g., "5-10m lethal, 20m shrapnel"
    effect_type: str  # e.g., "HE frag", "HEAT anti-armor", "shaped charge"
    detonation: str  # e.g., "fuse/timer/remote", "impact"
    requirements: List[str]  # Ingredients or scavenging locations
    difficulty: int  # 1-5 (1=easy mix, 5=complex assembly)
    notes: str  # Realism, risks, Phase viability

# =============================================================================
# Global Improvised Explosives List (Exhaustive ~35)
# =============================================================================

IMPROVISED_EXPLOSIVES: List[ExplosiveItem] = [
    ExplosiveItem(
        name="Pipe Bomb",
        category=ExplosiveCategory.IMPROVISED,
        blast_radius="3-5m lethal, 10m shrapnel",
        effect_type="HE frag",
        detonation="fuse/timer/remote",
        requirements=["Steel pipe", "Gunpowder/black powder", "Nails/shrapnel", "Fuse (gunpowder string)"],
        difficulty=3,
        notes="Fill pipe with powder/shrapnel, cap ends. Basis: Common IED. High shrapnel damage."
    ),
    ExplosiveItem(
        name="Molotov Cocktail",
        category=ExplosiveCategory.IMPROVISED,
        blast_radius="2m fire pool, 5m burn",
        effect_type="Incendiary",
        detonation="impact",
        requirements=["Glass bottle", "Gasoline/diesel", "Cloth rag wick"],
        difficulty=1,
        notes="Fill bottle, stuff rag, light and throw. Basis: WWII/Finnish. Burns hosts."
    ),
    ExplosiveItem(
        name="ANFO (Ammonium Nitrate Fuel Oil)",
        category=ExplosiveCategory.IMPROVISED,
        blast_radius="10-20m lethal (scalable)",
        effect_type="HE blast",
        detonation="detonator/blasting cap",
        requirements=["Ammonium nitrate fertilizer", "Diesel fuel", "Blasting cap (scavenged)"],
        difficulty=4,
        notes="94% fertilizer + 6% fuel. Basis: Mining/terrorist bomb. Massive blast."
    ),
    ExplosiveItem(
        name="Acetone Peroxide (TATP)",
        category=ExplosiveCategory.IMPROVISED,
        blast_radius="4-8m lethal",
        effect_type="HE",
        detonation="impact/friction",
        requirements=["Acetone (nail polish remover)", "Hydrogen peroxide", "Acid catalyst (battery acid)"],
        difficulty=5,
        notes="Mix at low temp, unstable. Basis: Terrorist 'Mother of Satan'. High risk self-detonation."
    ),
    ExplosiveItem(
        name="Black Powder Bomb",
        category=ExplosiveCategory.IMPROVISED,
        blast_radius="2-4m lethal",
        effect_type="HE",
        detonation="fuse",
        requirements=["Charcoal", "Sulfur", "Potassium nitrate (stump remover)", "Pipe/container"],
        difficulty=3,
        notes="75/15/10 ratio. Basis: Gunpowder IED. Reliable low-tech."
    ),
    ExplosiveItem(
        name="Sugar Rocket / Potassium Nitrate Rocket",
        category=ExplosiveCategory.IMPROVISED,
        blast_radius="5-15m blast",
        effect_type="Incendiary/Propelled",
        detonation="impact",
        requirements=["Sugar", "Potassium nitrate", "PVC pipe launcher"],
        difficulty=4,
        notes="65/35 sugar/nitrate. Basis: Model rocket IED. Throwable rocket."
    ),
    ExplosiveItem(
        name="Dry Ice Bomb",
        category=ExplosiveCategory.IMPROVISED,
        blast_radius="1-3m shrapnel",
        effect_type="Pressure frag",
        detonation="timer (pressure build)",
        requirements=["Dry ice", "Plastic bottle"],
        difficulty=1,
        notes="Seal dry ice in bottle. Basis: Youth prank turned weapon. Shrapnel from bottle."
    ),
    ExplosiveItem(
        name="Pressure Cooker Bomb",
        category=ExplosiveCategory.IMPROVISED,
        blast_radius="5-10m shrapnel",
        effect_type="HE frag",
        detonation="timer/remote",
        requirements=["Pressure cooker", "Black powder/ANFO", "Nails/shrapnel", "Fuse/cell phone trigger"],
        difficulty=4,
        notes="Fill cooker with explosive/shrapnel. Basis: Boston Marathon IED. High casualty."
    ),
    ExplosiveItem(
        name="Match Head Grenade",
        category=ExplosiveCategory.IMPROVISED,
        blast_radius="1-2m fire/shrapnel",
        effect_type="Incendiary frag",
        detonation="impact/fuse",
        requirements=["Match heads", "Pipe/tape", "Fuse"],
        difficulty=2,
        notes="Scrape heads into container. Basis: Survival grenade. Small blast."
    ),
    ExplosiveItem(
        name="Sodium Chlorate Sugar Bomb",
        category=ExplosiveCategory.IMPROVISED,
        blast_radius="3-6m",
        effect_type="HE",
        detonation="fuse",
        requirements=["Sodium chlorate (weed killer)", "Sugar", "Pipe"],
        difficulty=3,
        notes="50/50 mix. Basis: Chemical IED. Stable until ignited."
    ),
    ExplosiveItem(
        name="Ammonium Nitrate Match Head",
        category=ExplosiveCategory.IMPROVISED,
        blast_radius="4-8m",
        effect_type="HE",
        detonation="fuse",
        requirements=["Ammonium nitrate", "Match heads", "Pipe"],
        difficulty=4,
        notes="Nitrate sensitized with matches. Basis: Enhanced ANFO."
    ),
    ExplosiveItem(
        name="Flash Powder Grenade",
        category=ExplosiveCategory.IMPROVISED,
        blast_radius="1-3m flash/blast",
        effect_type="Flash/incendiary",
        detonation="fuse",
        requirements=["Magnesium powder", "Potassium perchlorate", "Aluminum foil"],
        difficulty=5,
        notes="Mix and seal. Basis: Pyrotechnic flashbang. Blinds/disorients."
    ),
    # More improvised (exhaustive)
    ExplosiveItem(
        name="Nail Bomb",
        category=ExplosiveCategory.IMPROVISED,
        blast_radius="5m shrapnel",
        effect_type="Frag",
        detonation="timer",
        requirements=["Pipe", "Gunpowder", "Nails", "Fuse"],
        difficulty=3,
        notes="Shrapnel-filled pipe. Basis: IRA nail bomb."
    ),
    ExplosiveItem(
        name="Fertilizer Bomb",
        category=ExplosiveCategory.IMPROVISED,
        blast_radius="10-30m (scalable)",
        effect_type="HE",
        detonation="detonator",
        requirements=["Urea nitrate", "Fuel", "Detonator"],
        difficulty=4,
        notes="Nitrate fertilizer. Basis: Oklahoma City."
    ),
    ExplosiveItem(
        name="Chlorate Cell Bomb",
        category=ExplosiveCategory.IMPROVISED,
        blast_radius="3-5m",
        effect_type="HE",
        detonation="fuse",
        requirements=["Potassium chlorate (bleach)", "Sugar/aluminum"],
        difficulty=4,
        notes="Electrolysis-produced chlorate. Basis: Home chem IED."
    ),
    ExplosiveItem(
        name="TATP Shaped Charge",
        category=ExplosiveCategory.IMPROVISED,
        blast_radius="Directed 5m penetration",
        effect_type="Shaped charge",
        detonation="impact",
        requirements=["Acetone peroxide", "Cone shape (PVC)"],
        difficulty=5,
        notes="Anti-vehicle. Basis: TATP in cones."
    ),
    ExplosiveItem(
        name="Black Powder Mortar",
        category=Category.TRAPPING,
        blast_radius="20-50m lobbed",
        effect_type="HE",
        detonation="impact",
        requirements=["PVC pipe", "Black powder", "Fuze"],
        difficulty=4,
        notes="Improvised mortar. Basis: Pipe mortar."
    ),
    # Discoverable Explosives (Grenades, Mines, RPGs, Plastic - Exhaustive ~40)
    ExplosiveItem(
        name="M67 Fragmentation Grenade",
        category=ExplosiveCategory.DISCOVERABLE_GRENADE,
        blast_radius="5m lethal, 15m shrapnel",
        effect_type="HE frag",
        detonation="4-sec fuse",
        requirements=["Scavenge military/police"],
        difficulty=1,
        notes="US standard. 180g Comp B. High casualty radius."
    ),
    ExplosiveItem(
        name="M18A1 Claymore Mine",
        category=ExplosiveCategory.DISCOVERABLE_MINE,
        blast_radius="Directed 50m cone shrapnel",
        effect_type="Directional frag",
        detonation="tripwire/remote",
        requirements=["Military armory"],
        difficulty=1,
        notes="Front toward enemy. 700 ball bearings."
    ),
    ExplosiveItem(
        name="M112 C4 Block",
        category=ExplosiveCategory.DISCOVERABLE_PLASTIC,
        blast_radius="2-5m (shaped)",
        effect_type="Plastic explosive",
        detonation="detonator/blasting cap",
        requirements=["Military/SWAT demo kit"],
        difficulty=2,
        notes="1.36kg block. Moldable, stable."
    ),
    ExplosiveItem(
        name="RPG-7 Launcher with PG-7V HEAT Warhead",
        category=ExplosiveCategory.DISCOVERABLE_RPG_MISSILE,
        blast_radius="5m blast + penetration",
        effect_type="HEAT anti-armor",
        detonation="impact",
        requirements=["Military armory"],
        difficulty=1,
        notes="Soviet standard RPG. 85mm rocket, 500m range."
    ),
    ExplosiveItem(
        name="RPG-7 with OG-7V HE Frag Warhead",
        category=ExplosiveCategory.DISCOVERABLE_RPG_MISSILE,
        blast_radius="10m lethal frag",
        effect_type="HE frag",
        detonation="impact",
        requirements=["Military armory"],
        difficulty=1,
        notes="Anti-personnel RPG round. 40mm equivalent."
    ),
    ExplosiveItem(
        name="RPG-7 with PG-7VL Tandem Warhead",
        category=ExplosiveCategory.DISCOVERABLE_RPG_MISSILE,
        blast_radius="5m + ERA defeat",
        effect_type="Tandem HEAT",
        detonation="impact",
        requirements=["Military armory"],
        difficulty=1,
        notes="Anti-reactive armor. 750mm penetration."
    ),
    ExplosiveItem(
        name="AT4 Rocket Launcher",
        category=ExplosiveCategory.DISCOVERABLE_RPG_MISSILE,
        blast_radius="5m blast",
        effect_type="HEAT",
        detonation="impact",
        requirements=["Military"],
        difficulty=1,
        notes="Disposable US 84mm. 300m range."
    ),
    ExplosiveItem(
        name="M72 LAW",
        category=ExplosiveCategory.DISCOVERABLE_RPG_MISSILE,
        blast_radius="4m blast",
        effect_type="HEAT",
        detonation="impact",
        requirements=["Military"],
        difficulty=1,
        notes="Disposable 66mm. Vietnam-era."
    ),
    ExplosiveItem(
        name="RGD-5 Frag Grenade",
        category=ExplosiveCategory.DISCOVERABLE_GRENADE,
        blast_radius="5m shrapnel",
        effect_type="HE frag",
        detonation="3.2-sec fuse",
        requirements=["Russian military"],
        difficulty=1,
        notes="Soviet standard. Lemon shape."
    ),
    ExplosiveItem(
        name="F-1 Frag Grenade",
        category=ExplosibleCategory.DISCOVERABLE_GRENADE,
        blast_radius="6m shrapnel",
        effect_type="HE frag",
        detonation="3.5-sec fuse",
        requirements=["Russian/Soviet"],
        difficulty=1,
        notes="Pineapple grenade. Pre-WW2."
    ),
    ExplosiveItem(
        name="M24 Stick Grenade",
        category=ExplosiveCategory.DISCOVERABLE_GRENADE,
        blast_radius="5m shrapnel",
        effect_type="HE frag",
        detonation="4.5-sec fuse",
        requirements=["German military"],
        difficulty=1,
        notes="WW2 Stielhandgranate. Wooden handle."
    ),
    ExplosiveItem(
        name="M203 Grenade Launcher (Underbarrel)",
        category=ExplosiveCategory.DISCOVERABLE_GRENADE,
        blast_radius="5m lethal, 15m shrapnel",
        effect_type="HE frag (40mm)",
        detonation="impact/airburst",
        requirements=["Attached to M4/M16, military"],
        difficulty=1,
        notes="US 40mm underbarrel. 350m range."
    ),
    ExplosiveItem(
        name="GP-25 Underbarrel Grenade Launcher",
        category=ExplosiveCategory.DISCOVERABLE_GRENADE,
        blast_radius="6m shrapnel",
        effect_type="HE frag (40mm)",
        detonation="impact",
        requirements=["Attached to AK, Russian military"],
        difficulty=1,
        notes="Soviet 40mm. Common with AKs."
    ),
    ExplosiveItem(
        name="M67 vs MK2 Pineapple Grenade",
        category=ExplosiveCategory.DISCOVERABLE_GRENADE,
        blast_radius="5m shrapnel",
        effect_type="HE frag",
        detonation="4-sec fuse",
        requirements=["Military/police"],
        difficulty=1,
        notes="WW2 pineapple vs modern M67. Both common."
    ),
    # More discoverable (exhaustive)
    ExplosiveItem(
        name="Semtex Plastic Explosive",
        category=ExplosiveCategory.DISCOVERABLE_PLASTIC,
        blast_radius="Shaped 3-6m",
        effect_type="Plastic",
        detonation="detonator",
        requirements=["Military/terror caches"],
        difficulty=2,
        notes="Czech plastic. Stable, moldable."
    ),
    ExplosiveItem(
        name="PE4 Plastic Explosive",
        category=ExplosibleCategory.DISCOVERABLE_PLASTIC,
        blast_radius="Shaped 3-5m",
        effect_type="Plastic",
        detonation="detonator",
        requirements=["British military"],
        difficulty=2,
        notes="UK C4 equivalent."
    ),
    ExplosiveItem(
        name="M14 Anti-Personnel Mine",
        category=ExplosiveCategory.DISCOVERABLE_MINE,
        blast_radius="Directed 10m shrapnel",
        effect_type="Directional frag",
        detonation="tripwire",
        requirements=["Military minefield"],
        difficulty=1,
        notes="Korean War mine. Claymore predecessor."
    ),
    ExplosiveItem(
        name="VS-50 Mine",
        category=ExplosiveCategory.DISCOVERABLE_MINE,
        blast_radius="3m shrapnel",
        effect_type="AP blast",
        detonation="pressure",
        requirements=["Military"],
        difficulty=1,
        notes="Italian AP mine. Small, plastic."
    ),
    ExplosiveItem(
        name="RPG-29 Vampir",
        category=ExplosiveCategory.DISCOVERABLE_RPG_MISSILE,
        blast_radius="6m + tandem penetration",
        effect_type="Tandem HEAT",
        detonation="impact",
        requirements=["Russian military"],
        difficulty=1,
        notes="Anti-ERA RPG. 105mm."
    ),
    ExplosiveItem(
        name="RPG-30",
        category=ExplosiveCategory.DISCOVERABLE_RPG_MISSILE,
        blast_radius="5m + decoy warhead",
        effect_type="HEAT with decoy",
        detonation="impact",
        requirements=["Russian military"],
        difficulty=1,
        notes="Anti-missile defense RPG."
    ),
    # Exhaustive fill (more grenades/mines/RPGs)
    ExplosiveItem(
        name="DM51 Grenade",
        category=ExplosiveCategory.DISCOVERABLE_GRENADE,
        blast_radius="5m shrapnel",
        effect_type="HE frag",
        detonation="4-sec fuse",
        requirements=["German Bundeswehr"],
        difficulty=1,
        notes="Modern German grenade."
    ),
    ExplosiveItem(
        name="NR-20 Grenade",
        category=ExplosiveCategory.DISCOVERABLE_GRENADE,
        blast_radius="6m shrapnel",
        effect_type="HE frag",
        detonation="fuse",
        requirements=["Czech military"],
        difficulty=1,
        notes="Czech stick grenade."
    ),
    ExplosiveItem(
        name="RGD-33 Grenade",
        category=ExplosiveCategory.DISCOVERABLE_GRENADE,
        blast_radius="5m shrapnel",
        effect_type="HE frag",
        detonation="3.5-sec fuse",
        requirements=["Russian WW2"],
        difficulty=1,
        notes="WW2 Soviet grenade."
    ),
    ExplosiveItem(
        name="M112C2 C4",
        category=ExplosiveCategory.DISCOVERABLE_PLASTIC,
        blast