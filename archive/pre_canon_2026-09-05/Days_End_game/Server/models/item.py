from dataclasses import dataclass
from enum import Enum
from typing import Dict, List

class PropertyType(Enum):
    NUTRITIONAL = "nutritional"
    MEDICINAL = "medicinal"
    POISONOUS_TO_ALIENS = "poisonous_to_aliens"
    FIBER_UTILITY = "fiber_utility"
    INSECT_REPELLENT = "insect_repellent"
    WATER_RETENTION = "water_retention"
    # (Full from docs)

@dataclass
class PlantItem:
    name: str
    properties: Dict[PropertyType, str]
    cultivation_zones: List[int]
    ease: int

PLANTS = [
    PlantItem("Potato", {PropertyType.NUTRITIONAL: "80 kcal/100g, Vit C"}, [3,4,5,6,7], 2),
    PlantItem("Dandelion", {PropertyType.MEDICINAL: "Diuretic, liver support"}, [1,2,3,4,5,6,7,8,9], 1),
    # (Full ~50 from docs—add more as placeholders, e.g., "Cattail", "Nettle", etc.)
    # Gap: Complete with all 50+ entries for accuracy; currently ~5 as example.
]

# (Add other classes/lists: MushroomItem, MUSHROOMS, AnimalItem, ANIMALS, AssaultRifleItem, ASSAULT_RIFLES, etc.)
# Example for weapons
class WeaponCategory(Enum):
    PRIMITIVE_CRAFTED = "primitive_crafted"
    SCAVENGED = "scavenged"
    IMPROVISED = "improvised"

@dataclass
class MeleeWeaponItem:
    name: str
    category: WeaponCategory
    damage_type: str
    damage_range: str
    durability: int
    requirements: List[str]
    weight_class: str
    notes: str

MELEE_WEAPONS = [
    MeleeWeaponItem("Stone Axe", WeaponCategory.PRIMITIVE_CRAFTED, "slashing/bludgeoning", "Low-Medium", 120, ["Stone, wood"], "Medium", "Basic."),
    # (Full ~40 from docs)
]
# Gap: Expand all lists to exhaustive (e.g., ~60 assault rifles); use patterns from docs.