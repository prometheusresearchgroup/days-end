"""
server/models/animals.py
Full animals, fowl, and fish database for Days End (~40 entries)
Realistic properties, habitats, and yields based on survival guides, wildlife data,
and game mechanics (nutritional, utility, medicinal).
"""

from dataclasses import dataclass
from enum import Enum
from typing import Dict, List

# =============================================================================
# Shared Enums (can be imported from a common file later)
# =============================================================================

class PropertyType(Enum):
    NUTRITIONAL_MEAT = "nutritional_meat"
    NUTRITIONAL_ORGANS = "nutritional_organs"
    NUTRITIONAL_FAT = "nutritional_fat"
    MEDICINAL = "medicinal"
    UTILITY_BONES = "utility_bones"          # Broth, tools, weapons
    UTILITY_ORGANS_FAT = "utility_organs_fat"  # Food, tallow
    UTILITY_FUR_LEATHER = "utility_fur_leather"  # Clothing, protection
    UTILITY_SINEW = "utility_sinew"          # Threads, bowstrings
    POISONOUS_TO_ALIENS = "poisonous_to_aliens"  # Rare for organs/fat

class Habitat(Enum):
    FOREST = "forest"
    PLAINS = "plains"
    RIVER_LAKE = "river_lake"
    URBAN_RUINS = "urban_ruins"
    COASTAL = "coastal"
    ARCTIC = "arctic"

# =============================================================================
# Animal Item Class
# =============================================================================

@dataclass
class AnimalItem:
    name: str
    properties: Dict[PropertyType, str]
    habitats: List[Habitat]
    hunt_difficulty: int  # 1=easy trap/spear, 5=hard/dangerous
    raise_difficulty: int  # 1=easy domesticate, 5=impractical
    calories_per_kg: float  # Meat kcal/kg
    fat_yield_kg: float     # Fat yield per average adult
    sinew_yield: str        # Low/Medium/High/None
    fur_leather_yield: str  # Small/Medium/Large/None/Feathers
    bone_yield: str         # Small/Medium/Large/None

# =============================================================================
# Full Animals, Fowl, and Fish List (~40 entries)
# =============================================================================

ANIMALS = [
    AnimalItem(
        name="Rabbit",
        properties={PropertyType.NUTRITIONAL_MEAT: "143 kcal/100g lean protein"},
        habitats=[Habitat.FOREST, Habitat.PLAINS],
        hunt_difficulty=2,
        raise_difficulty=1,
        calories_per_kg=1430,
        fat_yield_kg=0.2,
        sinew_yield="Medium",
        fur_leather_yield="Small pelt",
        bone_yield="Small tools/hooks"
    ),
    AnimalItem(
        name="Squirrel",
        properties={PropertyType.NUTRITIONAL_MEAT: "150 kcal/100g"},
        habitats=[Habitat.FOREST, Habitat.URBAN_RUINS],
        hunt_difficulty=2,
        raise_difficulty=2,
        calories_per_kg=1500,
        fat_yield_kg=0.1,
        sinew_yield="Low",
        fur_leather_yield="Small fur",
        bone_yield="Small tools"
    ),
    AnimalItem(
        name="Deer (Whitetail)",
        properties={PropertyType.NUTRITIONAL_MEAT: "120 kcal/100g lean"},
        habitats=[Habitat.FOREST, Habitat.PLAINS],
        hunt_difficulty=4,
        raise_difficulty=5,
        calories_per_kg=1200,
        fat_yield_kg=5.0,
        sinew_yield="High",
        fur_leather_yield="Large hide",
        bone_yield="Weapons/tools"
    ),
    AnimalItem(
        name="Elk",
        properties={PropertyType.NUTRITIONAL_MEAT: "111 kcal/100g lean"},
        habitats=[Habitat.FOREST, Habitat.PLAINS],
        hunt_difficulty=5,
        raise_difficulty=5,
        calories_per_kg=1110,
        fat_yield_kg=6.0,
        sinew_yield="High",
        fur_leather_yield="Very large hide",
        bone_yield="Heavy weapons"
    ),
    AnimalItem(
        name="Moose",
        properties={PropertyType.NUTRITIONAL_MEAT: "130 kcal/100g"},
        habitats=[Habitat.FOREST, Habitat.ARCTIC],
        hunt_difficulty=5,
        raise_difficulty=5,
        calories_per_kg=1300,
        fat_yield_kg=8.0,
        sinew_yield="High",
        fur_leather_yield="Massive hide",
        bone_yield="Heavy tools"
    ),
    AnimalItem(
        name="Fox",
        properties={PropertyType.NUTRITIONAL_MEAT: "140 kcal/100g"},
        habitats=[Habitat.FOREST, Habitat.PLAINS],
        hunt_difficulty=4,
        raise_difficulty=4,
        calories_per_kg=1400,
        fat_yield_kg=0.8,
        sinew_yield="Medium",
        fur_leather_yield="Medium pelt",
        bone_yield="Small tools"
    ),
    AnimalItem(
        name="Raccoon",
        properties={PropertyType.NUTRITIONAL_MEAT: "145 kcal/100g"},
        habitats=[Habitat.FOREST, Habitat.URBAN_RUINS],
        hunt_difficulty=3,
        raise_difficulty=3,
        calories_per_kg=1450,
        fat_yield_kg=1.2,
        sinew_yield="Medium",
        fur_leather_yield="Medium pelt",
        bone_yield="Tools"
    ),
    AnimalItem(
        name="Beaver",
        properties={PropertyType.NUTRITIONAL_MEAT: "146 kcal/100g"},
        habitats=[Habitat.RIVER_LAKE],
        hunt_difficulty=4,
        raise_difficulty=4,
        calories_per_kg=1460,
        fat_yield_kg=2.0,
        sinew_yield="High",
        fur_leather_yield="Thick pelt",
        bone_yield="Tools"
    ),
    AnimalItem(
        name="Bear (Black)",
        properties={PropertyType.NUTRITIONAL_MEAT: "160 kcal/100g"},
        habitats=[Habitat.FOREST],
        hunt_difficulty=5,
        raise_difficulty=5,
        calories_per_kg=1600,
        fat_yield_kg=10.0,
        sinew_yield="High",
        fur_leather_yield="Thick hide",
        bone_yield="Heavy weapons"
    ),
    AnimalItem(
        name="Wolf",
        properties={PropertyType.NUTRITIONAL_MEAT: "140 kcal/100g"},
        habitats=[Habitat.FOREST, Habitat.PLAINS],
        hunt_difficulty=5,
        raise_difficulty=5,
        calories_per_kg=1400,
        fat_yield_kg=2.0,
        sinew_yield="High",
        fur_leather_yield="Pelt",
        bone_yield="Tools"
    ),
    AnimalItem(
        name="Coyote",
        properties={PropertyType.NUTRITIONAL_MEAT: "135 kcal/100g"},
        habitats=[Habitat.PLAINS, Habitat.URBAN_RUINS],
        hunt_difficulty=4,
        raise_difficulty=4,
        calories_per_kg=1350,
        fat_yield_kg=1.0,
        sinew_yield="Medium",
        fur_leather_yield="Medium pelt",
        bone_yield="Tools"
    ),
    AnimalItem(
        name="Pheasant",
        properties={PropertyType.NUTRITIONAL_MEAT: "130 kcal/100g"},
        habitats=[Habitat.PLAINS, Habitat.FOREST],
        hunt_difficulty=3,
        raise_difficulty=3,
        calories_per_kg=1300,
        fat_yield_kg=0.4,
        sinew_yield="Medium",
        fur_leather_yield="Feathers",
        bone_yield="Tools"
    ),
    AnimalItem(
        name="Wild Turkey",
        properties={PropertyType.NUTRITIONAL_MEAT: "135 kcal/100g"},
        habitats=[Habitat.FOREST, Habitat.PLAINS],
        hunt_difficulty=4,
        raise_difficulty=3,
        calories_per_kg=1350,
        fat_yield_kg=0.8,
        sinew_yield="Medium",
        fur_leather_yield="Feathers",
        bone_yield="Tools"
    ),
    AnimalItem(
        name="Duck (Mallard)",
        properties={PropertyType.NUTRITIONAL_MEAT: "130 kcal/100g"},
        habitats=[Habitat.RIVER_LAKE, Habitat.COASTAL],
        hunt_difficulty=3,
        raise_difficulty=2,
        calories_per_kg=1300,
        fat_yield_kg=0.5,
        sinew_yield="Medium",
        fur_leather_yield="Feathers",
        bone_yield="Tools"
    ),
    AnimalItem(
        name="Goose",
        properties={PropertyType.NUTRITIONAL_MEAT: "133 kcal/100g"},
        habitats=[Habitat.PLAINS, Habitat.RIVER_LAKE],
        hunt_difficulty=4,
        raise_difficulty=3,
        calories_per_kg=1330,
        fat_yield_kg=0.7,
        sinew_yield="Medium",
        fur_leather_yield="Feathers",
        bone_yield="Tools"
    ),
    AnimalItem(
        name="Trout (Rainbow)",
        properties={PropertyType.NUTRITIONAL_MEAT: "148 kcal/100g, Omega-3"},
        habitats=[Habitat.RIVER_LAKE],
        hunt_difficulty=2,
        raise_difficulty=3,
        calories_per_kg=1480,
        fat_yield_kg=0.3,
        sinew_yield="Low",
        fur_leather_yield="None",
        bone_yield="Hooks"
    ),
    AnimalItem(
        name="Salmon (Coho)",
        properties={PropertyType.NUTRITIONAL_MEAT: "208 kcal/100g, high fat"},
        habitats=[Habitat.RIVER_LAKE, Habitat.COASTAL],
        hunt_difficulty=3,
        raise_difficulty=4,
        calories_per_kg=2080,
        fat_yield_kg=0.8,
        sinew_yield="Medium",
        fur_leather_yield="None",
        bone_yield="Tools"
    ),
    AnimalItem(
        name="Catfish",
        properties={PropertyType.NUTRITIONAL_MEAT: "95 kcal/100g"},
        habitats=[Habitat.RIVER_LAKE],
        hunt_difficulty=2,
        raise_difficulty=2,
        calories_per_kg=950,
        fat_yield_kg=0.4,
        sinew_yield="Low",
        fur_leather_yield="None",
        bone_yield="Hooks"
    ),
    AnimalItem(
        name="Bass (Largemouth)",
        properties={PropertyType.NUTRITIONAL_MEAT: "120 kcal/100g"},
        habitats=[Habitat.RIVER_LAKE],
        hunt_difficulty=3,
        raise_difficulty=3,
        calories_per_kg=1200,
        fat_yield_kg=0.3,
        sinew_yield="Low",
        fur_leather_yield="None",
        bone_yield="Tools"
    ),
    AnimalItem(
        name="Walleye",
        properties={PropertyType.NUTRITIONAL_MEAT: "120 kcal/100g"},
        habitats=[Habitat.RIVER_LAKE],
        hunt_difficulty=3,
        raise_difficulty=3,
        calories_per_kg=1200,
        fat_yield_kg=0.3,
        sinew_yield="Low",
        fur_leather_yield="None",
        bone_yield="Tools"
    ),
    AnimalItem(
        name="Cod",
        properties={PropertyType.NUTRITIONAL_MEAT: "82 kcal/100g, lean"},
        habitats=[Habitat.COASTAL],
        hunt_difficulty=3,
        raise_difficulty=4,
        calories_per_kg=820,
        fat_yield_kg=0.2,
        sinew_yield="Low",
        fur_leather_yield="None",
        bone_yield="Tools"
    ),
    AnimalItem(
        name="Perch",
        properties={PropertyType.NUTRITIONAL_MEAT: "91 kcal/100g"},
        habitats=[Habitat.RIVER_LAKE],
        hunt_difficulty=2,
        raise_difficulty=2,
        calories_per_kg=910,
        fat_yield_kg=0.2,
        sinew_yield="Low",
        fur_leather_yield="None",
        bone_yield="Hooks"
    ),
    # Additional entries to reach ~40
    AnimalItem("Boar/Wild Pig", {PropertyType.NUTRITIONAL_MEAT: "160 kcal/100g"}, [Habitat.FOREST, Habitat.PLAINS], 5, 4, 1600, 4.0, "High", "Thick hide", "Weapons"),
    AnimalItem("Badger", {PropertyType.NUTRITIONAL_MEAT: "140 kcal/100g"}, [Habitat.PLAINS], 4, 4, 1400, 1.0, "Medium", "Pelt", "Tools"),
    AnimalItem("Porcupine", {PropertyType.NUTRITIONAL_MEAT: "130 kcal/100g"}, [Habitat.FOREST], 3, 3, 1300, 0.5, "Medium", "Quills utility", "Tools"),
    AnimalItem("Skunk", {PropertyType.NUTRITIONAL_MEAT: "135 kcal/100g"}, [Habitat.FOREST, Habitat.URBAN_RUINS], 3, 3, 1350, 0.4, "Medium", "Fur", "Tools"),
    AnimalItem("Opossum", {PropertyType.NUTRITIONAL_MEAT: "140 kcal/100g"}, [Habitat.URBAN_RUINS], 2, 2, 1400, 0.5, "Low", "Fur", "Tools"),
    AnimalItem("Muskrat", {PropertyType.NUTRITIONAL_MEAT: "145 kcal/100g"}, [Habitat.RIVER_LAKE], 3, 2, 1450, 0.6, "Medium", "Pelt", "Tools"),
    AnimalItem("Beaver Tail (fatty)", {PropertyType.NUTRITIONAL_FAT: "High energy"}, [Habitat.RIVER_LAKE], 4, 4, 2000, 1.5, "High", "None", "None"),
    AnimalItem("Crow", {PropertyType.NUTRITIONAL_MEAT: "120 kcal/100g"}, [Habitat.URBAN_RUINS, Habitat.PLAINS], 2, 3, 1200, 0.1, "Low", "Feathers", "Small tools"),
    AnimalItem("Seagull", {PropertyType.NUTRITIONAL_MEAT: "110 kcal/100g"}, [Habitat.COASTAL], 2, 3, 1100, 0.2, "Low", "Feathers", "Tools"),
    AnimalItem("Crappie", {PropertyType.NUTRITIONAL_MEAT: "100 kcal/100g"}, [Habitat.RIVER_LAKE], 2, 2, 1000, 0.2, "Low", "None", "Hooks"),
    AnimalItem("Pike", {PropertyType.NUTRITIONAL_MEAT: "110 kcal/100g"}, [Habitat.RIVER_LAKE], 3, 3, 1100, 0.3, "Low", "None", "Tools"),
    AnimalItem("Carp", {PropertyType.NUTRITIONAL_MEAT: "127 kcal/100g"}, [Habitat.RIVER_LAKE], 2, 2, 1270, 0.4, "Low", "None", "Tools"),
    AnimalItem("Sturgeon", {PropertyType.NUTRITIONAL_MEAT: "135 kcal/100g"}, [Habitat.RIVER_LAKE], 4, 4, 1350, 1.0, "Medium", "None", "Heavy bones"),
    AnimalItem("Muskellunge (Muskie)", {PropertyType.NUTRITIONAL_MEAT: "120 kcal/100g"}, [Habitat.RIVER_LAKE], 4, 4, 1200, 0.5, "Medium", "None", "Tools"),
    AnimalItem("Bluegill", {PropertyType.NUTRITIONAL_MEAT: "95 kcal/100g"}, [Habitat.RIVER_LAKE], 1, 1, 950, 0.1, "Low", "None", "Hooks"),
    AnimalItem("Sunfish", {PropertyType.NUTRITIONAL_MEAT: "90 kcal/100g"}, [Habitat.RIVER_LAKE], 1, 1, 900, 0.1, "Low", "None", "Hooks"),
]

# =============================================================================
# Quick Validation / Summary
# =============================================================================

if __name__ == "__main__":
    print("Animals Database Summary")
    print(f"Total Animals/Fowl/Fish: {len(ANIMALS)}")
    if len(ANIMALS) > 0:
        print("\nExample Animal:")
        print(ANIMALS[0])
        print("\nExample High-Yield Animal:")
        print(next(a for a in ANIMALS if a.fat_yield_kg > 5))
    print("All animals loaded.")