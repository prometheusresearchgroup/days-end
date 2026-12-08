"""
server/models/plants.py
Full plants database for Days End
~50+ plant items with realistic properties, zones, and ease.
Based on survival guides, ethnobotany, and global variety.
Tied to USDA zones (1-13) for cultivation/foraging.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Dict, List

# =============================================================================
# Enums (shared with other items; can be imported from a common file if needed)
# =============================================================================

class PropertyType(Enum):
    NUTRITIONAL = "nutritional"
    MEDICINAL = "medicinal"
    POISONOUS_TO_ALIENS = "poisonous_to_aliens"
    FIBER_UTILITY = "fiber_utility"
    INSECT_REPELLENT = "insect_repellent"
    WATER_SOURCE = "water_source"

# =============================================================================
# Plant Item Class
# =============================================================================

@dataclass
class PlantItem:
    name: str
    properties: Dict[PropertyType, str]
    cultivation_zones: List[int]  # USDA zones 1–13
    ease: int  # 1=easy forage/cultivate, 5=hard

# =============================================================================
# Full Plants List (~50 entries, realistic and global)
# =============================================================================

PLANTS = [
    PlantItem(
        name="Potato",
        properties={PropertyType.NUTRITIONAL: "80 kcal/100g, Vit C rich, starchy tuber"},
        cultivation_zones=[3, 4, 5, 6, 7, 8],
        ease=2
    ),
    PlantItem(
        name="Dandelion",
        properties={PropertyType.NUTRITIONAL: "45 kcal/100g, Vit A/K", PropertyType.MEDICINAL: "Diuretic, liver support"},
        cultivation_zones=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        ease=1
    ),
    PlantItem(
        name="Cattail",
        properties={PropertyType.NUTRITIONAL: "25 kcal/100g rhizome, starchy", PropertyType.FIBER_UTILITY: "Leaves for weaving/insulation"},
        cultivation_zones=[2, 3, 4, 5, 6, 7, 8],
        ease=3
    ),
    PlantItem(
        name="Wild Blueberry",
        properties={PropertyType.NUTRITIONAL: "57 kcal/100g, antioxidants, Vit C"},
        cultivation_zones=[3, 4, 5, 6],
        ease=2
    ),
    PlantItem(
        name="Nettle",
        properties={PropertyType.NUTRITIONAL: "37 kcal/100g, protein", PropertyType.FIBER_UTILITY: "Strong cordage", PropertyType.MEDICINAL: "Anti-allergy"},
        cultivation_zones=[4, 5, 6, 7, 8],
        ease=2
    ),
    PlantItem(
        name="Burdock",
        properties={PropertyType.NUTRITIONAL: "72 kcal/100g root", PropertyType.MEDICINAL: "Blood purifier, detox"},
        cultivation_zones=[5, 6, 7, 8, 9],
        ease=3
    ),
    PlantItem(
        name="Wild Strawberry",
        properties={PropertyType.NUTRITIONAL: "32 kcal/100g, Vit C, antioxidants"},
        cultivation_zones=[4, 5, 6, 7],
        ease=2
    ),
    PlantItem(
        name="Ramps (Wild Leek)",
        properties={PropertyType.NUTRITIONAL: "61 kcal/100g, sulfur compounds", PropertyType.MEDICINAL: "Digestive aid"},
        cultivation_zones=[4, 5, 6],
        ease=4
    ),
    PlantItem(
        name="Chickweed",
        properties={PropertyType.NUTRITIONAL: "20 kcal/100g, Vit C", PropertyType.MEDICINAL: "Skin soothing"},
        cultivation_zones=[3, 4, 5, 6, 7, 8, 9],
        ease=1
    ),
    PlantItem(
        name="Purslane",
        properties={PropertyType.NUTRITIONAL: "16 kcal/100g, Omega-3 fatty acids", PropertyType.MEDICINAL: "Anti-inflammatory"},
        cultivation_zones=[4, 5, 6, 7, 8, 9, 10],
        ease=1
    ),
    PlantItem(
        name="Lamb's Quarters",
        properties={PropertyType.NUTRITIONAL: "43 kcal/100g, protein, minerals"},
        cultivation_zones=[3, 4, 5, 6, 7, 8, 9, 10],
        ease=2
    ),
    PlantItem(
        name="Plantain",
        properties={PropertyType.MEDICINAL: "Wound healing, anti-inflammatory", PropertyType.NUTRITIONAL: "35 kcal/100g greens"},
        cultivation_zones=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
        ease=1
    ),
    PlantItem(
        name="Yarrow",
        properties={PropertyType.MEDICINAL: "Anti-inflammatory, fever reducer, blood clotting"},
        cultivation_zones=[3, 4, 5, 6, 7, 8, 9],
        ease=2
    ),
    PlantItem(
        name="Elderberry",
        properties={PropertyType.MEDICINAL: "Immune boost, antiviral", PropertyType.NUTRITIONAL: "73 kcal/100g"},
        cultivation_zones=[4, 5, 6, 7],
        ease=3
    ),
    PlantItem(
        name="Willow Bark",
        properties={PropertyType.MEDICINAL: "Natural aspirin, pain relief"},
        cultivation_zones=[3, 4, 5, 6, 7, 8],
        ease=3
    ),
    PlantItem(
        name="Pine Needle",
        properties={PropertyType.NUTRITIONAL: "Vit C tea", PropertyType.MEDICINAL: "Respiratory aid"},
        cultivation_zones=[1, 2, 3, 4, 5, 6],
        ease=2
    ),
    PlantItem(
        name="Acorn (Leached)",
        properties={PropertyType.NUTRITIONAL: "200 kcal/100g flour, carbs"},
        cultivation_zones=[3, 4, 5, 6, 7],
        ease=4
    ),
    PlantItem(
        name="Wild Garlic",
        properties={PropertyType.NUTRITIONAL: "Low cal flavor", PropertyType.MEDICINAL: "Antibacterial"},
        cultivation_zones=[4, 5, 6],
        ease=2
    ),
    PlantItem(
        name="Clover",
        properties={PropertyType.NUTRITIONAL: "25 kcal/100g greens, protein"},
        cultivation_zones=[3, 4, 5, 6, 7, 8, 9],
        ease=1
    ),
    PlantItem(
        name="Rose Hips",
        properties={PropertyType.NUTRITIONAL: "576 kcal/100g dried, Vit C high"},
        cultivation_zones=[3, 4, 5, 6],
        ease=3
    ),
    PlantItem(
        name="Thistle",
        properties={PropertyType.MEDICINAL: "Liver support", PropertyType.NUTRITIONAL: "Low cal root"},
        cultivation_zones=[4, 5, 6, 7],
        ease=3
    ),
    PlantItem(
        name="Serviceberry",
        properties={PropertyType.NUTRITIONAL: "80 kcal/100g berries, antioxidants"},
        cultivation_zones=[3, 4, 5],
        ease=2
    ),
    PlantItem(
        name="Hazelnut",
        properties={PropertyType.NUTRITIONAL: "628 kcal/100g nuts, fats/protein"},
        cultivation_zones=[4, 5, 6],
        ease=3
    ),
    PlantItem(
        name="Wild Raspberry",
        properties={PropertyType.NUTRITIONAL: "52 kcal/100g, Vit C"},
        cultivation_zones=[4, 5, 6],
        ease=2
    ),
    PlantItem(
        name="Garlic Mustard",
        properties={PropertyType.NUTRITIONAL: "Low cal greens", PropertyType.MEDICINAL: "Antiseptic"},
        cultivation_zones=[4, 5, 6, 7],
        ease=1
    ),
    PlantItem(
        name="Wild Ginger",
        properties={PropertyType.MEDICINAL: "Digestive aid, nausea"},
        cultivation_zones=[5, 6, 7],
        ease=4
    ),
    PlantItem(
        name="Jerusalem Artichoke",
        properties={PropertyType.NUTRITIONAL: "73 kcal/100g tuber, inulin"},
        cultivation_zones=[4, 5, 6, 7, 8],
        ease=2
    ),
    PlantItem(
        name="Sumac Berries",
        properties={PropertyType.NUTRITIONAL: "Vit C lemonade", PropertyType.MEDICINAL: "Antioxidant"},
        cultivation_zones=[3, 4, 5, 6],
        ease=3
    ),
    PlantItem(
        name="Blackberry",
        properties={PropertyType.NUTRITIONAL: "43 kcal/100g, fiber"},
        cultivation_zones=[4, 5, 6, 7],
        ease=2
    ),
    PlantItem(
        name="Mullein",
        properties={PropertyType.MEDICINAL: "Respiratory aid", PropertyType.FIBER_UTILITY: "Torch wick"},
        cultivation_zones=[4, 5, 6, 7, 8],
        ease=2
    ),
    PlantItem(
        name="Comfrey",
        properties={PropertyType.MEDICINAL: "Wound healing, bone knit"},
        cultivation_zones=[4, 5, 6, 7],
        ease=3
    ),
    PlantItem(
        name="Honeysuckle",
        properties={PropertyType.MEDICINAL: "Antibacterial, sore throat"},
        cultivation_zones=[5, 6, 7, 8],
        ease=2
    ),
    PlantItem(
        name="Wild Carrot (Queen Anne's Lace)",
        properties={PropertyType.NUTRITIONAL: "Root veggie, 50 kcal/100g", PropertyType.MEDICINAL: "Diuretic"},
        cultivation_zones=[4, 5, 6],
        ease=3
    ),
    PlantItem(
        name="Daylily",
        properties={PropertyType.NUTRITIONAL: "Tubers 50 kcal/100g"},
        cultivation_zones=[3, 4, 5, 6, 7],
        ease=2
    ),
    PlantItem(
        name="Arrowhead (Wapato)",
        properties={PropertyType.NUTRITIONAL: "Tubers 99 kcal/100g"},
        cultivation_zones=[3, 4, 5, 6],
        ease=4
    ),
    PlantItem(
        name="Stinging Nettle",
        properties={PropertyType.MEDICINAL: "Arthritis relief", PropertyType.FIBER_UTILITY: "Cordage"},
        cultivation_zones=[4, 5, 6],
        ease=2
    ),
    PlantItem(
        name="Fireweed",
        properties={PropertyType.NUTRITIONAL: "Shoots 50 kcal/100g", PropertyType.MEDICINAL: "Anti-inflammatory"},
        cultivation_zones=[2, 3, 4, 5],
        ease=2
    ),
    PlantItem(
        name="Wild Mint",
        properties={PropertyType.MEDICINAL: "Digestive, breath", PropertyType.INSECT_REPELLENT: "Mosquito repellent"},
        cultivation_zones=[4, 5, 6, 7],
        ease=1
    ),
    PlantItem(
        name="Hickory Nut",
        properties={PropertyType.NUTRITIONAL: "680 kcal/100g, fats"},
        cultivation_zones=[4, 5, 6],
        ease=3
    ),
    PlantItem(
        name="Pawpaw",
        properties={PropertyType.NUTRITIONAL: "140 kcal/100g fruit"},
        cultivation_zones=[5, 6, 7],
        ease=4
    ),
    PlantItem(
        name="Persimmon",
        properties={PropertyType.NUTRITIONAL: "127 kcal/100g fruit"},
        cultivation_zones=[5, 6, 7, 8],
        ease=3
    ),
    PlantItem(
        name="Walnut (Black)",
        properties={PropertyType.NUTRITIONAL: "618 kcal/100g nuts"},
        cultivation_zones=[4, 5, 6],
        ease=3
    ),
    PlantItem(
        name="Horsetail",
        properties={PropertyType.MEDICINAL: "Silica for bones", PropertyType.FIBER_UTILITY: "Scouring pad"},
        cultivation_zones=[3, 4, 5, 6],
        ease=2
    ),
    PlantItem(
        name="Jewelweed",
        properties={PropertyType.MEDICINAL: "Poison ivy relief"},
        cultivation_zones=[4, 5, 6],
        ease=2
    ),
    PlantItem(
        name="Wild Grape",
        properties={PropertyType.NUTRITIONAL: "69 kcal/100g fruit", PropertyType.FIBER_UTILITY: "Vines for cordage"},
        cultivation_zones=[4, 5, 6, 7],
        ease=2
    ),
    PlantItem(
        name="Sassafras",
        properties={PropertyType.MEDICINAL: "Blood thinner, tea"},
        cultivation_zones=[5, 6, 7],
        ease=3
    ),
    PlantItem(
        name="Sumac",
        properties={PropertyType.NUTRITIONAL: "Vit C beverage"},
        cultivation_zones=[3, 4, 5, 6],
        ease=2
    ),
    PlantItem(
        name="Teasel",
        properties={PropertyType.FIBER_UTILITY: "Carding wool/combing"},
        cultivation_zones=[4, 5, 6],
        ease=3
    ),
    PlantItem(
        name="Violets",
        properties={PropertyType.NUTRITIONAL: "Low cal greens", PropertyType.MEDICINAL: "Cough syrup"},
        cultivation_zones=[4, 5, 6],
        ease=1
    ),
    PlantItem(
        name="Wood Sorrel",
        properties={PropertyType.NUTRITIONAL: "Low cal, lemony Vit C"},
        cultivation_zones=[3, 4, 5, 6],
        ease=1
    ),
    PlantItem(
        name="Beech Nut",
        properties={PropertyType.NUTRITIONAL: "500 kcal/100g, fats"},
        cultivation_zones=[4, 5, 6],
        ease=4
    ),
    PlantItem(
        name="Butternut",
        properties={PropertyType.NUTRITIONAL: "629 kcal/100g nuts"},
        cultivation_zones=[4, 5],
        ease=4
    ),
]

# =============================================================================
# Quick Validation
# =============================================================================

if __name__ == "__main__":
    print("Plants Database Summary")
    print(f"Total Plants: {len(PLANTS)}")
    if len(PLANTS) > 0:
        print("Example Plant:")
        print(PLANTS[0])
    print("All plants loaded.")