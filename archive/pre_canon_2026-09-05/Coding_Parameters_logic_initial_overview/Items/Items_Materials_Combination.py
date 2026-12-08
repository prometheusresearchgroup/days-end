"""
Days End - Combined Items Script for Phase One
This script catalogs an exhaustive list of combined items created from plants, mushrooms, and animal carcasses.
Items are based on survival knowledge, properties, and processes like fermentation, smoking, crafting.
Categories include tools, medicine, poisons, food (e.g., pemmican), preservation methods, weapons, and trapping.

Structure:
- CombinedItem class: Ingredients (from plants/mushrooms/animals), category, description, difficulty (1-5), notes.
- Global COMBINED_ITEMS list: Exhaustive combinations grouped by category.
- Helper functions: Filter by category, simulate crafting (success based on expertise/difficulty).

Data is realistic, drawing from survival guides (e.g., foraging, bushcraft, ethnobotany).
"""

from typing import List, Dict, Optional
from dataclasses import dataclass
from enum import Enum
import random

class Category(Enum):
    TOOL = "tool"
    MEDICINE = "medicine"
    POISON = "poison"
    FOOD = "food"
    PRESERVATION = "preservation"
    WEAPON = "weapon"
    TRAPPING = "trapping"

@dataclass
class CombinedItem:
    name: str
    category: Category
    ingredients: List[str]  # e.g., ["Dandelion roots", "Oyster Mushroom", "Rabbit sinew"]
    description: str  # Use and benefits
    difficulty: int  # 1-5 (1=easy combine, 5=complex process)
    notes: str  # Crafting tips, realism basis

# =============================================================================
# Global Combined Items List (Exhaustive, Grouped by Category)
# =============================================================================

COMBINED_ITEMS: List[CombinedItem] = [
    # Tools (e.g., ropes, needles, baskets from fibers, sinew, bones)
    CombinedItem(
        name="Plant Fiber Rope",
        category=Category.TOOL,
        ingredients=["Cattail leaves", "Dogbane stems", "Flax stems"],
        description="Twisted cordage for binding, traps, or slings. Strong, flexible.",
        difficulty=2,
        notes="Twist fibers into strands, braid for strength. Dries 1-2 days. Basis: Bushcraft rope-making."
    ),
    CombinedItem(
        name="Sinew-Backed Rope",
        category=Category.TOOL,
        ingredients=["Rabbit sinew", "Hemp stems", "Yucca leaves"],
        description="Reinforced rope for bows or heavy loads. Weather-resistant.",
        difficulty=3,
        notes="Soak sinew, twist with fibers. Cures 3 days. Real: Native American bow backing."
    ),
    CombinedItem(
        name="Bone Needle",
        category=Category.TOOL,
        ingredients=["Rabbit bones", "Flint (scavenged)"],
        description="Sewing tool for clothing/repairs. Sharp, durable.",
        difficulty=2,
        notes="Sharpen bone with stone, drill eye with awl. Basis: Paleolithic tools."
    ),
    CombinedItem(
        name="Mushroom Tinder Kit",
        category=Category.TOOL,
        ingredients=["Tinder Polypore", "Birch bark"],
        description="Fire starter. Absorbs sparks easily.",
        difficulty=1,
        notes="Process amadou, store dry. Basis: Historical fire-making."
    ),
    CombinedItem(
        name="Basket",
        category=Category.TOOL,
        ingredients=["Willow branches", "Cattail leaves"],
        description="Storage/carrying container. Waterproof if woven tight.",
        difficulty=3,
        notes="Weave branches/leaves. Takes 4-6 hours. Basis: Traditional basketry."
    ),
    CombinedItem(
        name="Fish Net",
        category=Category.TOOL,
        ingredients=["Hemp fibers", "Sinew from deer"],
        description="For catching fish. Durable mesh.",
        difficulty=4,
        notes="Knot fibers into net. 1-2 days craft. Basis: Primitive fishing."
    ),
    CombinedItem(
        name="Dye from Plants/Mushrooms",
        category=Category.TOOL,
        ingredients=["Goldenrod flowers", "Artist's Conk", "Animal fat"],
        description="Coloring for camouflage/clothing. Natural pigments.",
        difficulty=2,
        notes="Boil plants, mix with fat. Basis: Natural dyeing."
    ),
    # Medicine (poultices, teas, salves from herbs, fats, mushrooms)
    CombinedItem(
        name="Anti-Infection Poultice",
        category=Category.MEDICINE,
        ingredients=["Dandelion leaves", "Garlic cloves", "Animal fat"],
        description="Heals wounds/infections (+20-30 Health Score). Antimicrobial.",
        difficulty=2,
        notes="Crush/mix, apply. Lasts 1-2 days. Basis: Herbal wound care."
    ),
    CombinedItem(
        name="Immune Tea",
        category=Category.MEDICINE,
        ingredients=["Echinacea roots", "Reishi mushroom", "Wild mint leaves"],
        description="Boosts immunity, reduces illness debuff (+15-25 Health).",
        difficulty=1,
        notes="Boil 10 min. Drink daily. Basis: Traditional herbal tea."
    ),
    CombinedItem(
        name="Pain Relief Salve",
        category=Category.MEDICINE,
        ingredients=["Willow bark", "Animal fat", "Aloe vera gel"],
        description="Aspirin-like for pain/fever (-debuffs).",
        difficulty=3,
        notes="Boil bark, mix with fat/gel. Basis: Salicin extraction."
    ),
    CombinedItem(
        name="Anti-Diarrheal Remedy",
        category=Category.MEDICINE,
        ingredients=["Blackberry leaves", "Yarrow flowers", "Chaga mushroom"],
        description="Stops diarrhea from unclean water (+20 Health).",
        difficulty=2,
        notes="Infuse tea. Basis: Tannin-rich astringents."
    ),
    CombinedItem(
        name="Wound Bandage",
        category=Category.MEDICINE,
        ingredients=["Calendula petals", "Lion's Mane fuzzy texture", "Animal leather"],
        description="Antiseptic bandage for cuts (+25 Health).",
        difficulty=3,
        notes="Crush petals, wrap in leather. Basis: Natural antiseptics."
    ),
    CombinedItem(
        name="Antiviral Tincture",
        category=Category.MEDICINE,
        ingredients=["Elderberries", "Shiitake mushroom", "Fermented alcohol (later)"],
        description="Fights viral infections (+30 Health).",
        difficulty=4,
        notes="Steep in water/alcohol. Basis: Elderberry syrup."
    ),
    # Poisons (for aliens, traps, weapons)
    CombinedItem(
        name="Nematode Poison Bait",
        category=Category.POISON,
        ingredients=["Death Cap extract", "Mustard glucosinolates", "Animal meat"],
        description="Bait to weaken/stun alien hosts (10-20% weakness).",
        difficulty=4,
        notes="Mix extracts into meat. Handle carefully—toxic to humans. Basis: Nematicides."
    ),
    CombinedItem(
        name="Parasite Disruptor Arrow Tip",
        category=Category.POISON,
        ingredients=["Fly Agaric ibotenic acid", "Neem azadirachtin", "Bone tip"],
        description="Poisoned tip for weapons (paralyzes nematodes).",
        difficulty=5,
        notes="Dip tip in extract. Basis: Traditional poison arrows."
    ),
    CombinedItem(
        name="Repellent Spray",
        category=Category.POISON,
        ingredients=["Citronella grass", "Tansy thujone", "Water"],
        description="Spray to repel aliens/parasites (reduce detection 20%).",
        difficulty=2,
        notes="Boil and bottle. Basis: Natural repellents."
    ),
    CombinedItem(
        name="Toxic Trap Bait",
        category=Category.POISON,
        ingredients=["False Morel gyromitrin", "Tobacco nicotine", "Animal fat"],
        description="Bait for traps to kill/weaken aliens.",
        difficulty=4,
        notes="Mix into fat ball. Deadly—use externally. Basis: Mycotoxin poisons."
    ),
    # Food Items (combinations like pemmican, broth)
    CombinedItem(
        name="Pemmican",
        category=Category.FOOD,
        ingredients=["Animal meat (dried)", "Animal fat", "Berries (dried)"],
        description="High-calorie survival bar (500-600 kcal/100g, long-shelf).",
        difficulty=3,
        notes="Dry meat/berries, mix with melted fat. Stores 1+ year. Basis: Native American preservation."
    ),
    CombinedItem(
        name="Bone Broth",
        category=Category.FOOD,
        ingredients=["Animal bones", "Water", "Vegetables (carrots/onions if available)"],
        description="Nutrient-rich soup (100-200 kcal/cup, minerals/collagen).",
        difficulty=2,
        notes="Boil bones 12-24 hrs. Heals minor debuffs. Basis: Traditional stock."
    ),
    CombinedItem(
        name="Fermented Vegetable Pickles",
        category=Category.FOOD,
        ingredients=["Cabbage/beets/carrot", "Salt (scavenged)", "Water"],
        description="Probiotic preserved veg (50-100 kcal/100g, Vit C).",
        difficulty=3,
        notes="Salt brine ferment 5-14 days. Stores 6+ months. Basis: Sauerkraut."
    ),
    CombinedItem(
        name="Smoked Jerky",
        category=Category.FOOD,
        ingredients=["Animal meat", "Salt/herbs (e.g., garlic mustard)"],
        description="Dried preserved meat (300 kcal/100g, protein).",
        difficulty=3,
        notes="Salt, smoke over fire 6-12 hrs. Stores 3-6 months. Basis: Jerky preservation."
    ),
    CombinedItem(
        name="Mushroom Stew",
        category=Category.FOOD,
        ingredients=["Oyster/Shiitake mushrooms", "Wild greens (nettle)", "Animal broth"],
        description="Hearty soup (100 kcal/cup, vitamins).",
        difficulty=2,
        notes="Boil 30 min. Boosts health. Basis: Wild mushroom soup."
    ),
    CombinedItem(
        name="Fat-Rendered Lard Bar",
        category=Category.FOOD,
        ingredients=["Animal fat", "Berries/nuts if available"],
        description="High-fat energy bar (900 kcal/100g).",
        difficulty=2,
        notes="Melt fat, mix, cool. Stores 6+ months. Basis: Rendered tallow."
    ),
    # Preservation Methods (processes as "items")
    CombinedItem(
        name="Fermentation Jar",
        category=Category.PRESERVATION,
        ingredients=["Glass jar (scavenged)", "Salt", "Vegetables/mushrooms"],
        description="Preserves food via lactic acid (extends shelf 6+ months).",
        difficulty=3,
        notes="Pack with brine, seal 5-21 days. Basis: Lacto-fermentation."
    ),
    CombinedItem(
        name="Smoking Rack",
        category=Category.PRESERVATION,
        ingredients=["Wood branches", "Animal hide", "Fire tinder (polypore)"],
        description="Smokes meat/fish for preservation (shelf 3-6 months).",
        difficulty=3,
        notes="Build rack, smoke low heat 6-24 hrs. Basis: Smokehouse method."
    ),
    CombinedItem(
        name="Drying Mat",
        category=Category.PRESERVATION,
        ingredients=["Cattail leaves", "Bamboo stems"],
        description="Sun/air dries herbs/berries (shelf 6-12 months).",
        difficulty=2,
        notes="Weave mat, lay out in sun 2-5 days. Basis: Solar drying."
    ),
    # Weapons
    CombinedItem(
        name="Bone Spear",
        category=Category.WEAPON,
        ingredients=["Deer bone", "Sinew", "Flint tip"],
        description="Piercing weapon for hunting/defense.",
        difficulty=3,
        notes="Sharpen bone, bind tip with sinew. Basis: Primitive spears."
    ),
    CombinedItem(
        name="Poisoned Arrow",
        category=Category.WEAPON,
        ingredients=["Dogbane shaft", "Feathers (fowl)", "Death Cap extract"],
        description="Ranged weapon with alien-weakening poison.",
        difficulty=4,
        notes="Fletch shaft, dip tip in extract. Basis: Poison arrows."
    ),
    CombinedItem(
        name="Sinew Bow",
        category=Category.WEAPON,
        ingredients=["Yew wood", "Deer sinew", "Animal glue (fat)"],
        description="Ranged bow for hunting.",
        difficulty=5,
        notes="Bend wood, back with sinew. Cures 7 days. Basis: Composite bows."
    ),
    CombinedItem(
        name="Club from Bone",
        category=Category.WEAPON,
        ingredients=["Large animal bone", "Sinew wrap"],
        description="Melee bludgeon for close combat.",
        difficulty=2,
        notes="Wrap handle for grip. Basis: Bone clubs."
    ),
    # Trapping
    CombinedItem(
        name="Snare Trap",
        category=Category.TRAPPING,
        ingredients=["Sinew/rope from hemp", "Branch trigger"],
        description="Passive trap for small game.",
        difficulty=2,
        notes="Set loop on trail. Check daily. Basis: Basic snares."
    ),
    CombinedItem(
        name="Deadfall Trap",
        category=Category.TRAPPING,
        ingredients=["Rock/log", "Stick trigger", "Bait (berries)"],
        description="Weight trap for medium game.",
        difficulty=3,
        notes="Balance rock on trigger. Basis: Figure-4 deadfall."
    ),
    CombinedItem(
        name="Pit Trap",
        category=Category.TRAPPING,
        ingredients=["Dig hole", "Sharpened stakes from bamboo", "Camouflage (leaves)"],
        description="Fall trap for large game.",
        difficulty=4,
        notes="Dig 2-3m deep, line with stakes. Basis: Pit traps."
    ),
    CombinedItem(
        name="Fish Weir",
        category=Category.TRAPPING,
        ingredients=["Stakes from willow", "Net from flax"],
        description="River trap for fish.",
        difficulty=3,
        notes="Build V-shape in stream. Basis: Primitive weirs."
    ),
    CombinedItem(
        name="Poison Bait Trap",
        category=Category.TRAPPING,
        ingredients=["Meat bait", "Fly Agaric poison", "Snare setup"],
        description="Baited trap for aliens/small game.",
        difficulty=4,
        notes="Poison bait, set snare. Basis: Baited poisons."
    )
]

# =============================================================================
# Helper Functions
# =============================================================================

def filter_by_category(category: Category) -> List[CombinedItem]:
    """Filter items by category."""
    return [item for item in COMBINED_ITEMS if item.category == category]

def simulate_crafting(expertise_effectiveness: float = 100.0, difficulty: int = 3) -> bool:
    """Simulate crafting success (random based on difficulty/expertise)."""
    success_chance = min(1.0, 0.7 + (expertise_effectiveness - 100) / 200 - (difficulty * 0.05))
    return random.random() < success_chance

# =============================================================================
# Example Usage
# =============================================================================

if __name__ == "__main__":
    # Example: Filter tools
    tools = filter_by_category(Category.TOOL)
    print(f"Tools ({len(tools)}):")
    for tool in tools[:3]:
        print(f"- {tool.name}: Difficulty {tool.difficulty}, Ingredients {tool.ingredients}")
    
    # Example: Craft simulation
    if simulate_crafting(150.0, 3):
        print("\nCrafting success!")
    else:
        print("\nCrafting failed - try again with higher expertise.")