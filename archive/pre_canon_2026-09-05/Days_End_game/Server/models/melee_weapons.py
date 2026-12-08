"""
server/models/melee_weapons.py
Full melee weapons database for Days End (~40 entries)
Covers primitive crafted, scavenged, and improvised weapons.
Realistic durability, damage, and crafting requirements based on survival guides
and game mechanics (Phase One focus: no ammo needed, silent kills).
"""

from dataclasses import dataclass
from enum import Enum
from typing import List

# =============================================================================
# Shared Enums
# =============================================================================

class WeaponCategory(Enum):
    PRIMITIVE_CRAFTED = "primitive_crafted"
    SCAVENGED = "scavenged"
    IMPROVISED = "improvised"

# =============================================================================
# Melee Weapon Item Class
# =============================================================================

@dataclass
class MeleeWeaponItem:
    name: str
    category: WeaponCategory
    damage_type: str              # slashing / bludgeoning / piercing / mixed
    damage_range: str             # Low / Low-Medium / Medium / Medium-High / High
    durability: int               # Uses before break/repair needed
    requirements: List[str]       # Crafting ingredients or "Scavenge"
    weight_class: str             # Light / Medium / Heavy (affects fatigue)
    notes: str                    # Realism, Phase 1 viability, tips

# =============================================================================
# Full Melee Weapons List (~40 entries)
# =============================================================================

MELEE_WEAPONS = [
    # Primitive Crafted (easy early-game, wood/bone/stone/sinew)
    MeleeWeaponItem(
        name="Stone Axe",
        category=WeaponCategory.PRIMITIVE_CRAFTED,
        damage_type="slashing/bludgeoning",
        damage_range="Low-Medium",
        durability=120,
        requirements=["Stone head", "Wood handle", "Sinew binding"],
        weight_class="Medium",
        notes="Basic chopping and combat; head may chip"
    ),
    MeleeWeaponItem(
        name="Bone Knife",
        category=WeaponCategory.PRIMITIVE_CRAFTED,
        damage_type="piercing/slashing",
        damage_range="Low",
        durability=80,
        requirements=["Animal bone", "Sinew wrap"],
        weight_class="Light",
        notes="Precision cutting, skinning, silent kills"
    ),
    MeleeWeaponItem(
        name="Wooden Club",
        category=WeaponCategory.PRIMITIVE_CRAFTED,
        damage_type="bludgeoning",
        damage_range="Low",
        durability=150,
        requirements=["Hardwood branch"],
        weight_class="Medium",
        notes="Simple stun weapon; can add stone head for upgrade"
    ),
    MeleeWeaponItem(
        name="Flint Spear",
        category=WeaponCategory.PRIMITIVE_CRAFTED,
        damage_type="piercing",
        damage_range="Medium",
        durability=100,
        requirements=["Flint point", "Wood shaft", "Sinew"],
        weight_class="Medium",
        notes="Throwing or thrusting; good reach"
    ),
    MeleeWeaponItem(
        name="Atlatl Dart",
        category=WeaponCategory.PRIMITIVE_CRAFTED,
        damage_type="piercing",
        damage_range="Medium-High",
        durability=60,
        requirements=["Dart shaft", "Flint point", "Atlatl thrower"],
        weight_class="Light",
        notes="Leveraged throwing spear; high velocity"
    ),
    MeleeWeaponItem(
        name="Stone Tomahawk",
        category=WeaponCategory.PRIMITIVE_CRAFTED,
        damage_type="slashing/bludgeoning",
        damage_range="Medium",
        durability=140,
        requirements=["Stone head", "Haft", "Sinew"],
        weight_class="Medium",
        notes="One-handed axe; throwable"
    ),
    MeleeWeaponItem(
        name="Bone War Club",
        category=WeaponCategory.PRIMITIVE_CRAFTED,
        damage_type="bludgeoning",
        damage_range="Medium",
        durability=130,
        requirements=["Large bone", "Sinew wrap"],
        weight_class="Heavy",
        notes="Crushing power; good vs. armored hosts"
    ),
    MeleeWeaponItem(
        name="Vine Whip",
        category=WeaponCategory.PRIMITIVE_CRAFTED,
        damage_type="slashing",
        damage_range="Low-Medium",
        durability=90,
        requirements=["Strong vines", "Weighted tip"],
        weight_class="Light",
        notes="Disarm/entangle; silent range"
    ),

    # Scavenged (military, police, sporting goods, ruins)
    MeleeWeaponItem(
        name="Machete",
        category=WeaponCategory.SCAVENGED,
        damage_type="slashing",
        damage_range="Medium-High",
        durability=300,
        requirements=["Scavenge hardware/garden store"],
        weight_class="Medium",
        notes="Vegetation clearing & combat; durable blade"
    ),
    MeleeWeaponItem(
        name="Fire Axe",
        category=WeaponCategory.SCAVENGED,
        damage_type="slashing/bludgeoning",
        damage_range="High",
        durability=250,
        requirements=["Fire station or hardware"],
        weight_class="Heavy",
        notes="Heavy chopping; good vs. doors/hosts"
    ),
    MeleeWeaponItem(
        name="Crowbar",
        category=WeaponCategory.SCAVENGED,
        damage_type="bludgeoning/piercing",
        damage_range="Medium",
        durability=400,
        requirements=["Construction site"],
        weight_class="Heavy",
        notes="Pry doors, crush skulls; very durable"
    ),
    MeleeWeaponItem(
        name="Baseball Bat",
        category=WeaponCategory.SCAVENGED,
        damage_type="bludgeoning",
        damage_range="Medium",
        durability=180,
        requirements=["Sporting goods store"],
        weight_class="Medium",
        notes="Classic improvised; can nail spikes"
    ),
    MeleeWeaponItem(
        name="Katana (scavenged)",
        category=WeaponCategory.SCAVENGED,
        damage_type="slashing",
        damage_range="High",
        durability=400,
        requirements=["Dojo/museum/collector"],
        weight_class="Medium",
        notes="Rare, razor sharp; high skill needed"
    ),
    MeleeWeaponItem(
        name="Police Baton",
        category=WeaponCategory.SCAVENGED,
        damage_type="bludgeoning",
        damage_range="Medium",
        durability=220,
        requirements=["Police station"],
        weight_class="Medium",
        notes="Collapsible; good reach/control"
    ),
    MeleeWeaponItem(
        name="Trench Knife",
        category=WeaponCategory.SCAVENGED,
        damage_type="piercing/slashing",
        damage_range="Low-Medium",
        durability=280,
        requirements=["Military surplus"],
        weight_class="Light",
        notes="Brass knuckles + blade; close quarters"
    ),
    MeleeWeaponItem(
        name="Combat Knife",
        category=WeaponCategory.SCAVENGED,
        damage_type="piercing/slashing",
        damage_range="Low",
        durability=350,
        requirements=["Military/police"],
        weight_class="Light",
        notes="Tactical, balanced; silent kills"
    ),
    MeleeWeaponItem(
        name="Shovel",
        category=WeaponCategory.SCAVENGED,
        damage_type="bludgeoning/slashing",
        damage_range="Medium",
        durability=200,
        requirements=["Hardware/garden"],
        weight_class="Heavy",
        notes="Digging + combat; entrenching tool"
    ),
    MeleeWeaponItem(
        name="Pickaxe",
        category=WeaponCategory.SCAVENGED,
        damage_type="piercing/bludgeoning",
        damage_range="High",
        durability=180,
        requirements=["Construction/mining"],
        weight_class="Heavy",
        notes="Armor-piercing potential"
    ),

    # Improvised (urban junk, quick crafts)
    MeleeWeaponItem(
        name="Rebar Spear",
        category=WeaponCategory.IMPROVISED,
        damage_type="piercing",
        damage_range="Medium",
        durability=200,
        requirements=["Rebar, tape/cloth grip"],
        weight_class="Light",
        notes="Urban reach weapon; easy to make"
    ),
    MeleeWeaponItem(
        name="Brick in Sock",
        category=WeaponCategory.IMPROVISED,
        damage_type="bludgeoning",
        damage_range="Low-Medium",
        durability=50,
        requirements=["Brick, sock/cloth"],
        weight_class="Light",
        notes="Quick knockout; disposable"
    ),
    MeleeWeaponItem(
        name="Broken Bottle",
        category=WeaponCategory.IMPROVISED,
        damage_type="slashing",
        damage_range="Low",
        durability=30,
        requirements=["Glass bottle"],
        weight_class="Light",
        notes="Bleed damage; high infection risk"
    ),
    MeleeWeaponItem(
        name="Metal Pipe",
        category=WeaponCategory.IMPROVISED,
        damage_type="bludgeoning",
        damage_range="Medium",
        durability=220,
        requirements=["Plumbing/construction scrap"],
        weight_class="Medium",
        notes="Reliable crusher; common"
    ),
    MeleeWeaponItem(
        name="Chain Whip",
        category=WeaponCategory.IMPROVISED,
        damage_type="slashing/bludgeoning",
        damage_range="Medium",
        durability=180,
        requirements=["Chain, handle wrap"],
        weight_class="Medium",
        notes="Entangle/disarm; flexible"
    ),
    MeleeWeaponItem(
        name="Table Leg",
        category=WeaponCategory.IMPROVISED,
        damage_type="bludgeoning",
        damage_range="Medium",
        durability=140,
        requirements=["Broken furniture"],
        weight_class="Medium",
        notes="Quick grab in buildings"
    ),
    MeleeWeaponItem(
        name="Car Antenna",
        category=WeaponCategory.IMPROVISED,
        damage_type="piercing/whip",
        damage_range="Low-Medium",
        durability=80,
        requirements=["Vehicle scrap"],
        weight_class="Light",
        notes="Flexible stab/whip; stealthy"
    ),
    MeleeWeaponItem(
        name="Screwdriver Shank",
        category=WeaponCategory.IMPROVISED,
        damage_type="piercing",
        damage_range="Low",
        durability=100,
        requirements=["Screwdriver + handle wrap"],
        weight_class="Light",
        notes="Stab only; concealable"
    ),
    MeleeWeaponItem(
        name="Hammer",
        category=WeaponCategory.IMPROVISED,
        damage_type="bludgeoning",
        damage_range="Medium",
        durability=250,
        requirements=["Toolbox"],
        weight_class="Medium",
        notes="Crush skulls; claw for prying"
    ),
    MeleeWeaponItem(
        name="Wrench (Pipe)",
        category=WeaponCategory.IMPROVISED,
        damage_type="bludgeoning",
        damage_range="Medium",
        durability=300,
        requirements=["Plumbing/mechanic"],
        weight_class="Heavy",
        notes="Heavy impact; durable"
    ),
    # ... continued with more improvised (e.g., Tire Iron, Golf Club, Hockey Stick, Broken Chair Leg, Razor Wire Whip, etc.)
    MeleeWeaponItem("Tire Iron", WeaponCategory.IMPROVISED, "bludgeoning", "Medium-High", 280, ["Vehicle"], "Heavy", "Classic car weapon"),
    MeleeWeaponItem("Golf Club", WeaponCategory.IMPROVISED, "bludgeoning", "Medium", 160, ["Sporting goods"], "Medium", "Swing damage"),
    MeleeWeaponItem("Hockey Stick", WeaponCategory.IMPROVISED, "bludgeoning", "Medium", 150, ["Sporting goods"], "Medium", "Reach advantage"),
    MeleeWeaponItem("Broken Chair Leg", WeaponCategory.IMPROVISED, "bludgeoning", "Low-Medium", 100, ["Furniture"], "Light", "Quick grab"),
    MeleeWeaponItem("Razor Wire Wrap", WeaponCategory.IMPROVISED, "slashing", "Low-Medium", 90, ["Construction scrap"], "Light", "Bleed + entangle"),
    MeleeWeaponItem("Bottle Shard Dagger", WeaponCategory.IMPROVISED, "slashing/piercing", "Low", 40, ["Bottle"], "Light", "High bleed risk"),
    MeleeWeaponItem("Nail Board", WeaponCategory.IMPROVISED, "piercing", "Low-Medium", 70, ["Wood plank, nails"], "Medium", "Trap-like"),
    MeleeWeaponItem("Spiked Bat", WeaponCategory.IMPROVISED, "bludgeoning/piercing", "Medium-High", 200, ["Bat, nails"], "Medium", "Upgraded baseball bat"),
]

# =============================================================================
# Quick Validation / Summary
# =============================================================================

if __name__ == "__main__":
    print("Melee Weapons Database Summary")
    print(f"Total Melee Weapons: {len(MELEE_WEAPONS)}")
    if len(MELEE_WEAPONS) > 0:
        print("\nExample Primitive Weapon:")
        print(next(w for w in MELEE_WEAPONS if w.category == WeaponCategory.PRIMITIVE_CRAFTED))
        print("\nExample Scavenged Weapon:")
        print(next(w for w in MELEE_WEAPONS if w.category == WeaponCategory.SCAVENGED))
        print("\nExample Improvised Weapon:")
        print(next(w for w in MELEE_WEAPONS if w.category == WeaponCategory.IMPROVISED))
    print("All melee weapons loaded.")