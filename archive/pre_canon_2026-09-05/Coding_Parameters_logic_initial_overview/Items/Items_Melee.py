"""
Days End - Melee Weapons Item List Script
This script catalogs melee weapons (crafted and scavenged) for Phase One survival.
Weapons are structured for game integration (e.g., crafting, durability, damage type).

Structure:
- MeleeWeaponItem class: Core stats (damage, durability, requirements, notes).
- Global MELEE_WEAPONS list: Exhaustive, grouped by category (primitive crafted, scavenged, improvised).
- Helper functions: Filter by category/material, simulate crafting (success based on expertise/difficulty).

Data realistic: Phase One melee dominant (no ammo needed). Later phases: Melee for silent kills/traps.
"""

from typing import List, Dict, Optional
from dataclasses import dataclass
from enum import Enum
import random

class WeaponCategory(Enum):
    PRIMITIVE_CRAFTED = "primitive_crafted"
    SCAVENGED = "scavenged"
    IMPROVISED = "improvised"

@dataclass
class MeleeWeaponItem:
    name: str
    category: WeaponCategory
    damage_type: str  # e.g., "slashing", "bludgeoning", "piercing"
    damage_range: str  # e.g., "Low", "Medium-High"
    durability: int  # Uses before break/repair (50-500)
    requirements: List[str]  # Crafting/scavenging needs
    weight_class: str  # "Light", "Medium", "Heavy" (affects fatigue)
    notes: str  # Realism, Phase One viability, tips

# =============================================================================
# Global Melee Weapons List (Exhaustive)
# =============================================================================

MELEE_WEAPONS: List[MeleeWeaponItem] = [
    # Primitive Crafted (Phase One focus - easy to make from wood/bone/stone)
    MeleeWeaponItem(
        name="Stone Axe",
        category=WeaponCategory.PRIMITIVE_CRAFTED,
        damage_type="slashing/bludgeoning",
        damage_range="Low-Medium",
        durability=120,
        requirements=["Stone head", "Wood handle", "Sinew or plant fiber binding"],
        weight_class="Medium",
        notes="Sharpen stone, lash to handle. Basis: Neolithic axe. Good for chopping/breaking skulls."
    ),
    MeleeWeaponItem(
        name="Bone Club",
        category=WeaponCategory.PRIMITIVE_CRAFTED,
        damage_type="bludgeoning",
        damage_range="Low",
        durability=80,
        requirements=["Large animal bone (deer/rabbit)", "Sinew wrap"],
        weight_class="Light",
        notes="Natural club shape. Basis: Prehistoric bone clubs. Quiet, reliable."
    ),
    MeleeWeaponItem(
        name="Wooden Spear",
        category=WeaponCategory.PRIMITIVE_CRAFTED,
        damage_type="piercing",
        damage_range="Medium (thrown)",
        durability=100,
        requirements=["Long straight wood shaft", "Stone/bone tip", "Sinew binding"],
        weight_class="Medium",
        notes="Fire-harden tip, bind point. Basis: Atlatl spear. Throwable or melee."
    ),
    MeleeWeaponItem(
        name="Flint Knife",
        category=WeaponCategory.PRIMITIVE_CRAFTED,
        damage_type="slashing/piercing",
        damage_range="Low",
        durability=60,
        requirements=["Flint/chert blade", "Bone/wood handle", "Sinew wrap"],
        weight_class="Light",
        notes="Knapped flint edge. Basis: Paleolithic knife. Skinning/stabbing."
    ),
    MeleeWeaponItem(
        name="War Club (Stone-Headed)",
        category=WeaponCategory.PRIMITIVE_CRAFTED,
        damage_type="bludgeoning",
        damage_range="Medium",
        durability=200,
        requirements=["Heavy wood club", "Stone head", "Sinew/glue"],
        weight_class="Heavy",
        notes="Groove wood, lash stone. Basis: Native American war club. Skull-crushing."
    ),
    MeleeWeaponItem(
        name="Atlatl Spear Thrower",
        category=WeaponCategory.PRIMITIVE_CRAFTED,
        damage_type="piercing (thrown)",
        damage_range="Medium-High",
        durability=150,
        requirements=["Wood atlatl board", "Bone hook", "Dart/spear"],
        weight_class="Medium",
        notes="Leverage for throwing spears farther. Basis: Prehistoric hunting tool."
    ),
    MeleeWeaponItem(
        name="Mace (Bone/Stone)",
        category=WeaponCategory.PRIMITIVE_CRAFTED,
        damage_type="bludgeoning",
        damage_range="Medium",
        durability=180,
        requirements=["Heavy bone/club", "Stone head", "Sinew"],
        weight_class="Heavy",
        notes="Weighted end for impact. Basis: Medieval mace. Armor-piercing."
    ),
    # Scavenged (Pre-apocalypse finds - hardware, sporting goods, military)
    MeleeWeaponItem(
        name="Baseball Bat",
        category=WeaponCategory.SCAVENGED,
        damage_type="bludgeoning",
        damage_range="Medium",
        durability=400,
        requirements=["Scavenge from sporting goods/home"],
        weight_class="Medium",
        notes="Aluminum or wood. Basis: Improvised club. High availability."
    ),
    MeleeWeaponItem(
        name="Crowbar",
        category=WeaponCategory.SCAVENGED,
        damage_type="bludgeoning/piercing",
        damage_range="Medium",
        durability=500,
        requirements=["Scavenge from hardware/construction"],
        weight_class="Medium",
        notes="Pry and strike. Basis: Classic zombie weapon. Leveraged force."
    ),
    MeleeWeaponItem(
        name="Fire Axe",
        category=WeaponCategory.SCAVENGED,
        damage_type="slashing/bludgeoning",
        damage_range="Medium-High",
        durability=350,
        requirements=["Scavenge from fire station/building"],
        weight_class="Heavy",
        notes="Heavy head for chopping. Basis: Firefighter axe. Skull-splitter."
    ),
    MeleeWeaponItem(
        name="Machete",
        category=WeaponCategory.SCAVENGED,
        damage_type="slashing",
        damage_range="Medium",
        durability=300,
        requirements=["Scavenge from hardware/garden store"],
        weight_class="Medium",
        notes="Long blade for chopping. Basis: Jungle survival tool. Good reach."
    ),
    MeleeWeaponItem(
        name="Hunting Knife",
        category=WeaponCategory.SCAVENGED,
        damage_type="slashing/piercing",
        damage_range="Low",
        durability=250,
        requirements=["Scavenge from sporting goods/home"],
        weight_class="Light",
        notes="Fixed blade. Basis: Standard hunting knife. Skinning/stabbing."
    ),
    MeleeWeaponItem(
        name="Tactical Tomahawk",
        category=WeaponCategory.SCAVENGED,
        damage_type="slashing/bludgeoning",
        damage_range="Medium",
        durability=400,
        requirements=["Scavenge from military/police/survival store"],
        weight_class="Medium",
        notes="Throwable axe. Basis: Modern tactical tomahawk."
    ),
    MeleeWeaponItem(
        name="Pipe Wrench",
        category=WeaponCategory.SCAVENGED,
        damage_type="bludgeoning",
        damage_range="Medium",
        durability=450,
        requirements=["Scavenge from hardware/plumbing"],
        weight_class="Heavy",
        notes="Heavy metal head. Basis: Improvised club. High impact."
    ),
    MeleeWeaponItem(
        name="Shovel",
        category=WeaponCategory.SCAVENGED,
        damage_type="bludgeoning/slashing",
        damage_range="Medium",
        durability=300,
        requirements=["Scavenge from hardware/garden"],
        weight_class="Heavy",
        notes="Digging + weapon. Basis: Trench warfare tool."
    ),
    # Improvised (Quick Phase One crafts from junk)
    MeleeWeaponItem(
        name="Broken Bottle Shank",
        category=WeaponCategory.IMPROVISED,
        damage_type="slashing/piercing",
        damage_range="Low",
        durability=20,
        requirements=["Glass bottle", "Tape/cloth wrap"],
        weight_class="Light",
        notes="Break bottle, wrap handle. Basis: Improvised shank. Fragile."
    ),
    MeleeWeaponItem(
        name="Metal Pipe Club",
        category=WeaponCategory.IMPROVISED,
        damage_type="bludgeoning",
        damage_range="Medium",
        durability=200,
        requirements=["Metal pipe (plumbing)"],
        weight_class="Medium",
        notes="Swing as club. Basis: Urban improvised weapon."
    ),
    MeleeWeaponItem(
        name="Chair Leg Club",
        category=WeaponCategory.IMPROVISED,
        damage_type="bludgeoning",
        damage_range="Low-Medium",
        durability=100,
        requirements=["Wooden chair leg"],
        weight_class="Light",
        notes="Break from furniture. Basis: Bar fight weapon."
    ),
    MeleeWeaponItem(
        name="Rebar Spear",
        category=WeaponCategory.IMPROVISED,
        damage_type="piercing",
        damage_range="Medium",
        durability=250,
        requirements=["Rebar", "Tape wrap"],
        weight_class="Medium",
        notes="Sharpen end. Basis: Urban spear. Throwable."
    ),
    MeleeWeaponItem(
        name="Brick in Sock",
        category=WeaponCategory.IMPROVISED,
        damage_type="bludgeoning",
        damage_range="Low",
        durability=50,
        requirements=["Brick", "Sock or cloth"],
        weight_class="Light",
        notes="Fill sock with brick. Basis: Prison improvised weapon."
    ),
    MeleeWeaponItem(
        name="Screwdriver Shank",
        category=WeaponCategory.IMPROVISED,
        damage_type="piercing",
        damage_range="Low",
        durability=80,
        requirements=["Large screwdriver", "Tape wrap"],
        weight_class="Light",
        notes="Wrap handle. Basis: Improvised stabber."
    ),
    MeleeWeaponItem(
        name="Chain Whip",
        category=WeaponCategory.IMPROVISED,
        damage_type="bludgeoning",
        damage_range="Medium",
        durability=150,
        requirements=["Chain", "Handle wrap"],
        weight_class="Medium",
        notes="Swing as whip. Basis: Improvised flail."
    ),
]

# =============================================================================
# Helper Functions
# =============================================================================

def filter_by_category(category: WeaponCategory) -> List[MeleeWeaponItem]:
    """Filter melee weapons by category."""
    return [weapon for weapon in MELEE_WEAPONS if weapon.category == category]

def simulate_crafting(expertise_effectiveness: float = 100.0, difficulty: int = 3) -> bool:
    """Simulate crafting success (random based on difficulty/expertise)."""
    success_chance = min(1.0, 0.7 + (expertise_effectiveness - 100) / 200 - (difficulty * 0.05))
    return random.random() < success_chance

def simulate_use_damage(weapon: MeleeWeaponItem, expertise_effectiveness: float = 100.0) -> str:
    """Simulate damage output (scaled by expertise)."""
    base_damage = weapon.damage_range
    if expertise_effectiveness > 150:
        return f"{base_damage} (high)"
    elif expertise_effectiveness > 100:
        return f"{base_damage} (medium)"
    else:
        return f"{base_damage} (low)"

# =============================================================================
# Example Usage
# =============================================================================

if __name__ == "__main__":
    # Example: Filter primitive crafted weapons
    primitive_weapons = filter_by_category(WeaponCategory.PRIMITIVE_CRAFTED)
    print(f"Primitive Crafted Melee Weapons ({len(primitive_weapons)}):")
    for weapon in primitive_weapons[:3]:  # First 3 for brevity
        print(f"- {weapon.name}: Damage {weapon.damage_type}, Durability {weapon.durability}")
    
    # Example: Craft simulation
    if simulate_crafting(150.0, 3):
        print("\nCrafting success!")
    else:
        print("\nCrafting failed - try higher expertise.")
    
    # Example: Damage simulation
    stone_axe = MELEE_WEAPONS[0]  # Stone Axe
    damage = simulate_use_damage(stone_axe, 200.0)
    print(f"\nDamage from {stone_axe.name} with high expertise: {damage}")