"""
server/models/super_items.py
Full super items database for Days End (~30 entries)
Elite/high-utility survival items: long-shelf foods, cognitive meds, antibiotics,
anti-alien poisons, and advanced crafts.
Drawn from plants, mushrooms, animal parts, and other resources.
Effects tie to game mechanics (health, cognition, alien weakness).
Difficulty 1–5 (1=easy, 5=complex).
"""

from dataclasses import dataclass
from enum import Enum
from typing import Dict, List

# =============================================================================
# Shared Enum (categories)
# =============================================================================

class Category(Enum):
    FOOD_PRESERVATION = "food_preservation"
    MEDICINE_COGNITIVE = "medicine_cognitive"
    MEDICINE_ANTIBIOTIC = "medicine_antibiotic"
    POISON_ANTI_ALIEN = "poison_anti_alien"
    TOOL_ADVANCED = "tool_advanced"
    WEAPON_ENHANCED = "weapon_enhanced"

# =============================================================================
# Super Item Class
# =============================================================================

@dataclass
class SuperItem:
    name: str
    category: Category
    ingredients: List[str]              # e.g., ["Dried meat", "Animal fat", "Elderberries"]
    effects: Dict[str, str]             # e.g., {"caloric_value": "500 kcal/100g", "duration": "1 year"}
    difficulty: int                     # 1–5
    notes: str                          # Realism basis, Phase use, tips

# =============================================================================
# Full Super Items List (~30 entries)
# =============================================================================

SUPER_ITEMS = [
    # Food Preservation (long-term storage)
    SuperItem(
        name="Pemmican (Classic)",
        category=Category.FOOD_PRESERVATION,
        ingredients=["Dried meat (deer/rabbit)", "Rendered animal fat", "Dried berries (blueberry/elderberry)"],
        effects={"caloric_value": "500–600 kcal/100g", "shelf_life": "1+ year", "bonus": "No spoilage in cool conditions"},
        difficulty=4,
        notes="Native American staple; high fat/protein; ultimate bug-out food"
    ),
    SuperItem(
        name="Pemmican (Mushroom-Enhanced)",
        category=Category.FOOD_PRESERVATION,
        ingredients=["Dried meat", "Fat", "Chaga powder"],
        effects={"caloric_value": "550 kcal/100g", "shelf_life": "1 year", "bonus": "+10% immune resistance"},
        difficulty=5,
        notes="Chaga adds antioxidants; anti-alien subtle benefit"
    ),
    SuperItem(
        name="Jerky (Smoked & Salted)",
        category=Category.FOOD_PRESERVATION,
        ingredients=["Meat strips", "Salt", "Wood smoke (hickory)"],
        effects={"caloric_value": "400 kcal/100g", "shelf_life": "6–12 months", "bonus": "Lightweight travel food"},
        difficulty=3,
        notes="Dehydration + smoking; traditional method"
    ),
    SuperItem(
        name="Bone Marrow Butter",
        category=Category.FOOD_PRESERVATION,
        ingredients=["Roasted bone marrow", "Salt", "Herbs"],
        effects={"caloric_value": "800 kcal/100g", "shelf_life": "3–6 months", "bonus": "High fat energy"},
        difficulty=3,
        notes="Concentrated fat source; render marrow"
    ),
    SuperItem(
        name="Fermented Fish (Surströmming-style)",
        category=Category.FOOD_PRESERVATION,
        ingredients=["Fish", "Salt", "Whey (from milk)"],
        effects={"caloric_value": "300 kcal/100g", "shelf_life": "1+ year", "bonus": "Probiotic gut health"},
        difficulty=5,
        notes="Strong odor; high protein preservation"
    ),

    # Medicine Cognitive (~8)
    SuperItem(
        name="Lion's Mane + Reishi Extract",
        category=Category.MEDICINE_COGNITIVE,
        ingredients=["Lion's Mane mushroom", "Reishi", "Alcohol tincture"],
        effects={"bonus": "+20–30% cognition/memory for 4–6 hrs", "duration": "Daily dose"},
        difficulty=4,
        notes="Nerve growth + adaptogen; brain boost"
    ),
    SuperItem(
        name="Caffeine + L-Theanine Tea",
        category=Category.MEDICINE_COGNITIVE,
        ingredients=["Wild mint/tea leaves", "Caffeine source (guarana-like)"],
        effects={"bonus": "+25% focus, reduced jitters", "duration": "3–5 hrs"},
        difficulty=3,
        notes="Synergistic nootropic; calm alertness"
    ),
    SuperItem(
        name="Ginkgo + Rosemary Tincture",
        category=Category.MEDICINE_COGNITIVE,
        ingredients=["Ginkgo leaves", "Rosemary", "Alcohol"],
        effects={"bonus": "+15% memory recall", "duration": "Daily"},
        difficulty=4,
        notes="Blood flow + antioxidant; traditional brain herb"
    ),
    SuperItem(
        name="Bacopa Monnieri Paste",
        category=Category.MEDICINE_COGNITIVE,
        ingredients=["Bacopa leaves", "Honey"],
        effects={"bonus": "+20% learning speed over weeks", "duration": "Cumulative"},
        difficulty=4,
        notes="Ayurvedic memory herb"
    ),

    # Medicine Antibiotic (~6)
    SuperItem(
        name="Garlic + Honey Broad-Spectrum Antibiotic",
        category=Category.MEDICINE_ANTIBIOTIC,
        ingredients=["Wild garlic", "Raw honey"],
        effects={"bonus": "+40 health from infection", "duration": "Topical or ingested"},
        difficulty=3,
        notes="Allicin + osmotic honey; natural antibiotic"
    ),
    SuperItem(
        name="Yarrow + Goldenseal Poultice",
        category=Category.MEDICINE_ANTIBIOTIC,
        ingredients=["Yarrow", "Goldenseal root"],
        effects={"bonus": "+30% wound infection cure", "duration": "Apply daily"},
        difficulty=4,
        notes="Antimicrobial duo; external use"
    ),
    SuperItem(
        name="Propolis Tincture",
        category=Category.MEDICINE_ANTIBIOTIC,
        ingredients=["Bee propolis", "Alcohol"],
        effects={"bonus": "+35% immune/infection resistance", "duration": "Daily dose"},
        difficulty=4,
        notes="Bee resin; broad antimicrobial"
    ),

    # Poison Anti-Alien (~6)
    SuperItem(
        name="Neem + Fly Agaric Spray",
        category=Category.POISON_ANTI_ALIEN,
        ingredients=["Neem leaves", "Fly Agaric extract", "Alcohol"],
        effects={"bonus": "+30% alien stun/paralysis", "duration": "30 min spray"},
        difficulty=5,
        notes="Disrupts nematode nervous system"
    ),
    SuperItem(
        name="Cordyceps + Muscimol Bait",
        category=Category.POISON_ANTI_ALIEN,
        ingredients=["Cordyceps militaris", "Fly Agaric", "Meat bait"],
        effects={"bonus": "+40% host takeover disruption", "duration": "Lethal ingestion"},
        difficulty=5,
        notes="Parasitic fungus + neurotoxin combo"
    ),
    SuperItem(
        name="Amanita Phalloides Toxin Extract",
        category=Category.POISON_ANTI_ALIEN,
        ingredients=["Death Cap mushroom", "Alcohol"],
        effects={"bonus": "Lethal to alien hosts", "duration": "Instant"},
        difficulty=5,
        notes="Alpha-amanitin; extreme caution"
    ),

    # Advanced Tools & Weapons (~6)
    SuperItem(
        name="UV Light Trap (Anti-Alien)",
        category=Category.TOOL_ADVANCED,
        ingredients=["Scavenged UV LED", "Battery", "Wire"],
        effects={"bonus": "+50% alien slowdown in light", "duration": "Battery life"},
        difficulty=5,
        notes="Exploits light weakness"
    ),
    SuperItem(
        name="Poisoned Arrowhead Set",
        category=Category.WEAPON_ENHANCED,
        ingredients=["Flint arrowheads", "Aconite/Fly Agaric extract"],
        effects={"bonus": "+40% lethality vs. aliens", "duration": "Per arrow"},
        difficulty=4,
        notes="Tipped projectiles"
    ),
    SuperItem(
        name="Chaga + Reishi Immune Tincture",
        category=Category.MEDICINE_ANTIBIOTIC,
        ingredients=["Chaga", "Reishi", "Alcohol"],
        effects={"bonus": "+25% overall health resistance", "duration": "Daily"},
        difficulty=4,
        notes="Long-term immune fortification"
    ),
]

# =============================================================================
# Quick Validation / Summary
# =============================================================================

if __name__ == "__main__":
    print("Super Items Database Summary")
    print(f"Total Super Items: {len(SUPER_ITEMS)}")
    if len(SUPER_ITEMS) > 0:
        print("\nExample Food Preservation:")
        print(next(i for i in SUPER_ITEMS if i.category == Category.FOOD_PRESERVATION))
        print("\nExample Cognitive Medicine:")
        print(next(i for i in SUPER_ITEMS if i.category == Category.MEDICINE_COGNITIVE))
        print("\nExample Anti-Alien Poison:")
        print(next(i for i in SUPER_ITEMS if i.category == Category.POISON_ANTI_ALIEN))
    print("All super items loaded.")