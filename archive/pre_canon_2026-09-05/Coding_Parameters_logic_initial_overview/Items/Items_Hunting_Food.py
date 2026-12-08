"""
Days End - Phase One Animals, Fowl, and Fish Item List Script
This script catalogs animals, fowl, and fish as in-game items with realistic properties.
Each item is structured for easy integration into game systems (e.g., hunting, fishing, raising, utility crafting).
Properties include nutritional (meat/organs/fat), medicinal, utility (bones for broth/tools/weapons, organs/fat for food, fur/leather for clothing/protection, sinew for threads), and manner of trap/catch/kill.

Structure:
- AnimalItem class: Multi-property with hunting/fishing/raising difficulty and methods.
- Global lists: ANIMALS (mammals), FOWL (birds), FISH.
- Helper functions: Filter by habitat/method, simulate hunting/fishing/raising yield (random based on difficulty/expertise).

Data is realistic, global, and tied to survival mechanics (e.g., calories for bunker consumption, materials for crafting).
Habitats: Forest, Plains, River/Lake, Urban/Ruins, Coastal, Arctic (global proxy).
Difficulty: 1-5 (1=easy hunt/raise, 5=hard).
Methods: Trap (snares/pits), Catch (nets/hooks), Kill (primitive: spears/arrows; advanced later).
"""

from typing import List, Dict, Optional
from dataclasses import dataclass
from enum import Enum
import random

class PropertyType(Enum):
    NUTRITIONAL_MEAT = "nutritional_meat"
    NUTRITIONAL_ORGANS = "nutritional_organs"
    NUTRITIONAL_FAT = "nutritional_fat"
    MEDICINAL = "medicinal"
    UTILITY_BONES = "utility_bones"  # Broth, tools/weapons
    UTILITY_ORGANS_FAT = "utility_organs_fat"  # Food
    UTILITY_FUR_LEATHER = "utility_fur_leather"  # Clothing/protection
    UTILITY_SINEW = "utility_sinew"  # Threads
    POISONOUS_TO_ALIENS = "poisonous_to_aliens"  # Optional

class Habitat(Enum):
    FOREST = "forest"
    PLAINS = "plains"
    RIVER_LAKE = "river_lake"
    URBAN_RUINS = "urban_ruins"
    COASTAL = "coastal"
    ARCTIC = "arctic"

@dataclass
class AnimalItem:
    name: str
    scientific_name: str
    properties: Dict[PropertyType, str]  # e.g., {PropertyType.NUTRITIONAL_MEAT: "120 kcal/100g, protein"}
    habitats: List[Habitat]  # Primary habitats
    hunt_difficulty: int  # 1-5
    raise_difficulty: int  # 1-5 (higher for wild animals)
    methods: List[str]  # e.g., ["trap (snares)", "kill (spear)", "catch (net)"]
    calories_per_kg: float  # Meat kcal/kg
    fat_yield_kg: float  # kg fat per carcass
    sinew_yield: str  # Amount/quality
    fur_leather_yield: str  # Amount/quality
    bone_yield: str  # Amount for broth/tools
    medicinal_value: str  # Organs/bones uses
    notes: str  # Additional survival notes

# =============================================================================
# Global Animals List (Mammals)
# =============================================================================

ANIMALS: List[AnimalItem] = [
    AnimalItem(
        name="Rabbit",
        scientific_name="Oryctolagus cuniculus / Sylvilagus spp.",
        properties={
            PropertyType.NUTRITIONAL_MEAT: "140-170 kcal/100g, high protein",
            PropertyType.NUTRITIONAL_ORGANS: "Liver rich in Vit A",
            PropertyType.NUTRITIONAL_FAT: "Low fat (lean meat)",
            PropertyType.MEDICINAL: "Liver for night vision",
            PropertyType.UTILITY_BONES: "Small bones for broth/needles",
            PropertyType.UTILITY_ORGANS_FAT: "Organs edible, low fat",
            PropertyType.UTILITY_FUR_LEATHER: "Pelts for small clothing/insulation",
            PropertyType.UTILITY_SINEW: "Thin sinew for light threads"
        },
        habitats=[Habitat.FOREST, Habitat.PLAINS, Habitat.URBAN_RUINS],
        hunt_difficulty=2,
        raise_difficulty=2,
        methods=["trap (snares)", "kill (spear/arrow)", "catch (net)"], 
        calories_per_kg=1500.0,
        fat_yield_kg=0.05,
        sinew_yield="thin, limited",
        fur_leather_yield="small pelts, good insulation",
        bone_yield="small, broth from 2-3",
        medicinal_value="liver for Vit A deficiency",
        notes="Common, breeds fast for raising. Avoid eating only rabbit (protein poisoning)."
    ),
    AnimalItem(
        name="Squirrel",
        scientific_name="Sciurus spp.",
        properties={
            PropertyType.NUTRITIONAL_MEAT: "140 kcal/100g, protein",
            PropertyType.NUTRITIONAL_ORGANS: "Brain/organs edible",
            PropertyType.NUTRITIONAL_FAT: "Moderate fat",
            PropertyType.MEDICINAL: "Fat for wound salve",
            PropertyType.UTILITY_BONES: "Small bones for needles",
            PropertyType.UTILITY_ORGANS_FAT: "Fat for cooking",
            PropertyType.UTILITY_FUR_LEATHER: "Pelts for small items",
            PropertyType.UTILITY_SINEW: "Thin sinew"
        },
        habitats=[Habitat.FOREST, Habitat.URBAN_RUINS],
        hunt_difficulty=2,
        raise_difficulty=3,
        methods=["trap (snares)", "kill (sling/arrow)", "catch (net)"], 
        calories_per_kg=1400.0,
        fat_yield_kg=0.1,
        sinew_yield="thin",
        fur_leather_yield="small pelts",
        bone_yield="small, broth from 3-4",
        medicinal_value="fat for skin healing",
        notes="Tree-dwelling, active day. Easy early game protein."
    ),
    AnimalItem(
        name="Deer",
        scientific_name="Odocoileus virginianus / Cervus spp.",
        properties={
            PropertyType.NUTRITIONAL_MEAT: "120-150 kcal/100g, lean protein",
            PropertyType.NUTRITIONAL_ORGANS: "Liver heart rich in iron/Vit A",
            PropertyType.NUTRITIONAL_FAT: "Moderate (varies by season)",
            PropertyType.MEDICINAL: "Organs for anemia",
            PropertyType.UTILITY_BONES: "Large bones for broth/tools/weapons",
            PropertyType.UTILITY_ORGANS_FAT: "Fat for cooking/lamps",
            PropertyType.UTILITY_FUR_LEATHER: "Hide for clothing/shoes",
            PropertyType.UTILITY_SINEW: "Strong sinew for bowstrings/threads"
        },
        habitats=[Habitat.FOREST, Habitat.PLAINS],
        hunt_difficulty=4,
        raise_difficulty=5,
        methods=["trap (pit/snare)", "kill (bow/spear)", "catch (net rare)"], 
        calories_per_kg=1350.0,
        fat_yield_kg=5.0,
        sinew_yield="strong, abundant",
        fur_leather_yield="large hide, durable",
        bone_yield="large, broth from 1-2",
        medicinal_value="liver for Vit A/iron",
        notes="High yield but high risk. Seasonal fat variation."
    ),
    AnimalItem(
        name="Wild Boar/Pig",
        scientific_name="Sus scrofa",
        properties={
            PropertyType.NUTRITIONAL_MEAT: "160-200 kcal/100g, protein/fat",
            PropertyType.NUTRITIONAL_ORGANS: "Liver heart rich",
            PropertyType.NUTRITIONAL_FAT: "High fat",
            PropertyType.MEDICINAL: "Fat for salve",
            PropertyType.UTILITY_BONES: "Large bones for tools",
            PropertyType.UTILITY_ORGANS_FAT: "Fat for cooking",
            PropertyType.UTILITY_FUR_LEATHER: "Hide for leather",
            PropertyType.UTILITY_SINEW: "Strong sinew"
        },
        habitats=[Habitat.FOREST, Habitat.PLAINS, Habitat.URBAN_RUINS],
        hunt_difficulty=5,
        raise_difficulty=3,
        methods=["trap (pit/snare)", "kill (spear/bow)", "catch (net)"], 
        calories_per_kg=1800.0,
        fat_yield_kg=10.0,
        sinew_yield="strong",
        fur_leather_yield="thick hide",
        bone_yield="large",
        medicinal_value="fat for healing",
        notes="Aggressive, high yield. Raising easier than hunting."
    ),
    AnimalItem(
        name="Coyote/Fox",
        scientific_name="Canis latrans / Vulpes vulpes",
        properties={
            PropertyType.NUTRITIONAL_MEAT: "130 kcal/100g, lean",
            PropertyType.NUTRITIONAL_ORGANS: "Organs edible",
            PropertyType.NUTRITIONAL_FAT: "Low-moderate",
            PropertyType.MEDICINAL: "Organs for vitamins",
            PropertyType.UTILITY_BONES: "Small bones for tools",
            PropertyType.UTILITY_ORGANS_FAT: "Fat for cooking",
            PropertyType.UTILITY_FUR_LEATHER: "Pelts for clothing/insulation",
            PropertyType.UTILITY_SINEW: "Thin sinew"
        },
        habitats=[Habitat.FOREST, Habitat.PLAINS, Habitat.URBAN_RUINS],
        hunt_difficulty=3,
        raise_difficulty=4,
        methods=["trap (snares)", "kill (bow/trap)"], 
        calories_per_kg=1300.0,
        fat_yield_kg=2.0,
        sinew_yield="thin",
        fur_leather_yield="good insulation",
        bone_yield="small",
        medicinal_value="organs for nutrition",
        notes="Cunning, good fur. Raising difficult."
    ),
    # Fowl (Birds)
    AnimalItem(
        name="Wild Turkey",
        scientific_name="Meleagris gallopavo",
        properties={
            PropertyType.NUTRITIONAL_MEAT: "120 kcal/100g, protein",
            PropertyType.NUTRITIONAL_ORGANS: "Liver heart",
            PropertyType.NUTRITIONAL_FAT: "Moderate",
            PropertyType.MEDICINAL: "Organs for vitamins",
            PropertyType.UTILITY_BONES: "Bones for tools",
            PropertyType.UTILITY_ORGANS_FAT: "Fat for cooking",
            PropertyType.UTILITY_FUR_LEATHER: "Feathers for insulation/arrows",
            PropertyType.UTILITY_SINEW: "Leg sinew"
        },
        habitats=[Habitat.FOREST, Habitat.PLAINS],
        hunt_difficulty=4,
        raise_difficulty=3,
        methods=["trap (net/snare)", "kill (bow/spear)"], 
        calories_per_kg=1200.0,
        fat_yield_kg=3.0,
        sinew_yield="good",
        fur_leather_yield="feathers",
        bone_yield="medium",
        medicinal_value="organs",
        notes="Large, wary. Good raising potential."
    ),
    AnimalItem(
        name="Duck/Geese",
        scientific_name="Anas spp. / Branta spp.",
        properties={
            PropertyType.NUTRITIONAL_MEAT: "140-180 kcal/100g, fat",
            PropertyType.NUTRITIONAL_ORGANS: "Liver rich",
            PropertyType.NUTRITIONAL_FAT: "High fat",
            PropertyType.MEDICINAL: "Fat for salve",
            PropertyType.UTILITY_BONES: "Bones for tools",
            PropertyType.UTILITY_ORGANS_FAT: "Fat for cooking",
            PropertyType.UTILITY_FUR_LEATHER: "Feathers for insulation",
            PropertyType.UTILITY_SINEW: "Leg sinew"
        },
        habitats=[Habitat.RIVER_LAKE, Habitat.COASTAL],
        hunt_difficulty=3,
        raise_difficulty=2,
        methods=["catch (net)", "kill (bow/spear)"], 
        calories_per_kg=1600.0,
        fat_yield_kg=5.0,
        sinew_yield="good",
        fur_leather_yield="feathers",
        bone_yield="medium",
        medicinal_value="fat",
        notes="Waterfowl, high fat. Easy raising near water."
    ),
    # Fish
    AnimalItem(
        name="Trout",
        scientific_name="Salmo trutta / Oncorhynchus spp.",
        properties={
            PropertyType.NUTRITIONAL_MEAT: "140 kcal/100g, omega-3",
            PropertyType.NUTRITIONAL_ORGANS: "Liver rich",
            PropertyType.NUTRITIONAL_FAT: "High fat",
            PropertyType.MEDICINAL: "Omega-3 for inflammation",
            PropertyType.UTILITY_BONES: "Small bones for needles",
            PropertyType.UTILITY_ORGANS_FAT: "Fat for cooking",
            PropertyType.UTILITY_FUR_LEATHER: "None",
            PropertyType.UTILITY_SINEW: "None"
        },
        habitats=[Habitat.RIVER_LAKE],
        hunt_difficulty=2,
        raise_difficulty=4,
        methods=["catch (hook/net)", "trap (weir)"], 
        calories_per_kg=1400.0,
        fat_yield_kg=0.2,
        sinew_yield="none",
        fur_leather_yield="none",
        bone_yield="small",
        medicinal_value="omega-3",
        notes="Cold water fish, high nutrition. Raising needs clean water."
    ),
    AnimalItem(
        name="Catfish",
        scientific_name="Ictalurus spp.",
        properties={
            PropertyType.NUTRITIONAL_MEAT: "100-130 kcal/100g, protein",
            PropertyType.NUTRITIONAL_ORGANS: "Liver edible",
            PropertyType.NUTRITIONAL_FAT: "Moderate",
            PropertyType.MEDICINAL: "Protein for recovery",
            PropertyType.UTILITY_BONES: "Small bones",
            PropertyType.UTILITY_ORGANS_FAT: "Fat for cooking",
            PropertyType.UTILITY_FUR_LEATHER: "Skin for leather",
            PropertyType.UTILITY_SINEW: "None"
        },
        habitats=[Habitat.RIVER_LAKE],
        hunt_difficulty=2,
        raise_difficulty=3,
        methods=["catch (hook/net)", "trap (bait)"], 
        calories_per_kg=1200.0,
        fat_yield_kg=0.3,
        sinew_yield="none",
        fur_leather_yield="skin",
        bone_yield="small",
        medicinal_value="protein",
        notes="Bottom feeder, hardy. Good for raising."
    ),
    # Add more as needed (e.g., bass, salmon, deer variants, etc.)
]

# =============================================================================
# Helper Functions
# =============================================================================

def filter_by_habitat(habitat: Habitat) -> List[AnimalItem]:
    """Filter animals by habitat."""
    return [animal for animal in ANIMALS + FOWL + FISH if habitat in animal.habitats]

def filter_by_method(method: str) -> List[AnimalItem]:
    """Filter by trap/catch/kill method."""
    return [animal for animal in ANIMALS + FOWL + FISH if method in animal.methods]

def simulate_hunt(
    expertise_effectiveness: float = 100.0,
    difficulty: int = 3,
    habitat: Habitat = Habitat.FOREST
) -> Optional[AnimalItem]:
    """Simulate hunting success (random based on difficulty/expertise)."""
    candidates = [a for a in ANIMALS + FOWL + FISH if habitat in a.habitats]
    if not candidates:
        return None
    
    # Weight by inverse difficulty
    weights = [1 / a.hunt_difficulty for a in candidates]
    selected = random.choices(candidates, weights=weights)[0]
    
    # Success chance
    success_chance = min(1.0, 0.6 + (expertise_effectiveness - 100) / 200 - (difficulty * 0.05))
    if random.random() < success_chance:
        return selected
    return None

def simulate_yield(item: AnimalItem, expertise_effectiveness: float = 100.0) -> Dict:
    """Simulate yield from hunted animal (calories/materials scaled by effectiveness)."""
    base_yield = 1.0  # Carcass units
    adjusted_yield = base_yield * (expertise_effectiveness / 100)
    
    return {
        'meat_calories': item.calories_per_kg * adjusted_yield,
        'fat_kg': item.fat_yield_kg * adjusted_yield,
        'sinew_quality': item.sinew_yield,
        'fur_leather': item.fur_leather_yield,
        'bones': item.bone_yield
    }

# =============================================================================
# Example Usage
# =============================================================================

if __name__ == "__main__":
    # Example: Filter forest animals
    forest_animals = filter_by_habitat(Habitat.FOREST)
    print(f"Forest Animals/Fowl/Fish ({len(forest_animals)}):")
    for animal in forest_animals[:3]:
        print(f"- {animal.name}: Hunt Diff {animal.hunt_difficulty}, Raise Diff {animal.raise_difficulty}")
    
    # Example: Hunt simulation
    hunted = simulate_hunt(150.0, difficulty=3, habitat=Habitat.FOREST)
    if hunted:
        print(f"\nHunted: {hunted.name}")
        yield_data = simulate_yield(hunted, 150.0)
        print(f"Yield: Meat {yield_data['meat_calories']} kcal, Fat {yield_data['fat_kg']} kg")