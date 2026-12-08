"""
Days End - Phase One Mushrooms (Fungi) Item List Script
This script catalogs all mushrooms discussed as in-game items with realistic properties.
Each item is structured for easy integration into game systems (e.g., foraging, cultivation, use).
Properties include nutritional, medicinal, poisonous_to_aliens, fiber_utility, and additional like insect_repellent or water_retention.

Structure:
- MushroomItem class: For multi-property mushrooms with cultivation details.
- SimpleMushroomItem class: For quick forgeable wild mushrooms (simpler edibles/utility).
- Global lists: MUSHROOMS (extensive fungi), SIMPLE_FORGEABLE_MUSHROOMS (basic wild finds).
- Helper functions: Filter by property/zone, simulate foraging (basic random yield based on ease/rarity).

Data is realistic, global, and tied to survival mechanics (e.g., calories for bunker consumption, medicinal for health score recovery).
"""

from typing import List, Dict, Optional
from dataclasses import dataclass
from enum import Enum
import random

# Enum for property types (expandable)
class PropertyType(Enum):
    NUTRITIONAL = "nutritional"
    MEDICINAL = "medicinal"
    POISONOUS_TO_ALIENS = "poisonous_to_aliens"
    FIBER_UTILITY = "fiber_utility"
    INSECT_REPELLENT = "insect_repellent"
    WATER_RETENTION = "water_retention"

# Class for complex mushrooms (multi-property, cultivatable)
@dataclass
class MushroomItem:
    name: str
    properties: Dict[PropertyType, str]  # e.g., {PropertyType.NUTRITIONAL: "33 kcal/100g, protein"}
    cultivation_zones: List[int]  # USDA zones (1-13 global proxy)
    ease: int  # 1-5 (1=easy forage, 5=hard cultivate)
    calories_per_unit: float  # kcal per 100g or standard unit
    water_content_l: float  # L per unit (hydration value)
    medicinal_heal: int  # Health score restore (0-50)
    alien_weakness: float  # Stun/weaken chance % (0-20)
    utility_uses: List[str]  # e.g., ["tinder", "dye"]
    notes: str  # Planting/harvesting tips

# Class for simple forgeable mushrooms (quick sustenance, less complex)
@dataclass
class SimpleMushroomItem:
    name: str
    calories_per_unit: float  # kcal per 100g or unit
    water_content_l: float  # L per unit
    properties: Dict[PropertyType, str]  # Optional multi-properties
    ease: int  # 1-5
    notes: str  # Foraging tips

# =============================================================================
# Global Mushrooms List (Extensive, Multi-Property)
# =============================================================================

MUSHROOMS: List[MushroomItem] = [
    # Nutritional Primary
    MushroomItem(
        name="Oyster Mushroom",
        properties={
            PropertyType.NUTRITIONAL: "33 kcal/100g, protein, B vitamins, antioxidants",
            PropertyType.MEDICINAL: "Immune boost",
            PropertyType.POISONOUS_TO_ALIENS: "Chitin disrupts nematode walls",
            PropertyType.FIBER_UTILITY: "Mycelium for insulation"
        },
        cultivation_zones=[3,4,5,6,7,8,9],
        ease=2,
        calories_per_unit=33.0,
        water_content_l=0.89,
        medicinal_heal=15,
        alien_weakness=6.0,
        utility_uses=["insulation"],
        notes="Inoculate logs/spawn spring; harvest 1-2 months. Grows on dead wood, repeat harvest."
    ),
    MushroomItem(
        name="Shiitake",
        properties={
            PropertyType.NUTRITIONAL: "34 kcal/100g, Vit D, lentinan for immune",
            PropertyType.MEDICINAL: "Antiviral for infections",
            PropertyType.POISONOUS_TO_ALIENS: "Lentinan inhibits parasite growth",
            PropertyType.FIBER_UTILITY: "Dried for storage"
        },
        cultivation_zones=[5,6,7,8],
        ease=3,
        calories_per_unit=34.0,
        water_content_l=0.83,
        medicinal_heal=25,
        alien_weakness=8.0,
        utility_uses=["storage"],
        notes="Inoculate oak logs spring; harvest fall (6-12 months). Indoor possible, stores dried 1+ year."
    ),
    MushroomItem(
        name="Lion's Mane",
        properties={
            PropertyType.NUTRITIONAL: "35 kcal/100g, protein, potassium",
            PropertyType.MEDICINAL: "Nerve repair, anti-inflammatory",
            PropertyType.POISONOUS_TO_ALIENS: "Hericenones toxic to nematodes",
            PropertyType.FIBER_UTILITY: "Fuzzy texture for bandages"
        },
        cultivation_zones=[4,5,6,7,8,9],
        ease=3,
        calories_per_unit=35.0,
        water_content_l=0.9,
        medicinal_heal=30,
        alien_weakness=7.5,
        utility_uses=["bandages"],
        notes="Inoculate hardwood logs spring; harvest 2-4 months. Brain-like, medicinal priority."
    ),
    MushroomItem(
        name="Maitake/Hen of the Woods",
        properties={
            PropertyType.NUTRITIONAL: "31 kcal/100g, Vit D, polysaccharides",
            PropertyType.MEDICINAL: "Immune enhancer",
            PropertyType.POISONOUS_TO_ALIENS: "Beta-glucans disrupt parasite DNA",
            PropertyType.FIBER_UTILITY: "Dried for tea"
        },
        cultivation_zones=[4,5,6,7,8],
        ease=4,
        calories_per_unit=31.0,
        water_content_l=0.9,
        medicinal_heal=20,
        alien_weakness=9.0,
        utility_uses=["tea"],
        notes="Inoculate roots/logs spring; harvest fall (1 year). Cluster growth, high yield."
    ),
    MushroomItem(
        name="Enoki",
        properties={
            PropertyType.NUTRITIONAL: "37 kcal/100g, B vitamins, fiber",
            PropertyType.MEDICINAL: "Antioxidant for wounds",
            PropertyType.POISONOUS_TO_ALIENS: "Flammutoxin repels nematodes",
            PropertyType.FIBER_UTILITY: "Stems for light cordage"
        },
        cultivation_zones=[3,4,5,6,7,8],
        ease=2,
        calories_per_unit=37.0,
        water_content_l=0.89,
        medicinal_heal=18,
        alien_weakness=6.5,
        utility_uses=["cordage"],
        notes="Inoculate logs winter; harvest spring. Cold-tolerant, indoor easy."
    ),
    MushroomItem(
        name="Portobello/Agaricus",
        properties={
            PropertyType.NUTRITIONAL: "22 kcal/100g, protein, selenium",
            PropertyType.MEDICINAL: "Anti-cancer ergothioneine",
            PropertyType.POISONOUS_TO_ALIENS: "Agaritine mild anti-parasitic",
            PropertyType.FIBER_UTILITY: "Caps for leather substitute"
        },
        cultivation_zones=[5,6,7,8],
        ease=3,
        calories_per_unit=22.0,
        water_content_l=0.92,
        medicinal_heal=15,
        alien_weakness=5.0,
        utility_uses=["leather substitute"],
        notes="Spawn in compost spring; harvest 1-2 months. Commercial-like, high Vit D if sun-dried."
    ),
    MushroomItem(
        name="Chanterelle",
        properties={
            PropertyType.NUTRITIONAL: "38 kcal/100g, Vit D, iron",
            PropertyType.MEDICINAL: "Anti-microbial",
            PropertyType.POISONOUS_TO_ALIENS: "Polysaccharides inhibit nematode hatching",
            PropertyType.FIBER_UTILITY: "Dried for storage"
        },
        cultivation_zones=[4,5,6,7],
        ease=4,
        calories_per_unit=38.0,
        water_content_l=0.9,
        medicinal_heal=20,
        alien_weakness=7.0,
        utility_uses=["storage"],
        notes="Mycorrhizal with trees; forage summer/fall. Hard to cultivate, sustainable pick."
    ),
    # Medicinal Primary
    MushroomItem(
        name="Reishi",
        properties={
            PropertyType.NUTRITIONAL: "Low (tea)",
            PropertyType.MEDICINAL: "Immune modulator, anti-inflammatory for infections",
            PropertyType.POISONOUS_TO_ALIENS: "Triterpenes kill nematodes",
            PropertyType.FIBER_UTILITY: "Dried for long-term tea"
        },
        cultivation_zones=[5,6,7,8,9],
        ease=4,
        calories_per_unit=5.0,
        water_content_l=0.1,
        medicinal_heal=35,
        alien_weakness=10.0,
        utility_uses=["tea"],
        notes="Inoculate logs spring; harvest 4-6 months. Woody, boil for tea."
    ),
    MushroomItem(
        name="Turkey Tail",
        properties={
            PropertyType.NUTRITIONAL: "Low",
            PropertyType.MEDICINAL: "Polysaccharopeptides for immune/cancer",
            PropertyType.POISONOUS_TO_ALIENS: "PSK compounds disrupt parasite DNA",
            PropertyType.FIBER_UTILITY: "Bracket for tinder"
        },
        cultivation_zones=[3,4,5,6,7,8],
        ease=3,
        calories_per_unit=5.0,
        water_content_l=0.1,
        medicinal_heal=30,
        alien_weakness=9.5,
        utility_uses=["tinder"],
        notes="Inoculate logs spring; harvest year-round. Common, tea from dried."
    ),
    MushroomItem(
        name="Chaga",
        properties={
            PropertyType.NUTRITIONAL: "Low",
            PropertyType.MEDICINAL: "Antioxidant betulin for infections/immunity",
            PropertyType.POISONOUS_TO_ALIENS: "Betulinic acid lethal to parasites",
            PropertyType.FIBER_UTILITY: "Conk for tea/tinder"
        },
        cultivation_zones=[2,3,4,5,6,7],
        ease=4,
        calories_per_unit=5.0,
        water_content_l=0.1,
        medicinal_heal=28,
        alien_weakness=11.0,
        utility_uses=["tea", "tinder"],
        notes="Forage on birch; hard to cultivate. Boil chunks for tea, stores 1+ year."
    ),
    MushroomItem(
        name="Cordyceps",
        properties={
            PropertyType.NUTRITIONAL: "32 kcal/100g",
            PropertyType.MEDICINAL: "Energy boost, anti-viral",
            PropertyType.POISONOUS_TO_ALIENS: "Cordycepin attacks nematode CNS",
            PropertyType.FIBER_UTILITY: "Mycelium for supplements"
        },
        cultivation_zones=[6,7,8,9],
        ease=5,
        calories_per_unit=32.0,
        water_content_l=0.8,
        medicinal_heal=32,
        alien_weakness=12.0,
        utility_uses=["supplements"],
        notes="Inoculate substrate spring; harvest 2-3 months. Lab-like, high value."
    ),
    MushroomItem(
        name="Birch Polypore",
        properties={
            PropertyType.NUTRITIONAL: "Low",
            PropertyType.MEDICINAL: "Antiseptic for wounds",
            PropertyType.POISONOUS_TO_ALIENS: "Betulin toxic to parasites",
            PropertyType.FIBER_UTILITY: "Leather-like for bandages"
        },
        cultivation_zones=[3,4,5,6,7,8],
        ease=3,
        calories_per_unit=5.0,
        water_content_l=0.1,
        medicinal_heal=25,
        alien_weakness=9.0,
        utility_uses=["bandages"],
        notes="Forage on trees; dry for tea. Shelf fungus, stores indefinitely."
    ),
    MushroomItem(
        name="Artist's Conk",
        properties={
            PropertyType.NUTRITIONAL: "Low",
            PropertyType.MEDICINAL: "Anti-bacterial",
            PropertyType.POISONOUS_TO_ALIENS: "Ganoderic acids inhibit nematodes",
            PropertyType.FIBER_UTILITY: "Surface for drawing/maps"
        },
        cultivation_zones=[4,5,6,7,8,9],
        ease=3,
        calories_per_unit=5.0,
        water_content_l=0.1,
        medicinal_heal=20,
        alien_weakness=8.5,
        utility_uses=["drawing", "maps"],
        notes="Forage year-round; woody bracket. Etch designs on underside."
    ),
    # Poisonous to Aliens Primary
    MushroomItem(
        name="Death Cap",
        properties={
            PropertyType.NUTRITIONAL: "Toxic (do not eat)",
            PropertyType.MEDICINAL: "None (deadly)",
            PropertyType.POISONOUS_TO_ALIENS: "Amatoxins lethal to nematodes/hosts",
            PropertyType.FIBER_UTILITY: "None (avoid ingestion)"
        },
        cultivation_zones=[5,6,7,8,9],
        ease=1,
        calories_per_unit=0.0,
        water_content_l=0.0,
        medicinal_heal=0,
        alien_weakness=18.0,
        utility_uses=[],
        notes="Forage fall; deadly to humans—use externally for alien poison. Identification critical."
    ),
    MushroomItem(
        name="Destroying Angel",
        properties={
            PropertyType.NUTRITIONAL: "Toxic",
            PropertyType.MEDICINAL: "None",
            PropertyType.POISONOUS_TO_ALIENS: "Amatoxins disrupt parasite RNA",
            PropertyType.FIBER_UTILITY: "None"
        },
        cultivation_zones=[4,5,6,7,8],
        ease=1,
        calories_per_unit=0.0,
        water_content_l=0.0,
        medicinal_heal=0,
        alien_weakness=17.0,
        utility_uses=[],
        notes="Forage summer/fall; white deadly mushroom. Extract for anti-alien use only."
    ),
    MushroomItem(
        name="Fly Agaric",
        properties={
            PropertyType.NUTRITIONAL: "Low (processed)",
            PropertyType.MEDICINAL: "Muscimol for sedation",
            PropertyType.POISONOUS_TO_ALIENS: "Ibotenic acid paralyzes nematodes",
            PropertyType.FIBER_UTILITY: "Dye from cap"
        },
        cultivation_zones=[3,4,5,6,7,8],
        ease=2,
        calories_per_unit=10.0,
        water_content_l=0.1,
        medicinal_heal=15,
        alien_weakness=14.0,
        utility_uses=["dye"],
        notes="Forage fall; boil to detox. Red cap, hallucinogenic—use cautiously."
    ),
    MushroomItem(
        name="False Morel",
        properties={
            PropertyType.NUTRITIONAL: "Toxic raw",
            PropertyType.MEDICINAL: "None",
            PropertyType.POISONOUS_TO_ALIENS: "Gyromitrin toxic to parasites",
            PropertyType.FIBER_UTILITY: "None"
        },
        cultivation_zones=[3,4,5,6,7],
        ease=3,
        calories_per_unit=0.0,
        water_content_l=0.0,
        medicinal_heal=0,
        alien_weakness=15.0,
        utility_uses=[],
        notes="Forage spring; boil multiple times to detox. Brain-like, high risk."
    ),
    # Fiber/Utility Primary
    MushroomItem(
        name="Tinder Polypore",
        properties={
            PropertyType.NUTRITIONAL: "Low",
            PropertyType.MEDICINAL: "Styptic for bleeding",
            PropertyType.POISONOUS_TO_ALIENS: "Betulinic acid anti-parasitic",
            PropertyType.FIBER_UTILITY: "Amadou for fire tinder/cloth"
        },
        cultivation_zones=[3,4,5,6,7,8],
        ease=2,
        calories_per_unit=5.0,
        water_content_l=0.1,
        medicinal_heal=20,
        alien_weakness=9.0,
        utility_uses=["fire tinder", "cloth"],
        notes="Forage on trees; process inner layer for tinder. Long-lasting."
    ),
    MushroomItem(
        name="Chicken of the Woods",
        properties={
            PropertyType.NUTRITIONAL: "30 kcal/100g, protein",
            PropertyType.MEDICINAL: "Anti-microbial",
            PropertyType.POISONOUS_TO_ALIENS: "Laetiporic acid deters nematodes",
            PropertyType.FIBER_UTILITY: "Shelf for dye"
        },
        cultivation_zones=[4,5,6,7,8,9],
        ease=3,
        calories_per_unit=30.0,
        water_content_l=0.8,
        medicinal_heal=18,
        alien_weakness=7.0,
        utility_uses=["dye"],
        notes="Forage spring-fall; cook to eat. Bright orange, chicken texture."
    ),
    MushroomItem(
        name="Puffball",
        properties={
            PropertyType.NUTRITIONAL: "25 kcal/100g",
            PropertyType.MEDICINAL: "Spore poultice for wounds",
            PropertyType.POISONOUS_TO_ALIENS: "Spores irritate parasite systems",
            PropertyType.FIBER_UTILITY: "Spores for smoke signals"
        },
        cultivation_zones=[3,4,5,6,7,8,9,10],
        ease=1,
        calories_per_unit=25.0,
        water_content_l=0.9,
        medicinal_heal=15,
        alien_weakness=6.0,
        utility_uses=["smoke signals"],
        notes="Forage summer; cut open to check edibility. Puff spores when dry."
    ),
    MushroomItem(
        name="Shaggy Mane",
        properties={
            PropertyType.NUTRITIONAL: "22 kcal/100g",
            PropertyType.MEDICINAL: "Blood sugar regulator",
            PropertyType.POISONOUS_TO_ALIENS: "Coprine disrupts alien metabolism",
            PropertyType.FIBER_UTILITY: "Inky liquid for dye/writing"
        },
        cultivation_zones=[4,5,6,7,8],
        ease=2,
        calories_per_unit=22.0,
        water_content_l=0.9,
        medicinal_heal=12,
        alien_weakness=8.0,
        utility_uses=["dye", "writing"],
        notes="Forage spring-fall; eat fresh (auto-dissolves). Ink for maps."
    )
]

# =============================================================================
# Global Simple Forgeable Mushrooms List (Quick Wild Finds)
# =============================================================================

SIMPLE_FORGEABLE_MUSHROOMS: List[SimpleMushroomItem] = [
    SimpleMushroomItem(
        name="Morel Mushrooms",
        calories_per_unit=31.0,
        water_content_l=0.9,
        properties={PropertyType.NUTRITIONAL: "Protein, B vitamins", PropertyType.MEDICINAL: "Immune-boosting"},
        ease=3,
        notes="Forage spring; woods (zones 4-7). Cook to avoid toxins."
    ),
    SimpleMushroomItem(
        name="Puffballs (Small Wild)",
        calories_per_unit=25.0,
        water_content_l=0.9,
        properties={PropertyType.NUTRITIONAL: "Low calorie, fiber", PropertyType.FIBER_UTILITY: "Spores for signals"},
        ease=1,
        notes="Forage summer; meadows (zones 3-10). Check inside for edibility."
    ),
    SimpleMushroomItem(
        name="Wood Ear",
        calories_per_unit=20.0,
        water_content_l=0.9,
        properties={PropertyType.NUTRITIONAL: "Low, gelatinous texture", PropertyType.MEDICINAL: "Blood thinner"},
        ease=2,
        notes="Forage on wood; temperate (zones 5-9). Dried rehydrates."
    ),
    SimpleMushroomItem(
        name="Jelly Fungus",
        calories_per_unit=15.0,
        water_content_l=0.95,
        properties={PropertyType.NUTRITIONAL: "Low, hydration", PropertyType.MEDICINAL: "Anti-tumor in studies"},
        ease=1,
        notes="Forage wet areas; global (zones 6-10). Eat raw/cooked."
    ),
    SimpleMushroomItem(
        name="King Bolete/Porcini",
        calories_per_unit=26.0,
        water_content_l=0.9,
        properties={PropertyType.NUTRITIONAL: "Protein, minerals", PropertyType.MEDICINAL: "Antioxidant"},
        ease=4,
        notes="Forage summer; pine woods (zones 4-8). Dry for storage."
    ),
    # Add more if needed for variety
]

# =============================================================================
# Helper Functions
# =============================================================================

def filter_mushrooms_by_zone(zone: int) -> List[MushroomItem]:
    """Filter mushrooms by cultivation zone."""
    return [mushroom for mushroom in MUSHROOMS if zone in mushroom.cultivation_zones]

def filter_mushrooms_by_property(property_type: PropertyType) -> List[MushroomItem]:
    """Filter mushrooms by specific property."""
    return [mushroom for mushroom in MUSHROOMS if property_type in mushroom.properties]

def simulate_foraging(expertise_effectiveness: float = 100.0, zone: int = 5) -> Optional[MushroomItem]:
    """Simulate foraging a mushroom in a zone (random based on ease/rarity)."""
    candidates = filter_mushrooms_by_zone(zone)
    if not candidates:
        return None
    
    # Weight by ease (easier more likely)
    weights = [1 / mushroom.ease for mushroom in candidates]
    selected = random.choices(candidates, weights=weights)[0]
    
    # Success chance scaled by expertise
    success_chance = min(1.0, 0.65 + (expertise_effectiveness - 100) / 200)
    if random.random() < success_chance:
        return selected
    return None

def simulate_food_yield(item: SimpleMushroomItem, expertise_effectiveness: float = 100.0) -> Dict:
    """Simulate yield from simple mushroom item (calories/water scaled by effectiveness)."""
    base_yield = 1.0  # Units found
    adjusted_yield = base_yield * (expertise_effectiveness / 100)
    
    return {
        'calories': item.calories_per_unit * adjusted_yield,
        'water_l': item.water_content_l * adjusted_yield
    }

# =============================================================================
# Example Usage
# =============================================================================

if __name__ == "__main__":
    # Example: Filter mushrooms for zone 5 (temperate)
    zone_5_mushrooms = filter_mushrooms_by_zone(5)
    print(f"Mushrooms for Zone 5 ({len(zone_5_mushrooms)}):")
    for mushroom in zone_5_mushrooms[:3]:  # First 3 for brevity
        print(f"- {mushroom.name}: Zones {mushroom.cultivation_zones}, Ease {mushroom.ease}")
    
    # Example: Forage simulation
    foraged = simulate_foraging(150.0, 5)
    if foraged:
        print(f"\nForaged: {foraged.name} - Properties: {foraged.properties}")
    
    # Example: Food yield simulation
    morel = SIMPLE_FORGEABLE_MUSHROOMS[0]  # Morel Mushrooms
    yield_data = simulate_food_yield(morel, 200.0)
    print(f"\nYield from {morel.name}: {yield_data['calories']} kcal, {yield_data['water_l']} L")