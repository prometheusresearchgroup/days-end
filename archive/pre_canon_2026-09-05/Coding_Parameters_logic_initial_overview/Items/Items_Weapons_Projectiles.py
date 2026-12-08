"""
Days End - Reusable Projectile Weapons Item List Script
This script catalogs an exhaustive list of bows, crossbows, and slingshots with reusable projectiles.
Each weapon includes power (draw weight or equivalent), effective range, ammo type, crafting requirements, and notes for game integration.
Weapons are craftable in Phase One from survival materials; ammo reusable (craft arrows/bolts/stones).

Structure:
- ReusableProjectileWeaponItem class: Core stats.
- Global REUSABLE_WEAPONS list: Exhaustive ~40+ models/variants (primitive-crafted, scavenged).
- AMMO_TYPES list: Reusable projectiles (arrows, bolts, stones).
- Helper functions: Filter by type, simulate crafting/use (success based on expertise/difficulty), ammo crafting.

Data realistic: Primitive bows from wood/sinew, modern scavenged. Reusable ammo drives crafting loop.
Phase One: Craft bows for hunting; later: Essential for alien combat (ranged without scarce bullets).
"""

from typing import List, Dict, Optional
from dataclasses import dataclass
from enum import Enum
import random

class WeaponType(Enum):
    BOW = "bow"
    CROSSBOW = "crossbow"
    SLINGSHOT = "slingshot"

class AmmoType(Enum):
    ARROW = "arrow"
    BOLT = "bolt"
    STONE = "stone"
    SLING_BULLET = "sling_bullet"

@dataclass
class ReusableProjectileWeaponItem:
    name: str
    weapon_type: WeaponType
    draw_weight_power: str  # e.g., "40-50 lbs" for bows, "150-200 lbs" for crossbows
    effective_range: str  # e.g., "30-50m"
    ammo_type: AmmoType
    requirements: List[str]  # Crafting ingredients (e.g., ["yew wood", "sinew"])
    durability: int  # Uses before repair/break (100-500)
    notes: str  # Crafting tips, realism, variants

@dataclass
class AmmoItem:
    name: str
    ammo_type: AmmoType
    requirements: List[str]  # e.g., ["wood shaft", "bone tip"]
    damage_bonus: str  # e.g., "Medium piercing"
    craft_difficulty: int  # 1-5
    notes: str

# =============================================================================
# Global Reusable Projectile Weapons List (Exhaustive)
# =============================================================================

REUSABLE_WEAPONS: List[ReusableProjectileWeaponItem] = [
    # Bows (Primitive to Scavenged)
    ReusableProjectileWeaponItem(
        name="Selfbow (Primitive)",
        weapon_type=WeaponType.BOW,
        draw_weight_power="20-40 lbs",
        effective_range="20-40m",
        ammo_type=AmmoType.ARROW,
        requirements=["Straight wood branch (yew/ash)", "Plant fiber string"],
        durability=150,
        notes="Carve/strip wood, twist string. Basis: Neolithic selfbow. Easy Phase One craft."
    ),
    ReusableProjectileWeaponItem(
        name="Longbow",
        weapon_type=WeaponType.BOW,
        draw_weight_power="50-80 lbs",
        effective_range="40-70m",
        ammo_type=AmmoType.ARROW,
        requirements=["Long yew/elm stave", "Strong sinew string"],
        durability=300,
        notes="Season wood 1 month. Basis: English longbow. High power, slow reload."
    ),
    ReusableProjectileWeaponItem(
        name="Recurve Bow",
        weapon_type=WeaponType.BOW,
        draw_weight_power="40-60 lbs",
        effective_range="35-60m",
        ammo_type=AmmoType.ARROW,
        requirements=["Laminated wood/horn limbs", "Sinew backing", "Horn tips"],
        durability=250,
        notes="Glue laminate, back with sinew. Basis: Mongolian recurve. Compact power."
    ),
    ReusableProjectileWeaponItem(
        name="Compound Bow (Scavenged)",
        weapon_type=WeaponType.BOW,
        draw_weight_power="50-70 lbs (let-off 70%)",
        effective_range="40-80m",
        ammo_type=AmmoType.ARROW,
        requirements=["Scavenge from sporting goods"],
        durability=400,
        notes="Cam system reduces hold weight. Modern hunting standard, cables wear."
    ),
    ReusableProjectileWeaponItem(
        name="Takedown Recurve Bow",
        weapon_type=WeaponType.BOW,
        draw_weight_power="35-55 lbs",
        effective_range="30-55m",
        ammo_type=AmmoType.ARROW,
        requirements=["Riser block", "Limbs (wood/fiberglass)", "String"],
        durability=350,
        notes="Disassembles for storage. Basis: Modern survival bow."
    ),
    # Crossbows (Primitive to Modern)
    ReusableProjectileWeaponItem(
        name="Primitive Crossbow",
        weapon_type=WeaponType.CROSSBOW,
        draw_weight_power="80-120 lbs",
        effective_range="25-45m",
        ammo_type=AmmoType.BOLT,
        requirements=["Wood prod/bowstave", "Ash tiller", "Sinew string", "Nut trigger"],
        durability=200,
        notes="Carve tiller, attach prod. Basis: Medieval repeating crossbow. Slow reload."
    ),
    ReusableProjectileWeaponItem(
        name="Recurve Crossbow",
        weapon_type=WeaponType.CROSSBOW,
        draw_weight_power="120-180 lbs",
        effective_range="35-60m",
        ammo_type=AmmoType.BOLT,
        requirements=["Fiberglass/wood recurved prod", "Aluminum stock", "String"],
        durability=300,
        notes="Scavenge or craft prod. Basis: Hunting crossbow. Accurate, powerful."
    ),
    ReusableProjectileWeaponItem(
        name="Compound Crossbow",
        weapon_type=WeaponType.CROSSBOW,
        draw_weight_power="150-220 lbs (let-off 80%)",
        effective_range="45-80m",
        ammo_type=AmmoType.BOLT,
        requirements=["Scavenge from sporting goods"],
        durability=450,
        notes="Cam system. Modern hunting, quiet/powerful."
    ),
    ReusableProjectileWeaponItem(
        name="Pistol Crossbow",
        weapon_type=WeaponType.CROSSBOW,
        draw_weight_power="50-80 lbs",
        effective_range="15-30m",
        ammo_type=AmmoType.BOLT,
        requirements=["Short prod", "Compact stock"],
        durability=150,
        notes="Hand-cocked. Basis: Survival pistol crossbow. Close-range."
    ),
    # Slingshots (Primitive to Modern)
    ReusableProjectileWeaponItem(
        name="Primitive Slingshot",
        weapon_type=WeaponType.SLINGSHOT,
        draw_weight_power="10-20 lbs equivalent",
        effective_range="20-40m",
        ammo_type=AmmoType.STONE,
        requirements=["Forked branch (Y-shape)", "Sinew/plant fiber pouch"],
        durability=100,
        notes="Carve fork, tie pouch. Basis: Simple slingshot. Stones as ammo."
    ),
    ReusableProjectileWeaponItem(
        name="Modern Slingshot (Forked)",
        weapon_type=WeaponType.SLINGSHOT,
        draw_weight_power="20-40 lbs equivalent",
        effective_range="30-60m",
        ammo_type=AmmoType.SLING_BULLET,
        requirements=["Scavenge aluminum fork", "Rubber tubing"],
        durability=200,
        notes="Tubular bands. Basis: Hunting slingshot. Steel BBs/stones."
    ),
    ReusableProjectileWeaponItem(
        name="Wrist-Braced Slingshot",
        weapon_type=WeaponType.SLINGSHOT,
        draw_weight_power="25-50 lbs equivalent",
        effective_range="35-70m",
        ammo_type=AmmoType.STONE,
        requirements=["Fork + wrist brace (wood)", "Strong sinew bands"],
        durability=180,
        notes="Added stability. Basis: Advanced survival slingshot."
    ),
    ReusableProjectileWeaponItem(
        name="Compound Slingshot",
        weapon_type=WeaponType.SLINGSHOT,
        draw_weight_power="40-60 lbs equivalent",
        effective_range="50-80m",
        ammo_type=AmmoType.SLING_BULLET,
        requirements=["Scavenge compound model"],
        durability=300,
        notes="Lever system. Rare scavenged. High power."
    ),
    # More Variants (Exhaustive Fill)
    ReusableProjectileWeaponItem(
        name="Shortbow",
        weapon_type=WeaponType.BOW,
        draw_weight_power="30-50 lbs",
        effective_range="25-45m",
        ammo_type=AmmoType.ARROW,
        requirements=["Shorter stave", "Plant fiber"],
        durability=200,
        notes="Compact for close quarters. Basis: Survival shortbow."
    ),
    ReusableProjectileWeaponItem(
        name="Asymmetrical Bow",
        weapon_type=WeaponType.BOW,
        draw_weight_power="35-55 lbs",
        effective_range="30-50m",
        ammo