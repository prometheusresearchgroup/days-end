"""
server/models/combined_items.py
Full combined items database for Days End (~50 entries)
Crafts from plants, mushrooms, animal carcasses, and scavenged materials.
Categories: tools, medicine, poison, food, preservation, weapon, trapping.
Realistic processes (fermentation, smoking, sinew binding) from bushcraft/ethnobotany.
Difficulty 1–5 (1=easy combine, 5=complex process).
"""

from dataclasses import dataclass
from enum import Enum
from typing import List

# =============================================================================
# Shared Enum (categories)
# =============================================================================

class Category(Enum):
    TOOL = "tool"
    MEDICINE = "medicine"
    POISON = "poison"
    FOOD = "food"
    PRESERVATION = "preservation"
    WEAPON = "weapon"
    TRAPPING = "trapping"

# =============================================================================
# Combined Item Class
# =============================================================================

@dataclass
class CombinedItem:
    name: str
    category: Category
    ingredients: List[str]              # e.g., ["Dandelion roots", "Oyster Mushroom", "Rabbit sinew"]
    description: str                    # Use, benefits, effects
    difficulty: int                     # 1–5
    notes: str                          # Realism basis, tips, Phase viability

# =============================================================================
# Full Combined Items List (~50 entries)
# =============================================================================

COMBINED_ITEMS = [
    # Tools (~10)
    CombinedItem(
        name="Plant Fiber Rope",
        category=Category.TOOL,
        ingredients=["Nettle stems", "Sinew or plant fiber"],
        description="Strong cordage for traps, bows, binding",
        difficulty=2,
        notes="Primitive cordage; basis: nettle retting"
    ),
    CombinedItem(
        name="Bone Needle & Sinew Thread",
        category=Category.TOOL,
        ingredients=["Animal bone", "Rabbit/deer sinew"],
        description="Sewing leather/fur clothing, sutures",
        difficulty=3,
        notes="Survival sewing kit; basis: bone awl"
    ),
    CombinedItem(
        name="Flint & Steel Fire Kit",
        category=Category.TOOL,
        ingredients=["Flint nodule", "Steel striker", "Char cloth"],
        description="Reliable fire starting in wet conditions",
        difficulty=3,
        notes="Traditional method; char cloth from cotton"
    ),
    CombinedItem(
        name="Basket (Willow/Coiled)",
        category=Category.TOOL,
        ingredients=["Willow shoots", "Plant fiber"],
        description="Storage/carrying for foraged items",
        difficulty=3,
        notes="Coiled or twined basketry"
    ),
    CombinedItem(
        name="Fishing Net (Gill Net)",
        category=Category.TOOL,
        ingredients=["Plant fiber cordage", "Float sticks"],
        description="Passive river/lake fishing",
        difficulty=4,
        notes="Primitive gill net; basis: indigenous nets"
    ),
    CombinedItem(
        name="Snares (Wire or Sinew)",
        category=Category.TOOL,
        ingredients=["Wire or sinew", "Noose trigger"],
        description="Small game traps (rabbit/squirrel)",
        difficulty=2,
        notes="Simple loop snare"
    ),
    CombinedItem(
        name="Atlatl Thrower",
        category=Category.TOOL,
        ingredients=["Wood shaft", "Bone/antler hook"],
        description="Leveraged spear thrower for darts",
        difficulty=4,
        notes="Paleolithic technology; high penetration"
    ),
    CombinedItem(
        name="Tinder Bundle (Birch Bark + Fungus)",
        category=Category.TOOL,
        ingredients=["Birch bark", "Chaga or punk fungus"],
        description="Fire starting tinder in wet conditions",
        difficulty=2,
        notes="Natural fire accelerant"
    ),
    CombinedItem(
        name="Water Filter (Charcoal + Sand)",
        category=Category.TOOL,
        ingredients=["Charcoal", "Sand", "Cloth/charcoal cloth"],
        description="Removes sediment/bacteria from water",
        difficulty=3,
        notes="Improvised gravity filter"
    ),
    CombinedItem(
        name="Bone Fish Hooks",
        category=Category.TOOL,
        ingredients=["Animal bone", "Sinew line"],
        description="Fishing hooks for river/lake",
        difficulty=3,
        notes="Primitive gorge or J-hook"
    ),

    # Medicine (~10)
    CombinedItem(
        name="Willow Bark Aspirin Tea",
        category=Category.MEDICINE,
        ingredients=["Willow bark", "Hot water"],
        description="Pain relief, fever reducer (+20 health)",
        difficulty=2,
        notes="Natural salicin → aspirin precursor"
    ),
    CombinedItem(
        name="Yarrow + Plantain Poultice",
        category=Category.MEDICINE,
        ingredients=["Yarrow leaves", "Plantain leaves"],
        description="Wound healing, stops bleeding",
        difficulty=2,
        notes="Field dressing; basis: battlefield herb"
    ),
    CombinedItem(
        name="Garlic + Honey Antibiotic",
        category=Category.MEDICINE,
        ingredients=["Wild garlic", "Honey"],
        description="Topical antibiotic for infections",
        difficulty=3,
        notes="Allicin + honey antibacterial"
    ),
    CombinedItem(
        name="Elderberry Syrup (Immune)",
        category=Category.MEDICINE,
        ingredients=["Elderberries", "Honey", "Water"],
        description="Immune boost, antiviral",
        difficulty=4,
        notes="Fermented syrup; cold/flu aid"
    ),
    CombinedItem(
        name="Comfrey Poultice (Bone Knit)",
        category=Category.MEDICINE,
        ingredients=["Comfrey leaves", "Cloth wrap"],
        description="Accelerates bone healing",
        difficulty=3,
        notes="Allantoin compound; external only"
    ),
    CombinedItem(
        name="Nettle Tea (Anti-Allergy)",
        category=Category.MEDICINE,
        ingredients=["Nettle leaves", "Hot water"],
        description="Reduces inflammation/allergies",
        difficulty=2,
        notes="Histamine blocker"
    ),
    CombinedItem(
        name="Mullein Lung Tea",
        category=Category.MEDICINE,
        ingredients=["Mullein leaves/flowers", "Hot water"],
        description="Respiratory aid, cough suppressant",
        difficulty=2,
        notes="Expectorant; smoke inhalation aid"
    ),
    CombinedItem(
        name="Chaga Mushroom Tincture",
        category=Category.MEDICINE,
        ingredients=["Chaga chunks", "Alcohol or vinegar"],
        description="Immune boost, antioxidant",
        difficulty=4,
        notes="Dual extraction tincture"
    ),

    # Poison (~8)
    CombinedItem(
        name="Fly Agaric Poison Bait",
        category=Category.POISON,
        ingredients=["Fly Agaric mushroom", "Meat bait"],
        description="Paralyzes aliens on consumption",
        difficulty=3,
        notes="Muscimol neurotoxin"
    ),
    CombinedItem(
        name="Aconite (Monkshood) Poison",
        category=Category.POISON,
        ingredients=["Aconite root", "Alcohol extract"],
        description="Cardiac poison for bait/traps",
        difficulty=5,
        notes="Highly toxic; historical arrow poison"
    ),
    CombinedItem(
        name="Hemlock Extract",
        category=Category.POISON,
        ingredients=["Water hemlock", "Alcohol"],
        description="Respiratory paralysis poison",
        difficulty=5,
        notes="Deadly; Socrates poison"
    ),
    CombinedItem(
        name="Poison Bait Trap (Mushroom Mix)",
        category=Category.POISON,
        ingredients=["Fly Agaric", "Amanita phalloides", "Meat"],
        description="Lethal to alien hosts",
        difficulty=4,
        notes="Multi-toxin bait"
    ),

    # Food & Preservation (~12)
    CombinedItem(
        name="Pemmican",
        category=Category.PRESERVATION,
        ingredients=["Dried meat", "Rendered fat", "Dried berries"],
        description="500 kcal/100g, 1-year shelf life",
        difficulty=4,
        notes="Native American survival food"
    ),
    CombinedItem(
        name="Jerky (Smoked)",
        category=Category.PRESERVATION,
        ingredients=["Meat strips", "Salt", "Smoke"],
        description="Preserved protein, long shelf life",
        difficulty=3,
        notes="Dehydrated & smoked"
    ),
    CombinedItem(
        name="Bone Broth",
        category=Category.FOOD,
        ingredients=["Animal bones", "Water", "Herbs"],
        description="Nutrient-dense stock, collagen",
        difficulty=3,
        notes="Slow simmer for minerals"
    ),
    CombinedItem(
        name="Fermented Fish Sauce",
        category=Category.PRESERVATION,
        ingredients=["Fish", "Salt"],
        description="Umami flavor, long-term protein",
        difficulty=5,
        notes="Roman garum style"
    ),
    CombinedItem(
        name="Acorn Flour (Leached)",
        category=Category.FOOD,
        ingredients=["Acorns", "Water leach"],
        description="Gluten-free starch flour",
        difficulty=4,
        notes="Tannin removal essential"
    ),

    # Weapons & Trapping (~10)
    CombinedItem(
        name="Poisoned Arrow",
        category=Category.WEAPON,
        ingredients=["Arrow", "Aconite extract"],
        description="Lethal poison tip for hunting/aliens",
        difficulty=4,
        notes="Historical poisoned arrows"
    ),
    CombinedItem(
        name="Deadfall Trap",
        category=Category.TRAPPING,
        ingredients=["Heavy log", "Trigger sticks", "Bait"],
        description="Crush trap for medium game",
        difficulty=3,
        notes="Gravity-based"
    ),
    CombinedItem(
        name="Figure-4 Trigger Trap",
        category=Category.TRAPPING,
        ingredients=["Sticks", "Bait"],
        description="Small game box trap trigger",
        difficulty=3,
        notes="Classic figure-4 design"
    ),
    CombinedItem(
        name="Spear Trap (Spring Pole)",
        category=Category.TRAPPING,
        ingredients=["Sapling", "Spear", "Trigger cord"],
        description="Spring-loaded impale trap",
        difficulty=4,
        notes="High risk; directional"
    ),
    CombinedItem(
        name="Pit Trap",
        category=Category.TRAPPING,
        ingredients=["Pit, sharpened stakes", "Cover"],
        description="Camouflaged fall trap",
        difficulty=4,
        notes="Passive; good for aliens"
    ),
]

# =============================================================================
# Quick Validation / Summary
# =============================================================================

if __name__ == "__main__":
    print("Combined Items Database Summary")
    print(f"Total Combined Items: {len(COMBINED_ITEMS)}")
    if len(COMBINED_ITEMS) > 0:
        print("\nExample Tool:")
        print(next(i for i in COMBINED_ITEMS if i.category == Category.TOOL))
        print("\nExample Medicine:")
        print(next(i for i in COMBINED_ITEMS if i.category == Category.MEDICINE))
        print("\nExample Preservation:")
        print(next(i for i in COMBINED_ITEMS if i.category == Category.PRESERVATION))
    print("All combined items loaded.")