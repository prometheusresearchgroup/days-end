"""
Days End - Phase One Plants and Forgeable Foods Item List Script
This script catalogs all plants and forgeable foods discussed as in-game items.
Each item is structured for easy integration into game systems (e.g., inventory, foraging, cultivation, bunker use).
Properties include nutritional, medicinal, poisonous_to_aliens, fiber_utility, and additional suggestions like insect_repellent or water_source.

Structure:
- PlantItem class: For multi-property plants with cultivation details.
- SimpleFoodItem class: For quick forgeable wild edibles (berries, roots, greens).
- Global lists: PLANTS (extensive plants), FORGEABLE_FOODS (simple edibles).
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
    WATER_SOURCE = "water_source"

# Class for complex plants (multi-property, cultivatable)
@dataclass
class PlantItem:
    name: str
    properties: Dict[PropertyType, str]  # e.g., {PropertyType.NUTRITIONAL: "80 kcal/100g, Vit C"}
    cultivation_zones: List[int]  # USDA zones (1-13 global proxy)
    ease: int  # 1-5 (1=easy forage, 5=hard cultivate)
    calories_per_unit: float  # kcal per 100g or standard unit
    water_content_l: float  # L per unit (hydration value)
    medicinal_heal: int  # Health score restore (0-50)
    alien_weakness: float  # Stun/weaken chance % (0-20)
    utility_uses: List[str]  # e.g., ["ropes", "shelter"]
    notes: str  # Planting/harvesting tips

# Class for simple forgeable foods (quick sustenance, less complex)
@dataclass
class SimpleFoodItem:
    name: str
    calories_per_unit: float  # kcal per 100g or unit
    water_content_l: float  # L per unit
    properties: Dict[PropertyType, str]  # Optional multi-properties
    ease: int  # 1-5
    notes: str  # Foraging tips

# =============================================================================
# Global Plants List (Extensive, Multi-Property)
# =============================================================================

PLANTS: List[PlantItem] = [
    # Nutritional Primary
    PlantItem(
        name="Potatoes",
        properties={
            PropertyType.NUTRITIONAL: "80-100 kcal/100g, vitamins C/B6, potassium",
            PropertyType.MEDICINAL: "Starch poultice for burns",
            PropertyType.POISONOUS_TO_ALIENS: "Solanine disrupts nematodes",
            PropertyType.FIBER_UTILITY: "Vines for cordage"
        },
        cultivation_zones=[3,4,5,6,7,8,9,10],
        ease=3,
        calories_per_unit=90.0,
        water_content_l=0.8,
        medicinal_heal=10,
        alien_weakness=5.0,
        utility_uses=["cordage"],
        notes="Plant tubers spring; harvest 3-4 months. Stores 6+ months cool/dark."
    ),
    PlantItem(
        name="Sweet Potatoes",
        properties={
            PropertyType.NUTRITIONAL: "90 kcal/100g, vitamin A, fiber",
            PropertyType.MEDICINAL: "Anti-inflammatory leaves",
            PropertyType.POISONOUS_TO_ALIENS: "Oxalates deter nematodes",
            PropertyType.FIBER_UTILITY: "Vines for ropes"
        },
        cultivation_zones=[8,9,10,11],
        ease=3,
        calories_per_unit=90.0,
        water_content_l=0.7,
        medicinal_heal=15,
        alien_weakness=6.0,
        utility_uses=["ropes"],
        notes="Plant slips spring; harvest 3-5 months. Thrives in poor soil, stores 4-6 months."
    ),
    PlantItem(
        name="Beans",
        properties={
            PropertyType.NUTRITIONAL: "120-150 kcal/100g dry, protein, fiber",
            PropertyType.MEDICINAL: "Folate for immune boost",
            PropertyType.POISONOUS_TO_ALIENS: "Lectins toxic to parasites",
            PropertyType.FIBER_UTILITY: "Stalks for weaving"
        },
        cultivation_zones=[3,4,5,6,7,8,9,10],
        ease=2,
        calories_per_unit=135.0,
        water_content_l=0.1,
        medicinal_heal=8,
        alien_weakness=7.0,
        utility_uses=["weaving"],
        notes="Plant seeds spring; harvest 2-3 months. Nitrogen-fixer, dries for long storage."
    ),
    PlantItem(
        name="Corn/Maize",
        properties={
            PropertyType.NUTRITIONAL: "80-100 kcal/100g, carbs, B vitamins",
            PropertyType.MEDICINAL: "Silk tea for UTIs",
            PropertyType.POISONOUS_TO_ALIENS: "Alkaloids inhibit nematode reproduction",
            PropertyType.FIBER_UTILITY: "Husks for cordage/baskets"
        },
        cultivation_zones=[4,5,6,7,8,9],
        ease=4,
        calories_per_unit=90.0,
        water_content_l=0.6,
        medicinal_heal=10,
        alien_weakness=5.5,
        utility_uses=["cordage", "baskets"],
        notes="Plant seeds spring; harvest 2-3 months. Space-intensive, stores as dry kernels 1+ year."
    ),
    PlantItem(
        name="Peas",
        properties={
            PropertyType.NUTRITIONAL: "80 kcal/100g, protein, vitamins A/C",
            PropertyType.MEDICINAL: "Anti-inflammatory pods",
            PropertyType.POISONOUS_TO_ALIENS: "Saponins disrupt parasite membranes",
            PropertyType.FIBER_UTILITY: "Vines for trellises/ropes"
        },
        cultivation_zones=[3,4,5,6,7,8,9],
        ease=2,
        calories_per_unit=80.0,
        water_content_l=0.7,
        medicinal_heal=12,
        alien_weakness=6.5,
        utility_uses=["trellises", "ropes"],
        notes="Plant seeds early spring; harvest 2 months. Nitrogen-fixer, freezes/dries well."
    ),
    PlantItem(
        name="Rice",
        properties={
            PropertyType.NUTRITIONAL: "130 kcal/100g, carbs, B vitamins",
            PropertyType.MEDICINAL: "Bran for digestion",
            PropertyType.POISONOUS_TO_ALIENS: "Silica in husks repels nematodes",
            PropertyType.FIBER_UTILITY: "Straw for thatch/ropes"
        },
        cultivation_zones=[8,9,10,11,12],
        ease=5,
        calories_per_unit=130.0,
        water_content_l=0.1,
        medicinal_heal=8,
        alien_weakness=8.0,
        utility_uses=["thatch", "ropes"],
        notes="Plant seeds spring; harvest 3-6 months. Needs water, stores 1+ year dry."
    ),
    PlantItem(
        name="Wheat",
        properties={
            PropertyType.NUTRITIONAL: "340 kcal/100g dry, carbs, protein",
            PropertyType.MEDICINAL: "Gluten-free varieties for allergies",
            PropertyType.POISONOUS_TO_ALIENS: "Alkaloids toxic to soil parasites",
            PropertyType.FIBER_UTILITY: "Straw for bedding/ropes"
        },
        cultivation_zones=[3,4,5,6,7,8],
        ease=4,
        calories_per_unit=340.0,
        water_content_l=0.1,
        medicinal_heal=5,
        alien_weakness=5.0,
        utility_uses=["bedding", "ropes"],
        notes="Plant seeds fall/spring; harvest 3-4 months. Stores as grain 1+ year."
    ),
    PlantItem(
        name="Carrots",
        properties={
            PropertyType.NUTRITIONAL: "41 kcal/100g, vitamin A, fiber",
            PropertyType.MEDICINAL: "Root poultice for wounds",
            PropertyType.POISONOUS_TO_ALIENS: "Furanocoumarins deter nematodes",
            PropertyType.FIBER_UTILITY: "Tops for tea/cordage"
        },
        cultivation_zones=[3,4,5,6,7,8,9,10],
        ease=2,
        calories_per_unit=41.0,
        water_content_l=0.9,
        medicinal_heal=15,
        alien_weakness=6.0,
        utility_uses=["cordage"],
        notes="Plant seeds spring; harvest 2-3 months. Stores in cool sand 4-6 months."
    ),
    PlantItem(
        name="Spinach",
        properties={
            PropertyType.NUTRITIONAL: "23 kcal/100g, iron, vitamins A/C/K",
            PropertyType.MEDICINAL: "Anti-inflammatory",
            PropertyType.POISONOUS_TO_ALIENS: "Oxalates inhibit parasite absorption",
            PropertyType.FIBER_UTILITY: "Leaves for wrapping"
        },
        cultivation_zones=[3,4,5,6,7,8,9],
        ease=2,
        calories_per_unit=23.0,
        water_content_l=0.9,
        medicinal_heal=10,
        alien_weakness=4.0,
        utility_uses=["wrapping"],
        notes="Plant seeds spring/fall; harvest 1-2 months. Bolts in heat, freezes well."
    ),
    PlantItem(
        name="Sugar Beets",
        properties={
            PropertyType.NUTRITIONAL: "43 kcal/100g, sugar, folate",
            PropertyType.MEDICINAL: "Beetroot for blood pressure",
            PropertyType.POISONOUS_TO_ALIENS: "Saponins toxic to nematodes",
            PropertyType.FIBER_UTILITY: "Tops for greens/cordage"
        },
        cultivation_zones=[3,4,5,6,7,8,9],
        ease=3,
        calories_per_unit=43.0,
        water_content_l=0.8,
        medicinal_heal=12,
        alien_weakness=7.0,
        utility_uses=["cordage"],
        notes="Plant seeds spring; harvest 3-4 months. Stores 4-6 months cool."
    ),
    # Medicinal Primary
    PlantItem(
        name="Willow",
        properties={
            PropertyType.NUTRITIONAL: "Low (bark tea)",
            PropertyType.MEDICINAL: "Salicin for pain/fever (aspirin-like)",
            PropertyType.POISONOUS_TO_ALIENS: "Tannins anti-parasitic",
            PropertyType.FIBER_UTILITY: "Branches for baskets/ropes"
        },
        cultivation_zones=[2,3,4,5,6,7,8,9],
        ease=2,
        calories_per_unit=10.0,
        water_content_l=0.1,
        medicinal_heal=25,
        alien_weakness=8.0,
        utility_uses=["baskets", "ropes"],
        notes="Forage bark; plant cuttings spring, harvest anytime. Fast-growing."
    ),
    PlantItem(
        name="Dandelion",
        properties={
            PropertyType.NUTRITIONAL: "45 kcal/100g leaves, vitamins A/K",
            PropertyType.MEDICINAL: "Diuretic, liver tonic for infections",
            PropertyType.POISONOUS_TO_ALIENS: "Latex repels nematodes",
            PropertyType.FIBER_UTILITY: "Roots for coffee substitute"
        },
        cultivation_zones=[3,4,5,6,7,8,9,10],
        ease=1,
        calories_per_unit=45.0,
        water_content_l=0.9,
        medicinal_heal=20,
        alien_weakness=5.0,
        utility_uses=["coffee substitute"],
        notes="Forage year-round; self-seeds, no planting needed."
    ),
    PlantItem(
        name="Stinging Nettle",
        properties={
            PropertyType.NUTRITIONAL: "42 kcal/100g, iron, vitamins A/C",
            PropertyType.MEDICINAL: "Anti-inflammatory tea for allergies/infections",
            PropertyType.POISONOUS_TO_ALIENS: "Formic acid disrupts parasites",
            PropertyType.FIBER_UTILITY: "Stems for cordage/netting"
        },
        cultivation_zones=[3,4,5,6,7,8,9],
        ease=2,
        calories_per_unit=42.0,
        water_content_l=0.9,
        medicinal_heal=22,
        alien_weakness=6.0,
        utility_uses=["cordage", "netting"],
        notes="Forage spring (gloves); plant seeds spring, harvest leaves."
    ),
    PlantItem(
        name="Garlic",
        properties={
            PropertyType.NUTRITIONAL: "149 kcal/100g, vitamins",
            PropertyType.MEDICINAL: "Antimicrobial for infections/wounds",
            PropertyType.POISONOUS_TO_ALIENS: "Allicin highly toxic to nematodes",
            PropertyType.FIBER_UTILITY: "Scapes for weaving"
        },
        cultivation_zones=[3,4,5,6,7,8,9],
        ease=3,
        calories_per_unit=149.0,
        water_content_l=0.6,
        medicinal_heal=30,
        alien_weakness=10.0,
        utility_uses=["weaving"],
        notes="Plant cloves fall; harvest summer (8-9 months). Stores 6+ months."
    ),
    PlantItem(
        name="Aloe Vera",
        properties={
            PropertyType.NUTRITIONAL: "Low (gel)",
            PropertyType.MEDICINAL: "Burn/wound healing, anti-inflammatory",
            PropertyType.POISONOUS_TO_ALIENS: "Aloin deters parasites",
            PropertyType.FIBER_UTILITY: "Gel for soap/hygiene"
        },
        cultivation_zones=[9,10,11,12],
        ease=2,
        calories_per_unit=10.0,
        water_content_l=0.95,
        medicinal_heal=35,
        alien_weakness=7.0,
        utility_uses=["soap"],
        notes="Plant offsets spring; harvest gel anytime. Indoor in cold zones."
    ),
    PlantItem(
        name="Goldenrod",
        properties={
            PropertyType.NUTRITIONAL: "Low (tea)",
            PropertyType.MEDICINAL: "Anti-inflammatory for UTIs/infections",
            PropertyType.POISONOUS_TO_ALIENS: "Saponins toxic to nematodes",
            PropertyType.FIBER_UTILITY: "Stems for arrows/ropes"
        },
        cultivation_zones=[3,4,5,6,7,8,9],
        ease=1,
        calories_per_unit=5.0,
        water_content_l=0.1,
        medicinal_heal=20,
        alien_weakness=6.5,
        utility_uses=["arrows", "ropes"],
        notes="Forage fall; self-seeds."
    ),
    PlantItem(
        name="Yarrow",
        properties={
            PropertyType.NUTRITIONAL: "Low",
            PropertyType.MEDICINAL: "Wound staunching, fever reducer",
            PropertyType.POISONOUS_TO_ALIENS: "Thujone repels parasites",
            PropertyType.FIBER_UTILITY: "Stems for fire starters"
        },
        cultivation_zones=[3,4,5,6,7,8,9],
        ease=1,
        calories_per_unit=5.0,
        water_content_l=0.1,
        medicinal_heal=25,
        alien_weakness=5.0,
        utility_uses=["fire starters"],
        notes="Forage summer; plant seeds spring."
    ),
    PlantItem(
        name="Oregon Grape",
        properties={
            PropertyType.NUTRITIONAL: "50 kcal/berries",
            PropertyType.MEDICINAL: "Antimicrobial berberine for infections",
            PropertyType.POISONOUS_TO_ALIENS: "Berberine kills nematodes",
            PropertyType.FIBER_UTILITY: "Bark for dye/rope"
        },
        cultivation_zones=[5,6,7,8,9],
        ease=3,
        calories_per_unit=50.0,
        water_content_l=0.5,
        medicinal_heal=28,
        alien_weakness=9.0,
        utility_uses=["dye", "rope"],
        notes="Plant berries spring; harvest fall."
    ),
    PlantItem(
        name="Echinacea",
        properties={
            PropertyType.NUTRITIONAL: "Low",
            PropertyType.MEDICINAL: "Immune booster for colds/infections",
            PropertyType.POISONOUS_TO_ALIENS: "Alkylamides anti-parasitic",
            PropertyType.FIBER_UTILITY: "Roots for tea"
        },
        cultivation_zones=[3,4,5,6,7,8,9],
        ease=3,
        calories_per_unit=5.0,
        water_content_l=0.1,
        medicinal_heal=22,
        alien_weakness=7.5,
        utility_uses=["tea"],
        notes="Plant seeds spring; harvest roots year 3."
    ),
    PlantItem(
        name="Calendula",
        properties={
            PropertyType.NUTRITIONAL: "Low",
            PropertyType.MEDICINAL: "Antiseptic for wounds/skin infections",
            PropertyType.POISONOUS_TO_ALIENS: "Triterpenoids deter nematodes",
            PropertyType.FIBER_UTILITY: "Petals for dye"
        },
        cultivation_zones=[5,6,7,8,9,10],
        ease=2,
        calories_per_unit=5.0,
        water_content_l=0.1,
        medicinal_heal=20,
        alien_weakness=6.0,
        utility_uses=["dye"],
        notes="Plant seeds spring; harvest flowers summer."
    ),
    # Poisonous to Aliens Primary
    PlantItem(
        name="Marigold",
        properties={
            PropertyType.NUTRITIONAL: "Low (petals)",
            PropertyType.MEDICINAL: "Antiseptic",
            PropertyType.POISONOUS_TO_ALIENS: "Thiophenes kill nematodes",
            PropertyType.FIBER_UTILITY: "Insect repellent"
        },
        cultivation_zones=[2,3,4,5,6,7,8,9,10,11],
        ease=2,
        calories_per_unit=10.0,
        water_content_l=0.1,
        medicinal_heal=15,
        alien_weakness=10.0,
        utility_uses=["repellent"],
        notes="Plant seeds spring; harvest flowers summer. Companion plant."
    ),
    PlantItem(
        name="Neem",
        properties={
            PropertyType.NUTRITIONAL: "Low",
            PropertyType.MEDICINAL: "Antiviral",
            PropertyType.POISONOUS_TO_ALIENS: "Azadirachtin disrupts reproduction",
            PropertyType.FIBER_UTILITY: "Oil for soap/repellent"
        },
        cultivation_zones=[10,11,12],
        ease=4,
        calories_per_unit=5.0,
        water_content_l=0.1,
        medicinal_heal=25,
        alien_weakness=12.0,
        utility_uses=["soap", "repellent"],
        notes="Plant seeds spring; harvest leaves year-round. Tree, 3-5 years mature."
    ),
    PlantItem(
        name="Mustard",
        properties={
            PropertyType.NUTRITIONAL: "25 kcal/100g greens",
            PropertyType.MEDICINAL: "Poultice for chest infections",
            PropertyType.POISONOUS_TO_ALIENS: "Glucosinolates toxic to nematodes",
            PropertyType.FIBER_UTILITY: "Seeds for oil"
        },
        cultivation_zones=[5,6,7,8,9,10],
        ease=2,
        calories_per_unit=25.0,
        water_content_l=0.9,
        medicinal_heal=18,
        alien_weakness=9.0,
        utility_uses=["oil"],
        notes="Plant seeds spring; harvest greens 1 month."
    ),
    PlantItem(
        name="Chrysanthemum",
        properties={
            PropertyType.NUTRITIONAL: "Low",
            PropertyType.MEDICINAL: "Insecticide tea",
            PropertyType.POISONOUS_TO_ALIENS: "Pyrethrins paralyze parasites",
            PropertyType.FIBER_UTILITY: "Flowers for dye"
        },
        cultivation_zones=[5,6,7,8,9],
        ease=3,
        calories_per_unit=5.0,
        water_content_l=0.1,
        medicinal_heal=15,
        alien_weakness=10.5,
        utility_uses=["dye"],
        notes="Plant seeds spring; harvest flowers fall."
    ),
    PlantItem(
        name="Tobacco",
        properties={
            PropertyType.NUTRITIONAL: "Low",
            PropertyType.MEDICINAL: "Poultice for wounds",
            PropertyType.POISONOUS_TO_ALIENS: "Nicotine lethal to nematodes",
            PropertyType.FIBER_UTILITY: "Leaves for repellent"
        },
        cultivation_zones=[8,9,10,11],
        ease=4,
        calories_per_unit=5.0,
        water_content_l=0.1,
        medicinal_heal=20,
        alien_weakness=11.0,
        utility_uses=["repellent"],
        notes="Plant seeds spring; harvest leaves 2-3 months. Non-THC varieties."
    ),
    # Fiber/Utility Primary
    PlantItem(
        name="Cattail",
        properties={
            PropertyType.NUTRITIONAL: "100 kcal/rhizome",
            PropertyType.MEDICINAL: "Poultice for wounds",
            PropertyType.POISONOUS_TO_ALIENS: "Astringents deter parasites",
            PropertyType.FIBER_UTILITY: "Leaves for ropes/mats, fluff for insulation"
        },
        cultivation_zones=[3,4,5,6,7,8,9,10],
        ease=1,
        calories_per_unit=100.0,
        water_content_l=0.8,
        medicinal_heal=15,
        alien_weakness=4.0,
        utility_uses=["ropes", "mats", "insulation"],
        notes="Forage year-round; self-spreads in wet soil. Harvest leaves summer."
    ),
    PlantItem(
        name="Bamboo",
        properties={
            PropertyType.NUTRITIONAL: "Low (shoots)",
            PropertyType.MEDICINAL: "Silica for wounds",
            PropertyType.POISONOUS_TO_ALIENS: "Cyanogenic glycosides toxic to parasites",
            PropertyType.FIBER_UTILITY: "Stems for tools/ropes/shelter"
        },
        cultivation_zones=[6,7,8,9,10,11,12],
        ease=3,
        calories_per_unit=20.0,
        water_content_l=0.5,
        medicinal_heal=10,
        alien_weakness=5.0,
        utility_uses=["tools", "ropes", "shelter"],
        notes="Plant rhizomes spring; harvest canes year 3+. Fast-growing."
    ),
    PlantItem(
        name="Flax",
        properties={
            PropertyType.NUTRITIONAL: "530 kcal/100g seeds, omega-3",
            PropertyType.MEDICINAL: "Oil for skin",
            PropertyType.POISONOUS_TO_ALIENS: "Linamarin deters nematodes",
            PropertyType.FIBER_UTILITY: "Stems for linen/ropes"
        },
        cultivation_zones=[3,4,5,6,7,8],
        ease=4,
        calories_per_unit=530.0,
        water_content_l=0.1,
        medicinal_heal=12,
        alien_weakness=6.0,
        utility_uses=["linen", "ropes"],
        notes="Plant seeds spring; harvest stems 3 months. Retting for fiber."
    ),
    PlantItem(
        name="Hemp",
        properties={
            PropertyType.NUTRITIONAL: "550 kcal/100g seeds, protein",
            PropertyType.MEDICINAL: "Anti-inflammatory",
            PropertyType.POISONOUS_TO_ALIENS: "Cannabinoids disrupt parasites",
            PropertyType.FIBER_UTILITY: "Stems for ropes/cloth"
        },
        cultivation_zones=[3,4,5,6,7,8,9],
        ease=3,
        calories_per_unit=550.0,
        water_content_l=0.1,
        medicinal_heal=15,
        alien_weakness=7.0,
        utility_uses=["ropes", "cloth"],
        notes="Plant seeds spring; harvest stalks 3-4 months. Non-THC varieties."
    ),
    PlantItem(
        name="Yucca",
        properties={
            PropertyType.NUTRITIONAL: "Low (flowers)",
            PropertyType.MEDICINAL: "Soaproot for wounds",
            PropertyType.POISONOUS_TO_ALIENS: "Saponins kill nematodes",
            PropertyType.FIBER_UTILITY: "Leaves for cordage/needles"
        },
        cultivation_zones=[5,6,7,8,9,10],
        ease=2,
        calories_per_unit=20.0,
        water_content_l=0.5,
        medicinal_heal=18,
        alien_weakness=8.5,
        utility_uses=["cordage", "needles"],
        notes="Forage leaves; plant offsets spring. Harvest anytime."
    ),
    PlantItem(
        name="Dogbane",
        properties={
            PropertyType.NUTRITIONAL: "Low",
            PropertyType.MEDICINAL: "Root tea for heart",
            PropertyType.POISONOUS_TO_ALIENS: "Cardenolides toxic to parasites",
            PropertyType.FIBER_UTILITY: "Stems for strong ropes"
        },
        cultivation_zones=[3,4,5,6,7,8,9],
        ease=3,
        calories_per_unit=5.0,
        water_content_l=0.1,
        medicinal_heal=20,
        alien_weakness=9.0,
        utility_uses=["ropes"],
        notes="Forage summer; plant seeds fall. Harvest stalks winter."
    ),
    # Additional Suggestions
    PlantItem(
        name="Citronella Grass",
        properties={
            PropertyType.NUTRITIONAL: "Low",
            PropertyType.MEDICINAL: "Antifungal oil",
            PropertyType.POISONOUS_TO_ALIENS: "Citronellal disrupts nematode sensing",
            PropertyType.INSECT_REPELLENT: "Oil repels bugs/parasites",
            PropertyType.FIBER_UTILITY: "Leaves for tea/repellent sprays"
        },
        cultivation_zones=[9,10,11,12],
        ease=2,
        calories_per_unit=5.0,
        water_content_l=0.1,
        medicinal_heal=15,
        alien_weakness=8.0,
        utility_uses=["repellent sprays"],
        notes="Plant clumps spring; harvest leaves year-round. Tropical grass."
    ),
    PlantItem(
        name="Cactus (Opuntia spp.)",
        properties={
            PropertyType.NUTRITIONAL: "20 kcal/pad, vitamins",
            PropertyType.MEDICINAL: "Pulp for hydration/wounds",
            PropertyType.POISONOUS_TO_ALIENS: "Oxalates deter parasites",
            PropertyType.WATER_SOURCE: "Pads hold water",
            PropertyType.FIBER_UTILITY: "Spines for needles"
        },
        cultivation_zones=[9,10,11],
        ease=2,
        calories_per_unit=20.0,
        water_content_l=0.9,
        medicinal_heal=20,
        alien_weakness=5.0,
        utility_uses=["needles"],
        notes="Forage pads; plant segments spring. Arid survivor, harvest year-round."
    ),
    PlantItem(
        name="Tansy",
        properties={
            PropertyType.NUTRITIONAL: "Low",
            PropertyType.MEDICINAL: "Wormwood-like for digestion",
            PropertyType.POISONOUS_TO_ALIENS: "Thujone lethal to nematodes",
            PropertyType.INSECT_REPELLENT: "Strong scent deters bugs/parasites",
            PropertyType.FIBER_UTILITY: "Stems for dye"
        },
        cultivation_zones=[3,4,5,6,7,8],
        ease=2,
        calories_per_unit=5.0,
        water_content_l=0.1,
        medicinal_heal=18,
        alien_weakness=10.0,
        utility_uses=["dye"],
        notes="Plant seeds spring; harvest flowers summer. Toxic in excess."
    ),
]

# =============================================================================
# Global Forgeable Foods List (Simple Wild Edibles: Berries, Roots, Greens)
# =============================================================================

FORGEABLE_FOODS: List[SimpleFoodItem] = [
    SimpleFoodItem(
        name="Wild Blueberries",
        calories_per_unit=57.0,  # per 100g
        water_content_l=0.85,
        properties={PropertyType.NUTRITIONAL: "Vit C, antioxidants", PropertyType.MEDICINAL: "Anti-diarrheal"},
        ease=1,
        notes="Forage summer; bushes in acidic soil (zones 3-7). Quick pick, spoils 3-5 days."
    ),
    SimpleFoodItem(
        name="Blackberries",
        calories_per_unit=43.0,
        water_content_l=0.88,
        properties={PropertyType.NUTRITIONAL: "Fiber, Vit K", PropertyType.MEDICINAL: "Leaf tea for stomach"},
        ease=1,
        notes="Forage late summer; thorny brambles (zones 5-9). Freezes well."
    ),
    SimpleFoodItem(
        name="Elderberries",
        calories_per_unit=73.0,
        water_content_l=0.8,
        properties={PropertyType.NUTRITIONAL: "Vit C", PropertyType.MEDICINAL: "Immune boost, but cook to avoid toxicity"},
        ease=2,
        notes="Forage fall; shrubs (zones 3-8). Raw toxic; cook for jam/tea."
    ),
    SimpleFoodItem(
        name="Wild Strawberries",
        calories_per_unit=32.0,
        water_content_l=0.91,
        properties={PropertyType.NUTRITIONAL: "Vit C, manganese", PropertyType.MEDICINAL: "Leaf tea for diarrhea"},
        ease=1,
        notes="Forage spring-summer; ground cover (zones 4-9). Small but abundant."
    ),
    SimpleFoodItem(
        name="Burdock Root",
        calories_per_unit=72.0,
        water_content_l=0.8,
        properties={PropertyType.NUTRITIONAL: "Fiber, inulin", PropertyType.MEDICINAL: "Detox, blood purifier"},
        ease=3,
        notes="Dig roots fall; biennial (zones 3-7). Boil to eat."
    ),
    SimpleFoodItem(
        name="Jerusalem Artichoke (Root)",
        calories_per_unit=73.0,
        water_content_l=0.75,
        properties={PropertyType.NUTRITIONAL: "Inulin, potassium", PropertyType.MEDICINAL: "Digestive aid"},
        ease=2,
        notes="Forage tubers fall; perennial (zones 3-9). Stores in ground."
    ),
    SimpleFoodItem(
        name="Wild Yam Root",
        calories_per_unit=118.0,
        water_content_l=0.75,
        properties={PropertyType.NUTRITIONAL: "Carbs, Vit B6", PropertyType.MEDICINAL: "Anti-spasmodic for cramps"},
        ease=4,
        notes="Dig tubers fall; vines (zones 5-9). Some species toxic raw."
    ),
    SimpleFoodItem(
        name="Purslane (Green)",
        calories_per_unit=16.0,
        water_content_l=0.93,
        properties={PropertyType.NUTRITIONAL: "Omega-3, Vit A", PropertyType.MEDICINAL: "Anti-inflammatory"},
        ease=1,
        notes="Forage summer; succulent weed (zones 2-11). Eat raw/cooked."
    ),
    SimpleFoodItem(
        name="Chickweed (Green)",
        calories_per_unit=20.0,
        water_content_l=0.9,
        properties={PropertyType.NUTRITIONAL: "Vit C, iron", PropertyType.MEDICINAL: "Skin soothing"},
        ease=1,
        notes="Forage spring-fall; ground cover (zones 4-7). Salad green."
    ),
    SimpleFoodItem(
        name="Lamb's Quarters (Green)",
        calories_per_unit=43.0,
        water_content_l=0.84,
        properties={PropertyType.NUTRITIONAL: "Vit A/C, calcium", PropertyType.MEDICINAL: "Mild laxative"},
        ease=1,
        notes="Forage summer; weed (zones 3-10). Cook like spinach."
    ),
    # Add more if needed (e.g., ramps, morels from earlier)
    SimpleFoodItem(
        name="Ramps/Wild Leeks",
        calories_per_unit=60.0,
        water_content_l=0.8,
        properties={PropertyType.NUTRITIONAL: "Vit C/K", PropertyType.MEDICINAL: "Antimicrobial"},
        ease=3,
        notes="Forage spring; woodlands (zones 3-7). Sustainable pick."
    ),
    SimpleFoodItem(
        name="Morel Mushrooms",
        calories_per_unit=31.0,
        water_content_l=0.9,
        properties={PropertyType.NUTRITIONAL: "Protein, B vitamins", PropertyType.MEDICINAL: "Immune-boosting"},
        ease=3,
        notes="Forage spring; woods (zones 4-7). Cook to avoid toxins."
    ),
]

# =============================================================================
# Helper Functions
# =============================================================================

def filter_plants_by_zone(zone: int) -> List[PlantItem]:
    """Filter plants by cultivation zone."""
    return [plant for plant in PLANTS if zone in plant.cultivation_zones]

def filter_by_property(property_type: PropertyType) -> List[PlantItem]:
    """Filter plants by specific property."""
    return [plant for plant in PLANTS if property_type in plant.properties]

def simulate_foraging(expertise_effectiveness: float = 100.0, zone: int = 5) -> Optional[PlantItem]:
    """Simulate foraging a plant in a zone (random based on ease/rarity)."""
    candidates = filter_plants_by_zone(zone)
    if not candidates:
        return None
    
    # Weight by ease (easier plants more likely)
    weights = [1 / plant.ease for plant in candidates]
    selected = random.choices(candidates, weights=weights)[0]
    
    # Success chance scaled by expertise
    success_chance = min(1.0, 0.7 + (expertise_effectiveness - 100) / 200)
    if random.random() < success_chance:
        return selected
    return None

def simulate_food_yield(item: SimpleFoodItem, expertise_effectiveness: float = 100.0) -> Dict:
    """Simulate yield from forging/food item (calories/water scaled by effectiveness)."""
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
    # Example: Filter plants for zone 5 (Minneapolis temperate)
    zone_5_plants = filter_plants_by_zone(5)
    print(f"Plants for Zone 5 ({len(zone_5_plants)}):")
    for plant in zone_5_plants[:3]:  # First 3 for brevity
        print(f"- {plant.name}: Zones {plant.cultivation_zones}, Ease {plant.ease}")
    
    # Example: Forage simulation
    foraged = simulate_foraging(150.0, 5)
    if foraged:
        print(f"\nForaged: {foraged.name} - Properties: {foraged.properties}")
    
    # Example: Food yield simulation
    berry = FORGEABLE_FOODS[0]  # Wild Blueberries
    yield_data = simulate_food_yield(berry, 200.0)
    print(f"\nYield from {berry.name}: {yield_data['calories']} kcal, {yield_data['water_l']} L")