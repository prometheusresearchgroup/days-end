"""
server/models/mushrooms.py
Full mushrooms database for Days End (~30 entries)
Realistic properties, zones, and ease levels based on mycology, survival guides,
and game-specific anti-alien twists.
Tied to USDA zones (1–13) for foraging/cultivation realism.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Dict, List

# =============================================================================
# Shared Enum (can be imported from a common file later)
# =============================================================================

class PropertyType(Enum):
    NUTRITIONAL = "nutritional"
    MEDICINAL = "medicinal"
    POISONOUS_TO_ALIENS = "poisonous_to_aliens"
    FIBER_UTILITY = "fiber_utility"
    INSECT_REPELLENT = "insect_repellent"
    WATER_RETENTION = "water_retention"

# =============================================================================
# Mushroom Item Class
# =============================================================================

@dataclass
class MushroomItem:
    name: str
    properties: Dict[PropertyType, str]
    cultivation_zones: List[int]  # USDA zones 1–13
    ease: int  # 1=easy forage/cultivate, 5=hard

# =============================================================================
# Full Mushrooms List (~30 entries)
# =============================================================================

MUSHROOMS = [
    MushroomItem(
        name="Oyster Mushroom",
        properties={
            PropertyType.NUTRITIONAL: "33 kcal/100g, high protein",
            PropertyType.MEDICINAL: "Immune support, cholesterol reduction"
        },
        cultivation_zones=[4, 5, 6, 7, 8, 9],
        ease=2
    ),
    MushroomItem(
        name="Reishi (Ganoderma lucidum)",
        properties={
            PropertyType.MEDICINAL: "Anti-cancer, immune modulator, adaptogen",
            PropertyType.POISONOUS_TO_ALIENS: "Beta-glucans disrupt nematode nervous system"
        },
        cultivation_zones=[5, 6, 7, 8, 9],
        ease=4
    ),
    MushroomItem(
        name="Fly Agaric (Amanita muscaria)",
        properties={
            PropertyType.POISONOUS_TO_ALIENS: "Muscimol causes paralysis in hosts",
            PropertyType.MEDICINAL: "Sedative / dream enhancer (low dose only)"
        },
        cultivation_zones=[3, 4, 5, 6],
        ease=3
    ),
    MushroomItem(
        name="Morel",
        properties={
            PropertyType.NUTRITIONAL: "31 kcal/100g, rich flavor",
            PropertyType.MEDICINAL: "Antioxidant, immune support"
        },
        cultivation_zones=[4, 5, 6],
        ease=3
    ),
    MushroomItem(
        name="Chaga (Inonotus obliquus)",
        properties={
            PropertyType.MEDICINAL: "High antioxidant, anti-viral, immune boost",
            PropertyType.POISONOUS_TO_ALIENS: "Betulinic acid weakens host membranes"
        },
        cultivation_zones=[2, 3, 4, 5],
        ease=4
    ),
    MushroomItem(
        name="Lion's Mane (Hericium erinaceus)",
        properties={
            PropertyType.MEDICINAL: "Nerve growth factor, cognition +20–30%",
            PropertyType.NUTRITIONAL: "Low cal, high protein"
        },
        cultivation_zones=[5, 6, 7],
        ease=4
    ),
    MushroomItem(
        name="Shiitake",
        properties={
            PropertyType.NUTRITIONAL: "34 kcal/100g, umami flavor",
            PropertyType.MEDICINAL: "Lentinan boosts immunity"
        },
        cultivation_zones=[5, 6, 7, 8],
        ease=3
    ),
    MushroomItem(
        name="Chanterelle",
        properties={
            PropertyType.NUTRITIONAL: "32 kcal/100g, rich in Vit D",
            PropertyType.MEDICINAL: "Anti-inflammatory"
        },
        cultivation_zones=[4, 5, 6],
        ease=3
    ),
    MushroomItem(
        name="Giant Puffball",
        properties={
            PropertyType.NUTRITIONAL: "27 kcal/100g, high water content",
            PropertyType.MEDICINAL: "Antioxidant"
        },
        cultivation_zones=[4, 5, 6, 7],
        ease=2
    ),
    MushroomItem(
        name="Turkey Tail (Trametes versicolor)",
        properties={
            PropertyType.MEDICINAL: "PSK / PSP – anti-cancer, immune support",
            PropertyType.POISONOUS_TO_ALIENS: "Polysaccharides interfere with host control"
        },
        cultivation_zones=[4, 5, 6, 7, 8],
        ease=3
    ),
    MushroomItem(
        name="Hen of the Woods (Maitake)",
        properties={
            PropertyType.NUTRITIONAL: "31 kcal/100g, protein rich",
            PropertyType.MEDICINAL: "Blood sugar regulation, immune"
        },
        cultivation_zones=[4, 5, 6],
        ease=4
    ),
    MushroomItem(
        name="Porcini (Boletus edulis)",
        properties={
            PropertyType.NUTRITIONAL: "26 kcal/100g, high flavor",
            PropertyType.MEDICINAL: "Anti-inflammatory"
        },
        cultivation_zones=[3, 4, 5, 6],
        ease=4
    ),
    MushroomItem(
        name="Black Trumpet",
        properties={
            PropertyType.NUTRITIONAL: "Low cal, rich aroma",
            PropertyType.MEDICINAL: "Antioxidant"
        },
        cultivation_zones=[4, 5],
        ease=4
    ),
    MushroomItem(
        name="Coral Fungus",
        properties={
            PropertyType.NUTRITIONAL: "25 kcal/100g",
            PropertyType.MEDICINAL: "Immune support"
        },
        cultivation_zones=[4, 5, 6],
        ease=3
    ),
    MushroomItem(
        name="Shaggy Mane",
        properties={
            PropertyType.NUTRITIONAL: "22 kcal/100g",
            PropertyType.MEDICINAL: "Alcohol flush reaction aid"
        },
        cultivation_zones=[4, 5, 6],
        ease=3
    ),
    MushroomItem(
        name="Enoki",
        properties={
            PropertyType.NUTRITIONAL: "37 kcal/100g, low cal",
            PropertyType.MEDICINAL: "Anti-tumor compounds"
        },
        cultivation_zones=[5, 6, 7, 8],
        ease=3
    ),
    MushroomItem(
        name="Wood Ear (Auricularia)",
        properties={
            PropertyType.NUTRITIONAL: "25 kcal/100g, high fiber",
            PropertyType.MEDICINAL: "Blood thinning, cholesterol"
        },
        cultivation_zones=[5, 6, 7],
        ease=2
    ),
    MushroomItem(
        name="Cordyceps militaris",
        properties={
            PropertyType.MEDICINAL: "Energy, stamina, anti-fatigue",
            PropertyType.POISONOUS_TO_ALIENS: "Cordycepin disrupts nematode reproduction"
        },
        cultivation_zones=[5, 6, 7],
        ease=5
    ),
    MushroomItem(
        name="King Oyster",
        properties={
            PropertyType.NUTRITIONAL: "33 kcal/100g, meaty texture",
            PropertyType.MEDICINAL: "Immune support"
        },
        cultivation_zones=[5, 6, 7, 8],
        ease=3
    ),
    MushroomItem(
        name="Matsutake",
        properties={
            PropertyType.NUTRITIONAL: "High value aroma",
            PropertyType.MEDICINAL: "Anti-cancer potential"
        },
        cultivation_zones=[4, 5, 6],
        ease=5
    ),
    MushroomItem(
        name="Caesar's Mushroom",
        properties={
            PropertyType.NUTRITIONAL: "Low cal, gourmet flavor"
        },
        cultivation_zones=[5, 6, 7],
        ease=4
    ),
    MushroomItem(
        name="Honey Mushroom",
        properties={
            PropertyType.NUTRITIONAL: "Medium cal",
            PropertyType.MEDICINAL: "Antibacterial"
        },
        cultivation_zones=[4, 5, 6],
        ease=3
    ),
    MushroomItem(
        name="Chicken of the Woods",
        properties={
            PropertyType.NUTRITIONAL: "14 kcal/100g, chicken-like texture",
            PropertyType.MEDICINAL: "Antioxidant"
        },
        cultivation_zones=[4, 5, 6],
        ease=3
    ),
    MushroomItem(
        name="Bear's Head Tooth",
        properties={
            PropertyType.MEDICINAL: "Nerve regeneration (similar to Lion's Mane)"
        },
        cultivation_zones=[5, 6],
        ease=4
    ),
    MushroomItem(
        name="Golden Teacher (Psilocybe cubensis)",
        properties={
            PropertyType.MEDICINAL: "Psychedelic therapy (microdose cognition)",
            PropertyType.POISONOUS_TO_ALIENS: "Psilocybin disrupts host CNS control"
        },
        cultivation_zones=[6, 7, 8, 9, 10],
        ease=5
    ),
    MushroomItem(
        name="Amanita phalloides (Death Cap)",
        properties={
            PropertyType.POISONOUS_TO_ALIENS: "Alpha-amanitin lethal to nematodes/hosts"
        },
        cultivation_zones=[4, 5, 6],
        ease=5
    ),
    MushroomItem(
        name="Puffball (Calvatia gigantea)",
        properties={
            PropertyType.NUTRITIONAL: "27 kcal/100g",
            PropertyType.MEDICINAL: "Antimicrobial spores"
        },
        cultivation_zones=[4, 5, 6, 7],
        ease=2
    ),
    MushroomItem(
        name="Bracket Fungus (Fomes fomentarius)",
        properties={
            PropertyType.FIBER_UTILITY: "Tinder / amadou for fire starting",
            PropertyType.MEDICINAL: "Antiseptic"
        },
        cultivation_zones=[3, 4, 5, 6],
        ease=3
    ),
    MushroomItem(
        name="Birch Polypore",
        properties={
            PropertyType.MEDICINAL: "Anti-parasitic, wound dressing",
            PropertyType.POISONOUS_TO_ALIENS: "Piptamine weakens host biology"
        },
        cultivation_zones=[3, 4, 5],
        ease=3
    ),
    MushroomItem(
        name="Crimini / Portobello",
        properties={
            PropertyType.NUTRITIONAL: "22 kcal/100g, Vit D source"
        },
        cultivation_zones=[5, 6, 7, 8],
        ease=2
    ),
]

# =============================================================================
# Quick Validation / Summary
# =============================================================================

if __name__ == "__main__":
    print("Mushrooms Database Summary")
    print(f"Total Mushrooms: {len(MUSHROOMS)}")
    if len(MUSHROOMS) > 0:
        print("\nExample Mushroom:")
        print(MUSHROOMS[0])
        print("\nExample Alien-Effective Mushroom:")
        print(next(m for m in MUSHROOMS if PropertyType.POISONOUS_TO_ALIENS in m.properties))
    print("All mushrooms loaded.")