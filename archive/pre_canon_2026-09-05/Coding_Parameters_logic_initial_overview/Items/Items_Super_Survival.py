"""
Days End - Phase One Super Items List Script
This script catalogs 'super items' with high survival utility, including long-lasting foods like pemmican, cognitive-performance medicines, life-saving antibiotics, and poisons that increase alien vulnerability.
Items are crafted or discovered from plants, mushrooms, animal carcasses, and other resources discussed.
Each item is structured for game integration (e.g., crafting, use, effects).

Structure:
- SuperItem class: Ingredients, category, description, effects (e.g., bonuses, duration), difficulty (1-5), notes.
- Global SUPER_ITEMS list: Exhaustive, grouped by category (Food/Preservation, Medicines, Poisons).
- Helper functions: Filter by category, simulate crafting/use (random based on expertise/difficulty).

Effects tie to game mechanics (e.g., expertise bonuses, health restore, alien weakness).
"""

from typing import List, Dict, Optional
from dataclasses import dataclass
from enum import Enum
import random

class Category(Enum):
    FOOD_PRESERVATION = "food_preservation"
    MEDICINE_COGNITIVE = "medicine_cognitive"
    MEDICINE_ANTIBIOTIC = "medicine_antibiotic"
    POISON_ANTI_ALIEN = "poison_anti_alien"

@dataclass
class SuperItem:
    name: str
    category: Category
    ingredients: List[str]  # e.g., ["Dried meat", "Animal fat", "Berries"]
    description: str  # Use and benefits
    effects: Dict[str, str]  # e.g., {"caloric_value": "500 kcal/100g", "duration": "1 year shelf life", "bonus": "+20% cognition for 4 hrs"}
    difficulty: int  # 1-5 (1=easy combine, 5=complex process)
    notes: str  # Crafting tips, realism basis

# =============================================================================
# Global Super Items List (Exhaustive, Grouped by Category)
# =============================================================================

SUPER_ITEMS: List[SuperItem] = [
    # Food/Preservation (high caloric, long-lasting like pemmican)
    SuperItem(
        name="Pemmican",
        category=Category.FOOD_PRESERVATION,
        ingredients=["Dried animal meat (e.g., deer/rabbit)", "Rendered animal fat", "Dried berries (e.g., blueberries/juneberries)"],
        description="Compact, nutrient-dense survival food bar. High calorie, portable, long-shelf life.",
        effects={
            "caloric_value": "500-600 kcal/100g",
            "shelf_life": "1+ year if sealed",
            "bonus": "+satiation (reduces hunger drain 20%)"
        },
        difficulty=3,
        notes="Dry meat/berries, mix with melted fat, form bars. Basis: Native American/Explorer ration; high energy, prevents scurvy with berries."
    ),
    SuperItem(
        name="Hardtack",
        category=Category.FOOD_PRESERVATION,
        ingredients=["Wheat flour", "Water", "Salt"],
        description="Long-lasting biscuit for base calories. Indefinite shelf if dry.",
        effects={
            "caloric_value": "400 kcal/100g",
            "shelf_life": "Indefinite dry",
            "bonus": "Basic sustenance (no hunger debuff)"
        },
        difficulty=2,
        notes="Mix dough, bake low heat. Soak to eat. Basis: Military/sailor ration."
    ),
    SuperItem(
        name="Smoked Jerky Strips",
        category=Category.FOOD_PRESERVATION,
        ingredients=["Animal meat (e.g., deer/boar)", "Salt", "Herbs (e.g., garlic mustard)"],
        description="Dried, smoked meat strips for protein on the go.",
        effects={
            "caloric_value": "300-400 kcal/100g",
            "shelf_life": "3-6 months",
            "bonus": "+protein (reduces fatigue 15%)"
        },
        difficulty=3,
        notes="Slice meat, salt/smoke over fire 6-12 hrs. Basis: Traditional jerky."
    ),
    SuperItem(
        name="Fermented Vegetable Mix",
        category=Category.FOOD_PRESERVATION,
        ingredients=["Vegetables (e.g., carrots/beets)", "Salt", "Water"],
        description="Probiotic pickled veg for Vit C and digestion.",
        effects={
            "caloric_value": "50-100 kcal/100g",
            "shelf_life": "6+ months",
            "bonus": "+immune (reduces infection risk 20%)"
        },
        difficulty=3,
        notes="Brine ferment 5-21 days. Basis: Sauerkraut/kimchi."
    ),
    SuperItem(
        name="Nutrient Broth",
        category=Category.FOOD_PRESERVATION,
        ingredients=["Animal bones/organs", "Vegetables (e.g., dandelion/nettle)", "Water"],
        description="Boiled bone soup for minerals/collagen.",
        effects={
            "caloric_value": "100-200 kcal/cup",
            "shelf_life": "3-5 days fresh, longer canned",
            "bonus": "+health recovery ( +5-10 Health Score)"
        },
        difficulty=2,
        notes="Boil 12-24 hrs. Basis: Bone broth for nutrition."
    ),
    SuperItem(
        name="Dried Mushroom Mix",
        category=Category.FOOD_PRESERVATION,
        ingredients=["Mushrooms (e.g., oyster/chanterelle)", "Salt"],
        description="Dehydrated fungi for protein/vitamins.",
        effects={
            "caloric_value": "250-350 kcal/100g dry",
            "shelf_life": "6-12 months",
            "bonus": "+vitamins (reduces debuffs 10%)"
        },
        difficulty=2,
        notes="Air/sun dry 2-5 days. Rehydrate to eat."
    ),
    # Medicines (Cognitive Performance Bonuses)
    SuperItem(
        name="Lion's Mane Tea",
        category=Category.MEDICINE_COGNITIVE,
        ingredients=["Lion's Mane mushroom", "Hot water"],
        description="Mushroom tea for cognitive enhancement.",
        effects={
            "bonus": "+20% cognition/expertise effectiveness for 4 hrs",
            "duration": "Temporary (4 hrs)",
            "heal": "+10 Health Score"
        },
        difficulty=1,
        notes="Steep dried mushroom 10 min. Basis: Hericenones for nerve growth."
    ),
    SuperItem(
        name="Ginkgo Extract Tincture",
        category=Category.MEDICINE_COGNITIVE,
        ingredients=["Ginkgo leaves (if available)", "Alcohol/fermented liquid", "Honey"],
        description="Herbal tincture for memory/focus.",
        effects={
            "bonus": "+15% cognition/speed for 6 hrs",
            "duration": "Temporary (6 hrs)",
            "heal": "+5 Health Score"
        },
        difficulty=3,
        notes="Steep leaves in alcohol 7 days. Basis: Improves blood flow to brain."
    ),
    SuperItem(
        name="Reishi Cognition Elixir",
        category=Category.MEDICINE_COGNITIVE,
        ingredients=["Reishi mushroom", "Ginseng root (if available)", "Honey"],
        description="Immune/cognitive boost elixir.",
        effects={
            "bonus": "+25% cognition/resistance for 3 hrs",
            "duration": "Temporary (3 hrs)",
            "heal": "+15 Health Score"
        },
        difficulty=4,
        notes="Boil, strain, add honey. Basis: Triterpenes for mental clarity."
    ),
    SuperItem(
        name="Bacopa Infusion",
        category=Category.MEDICINE_COGNITIVE,
        ingredients=["Bacopa leaves (tropical zones)", "Hot water"],
        description="Herbal infusion for memory enhancement.",
        effects={
            "bonus": "+18% cognition/learning for 5 hrs",
            "duration": "Temporary (5 hrs)",
            "heal": "+8 Health Score"
        },
        difficulty=2,
        notes="Steep 15 min. Basis: Bacosides for brain function."
    ),
    SuperItem(
        name="Rhodiola Energy Shot",
        category=Category.MEDICINE_COGNITIVE,
        ingredients=["Rhodiola root (cold zones)", "Honey"],
        description="Root extract for mental stamina.",
        effects={
            "bonus": "+22% performance/fatigue resistance for 4 hrs",
            "duration": "Temporary (4 hrs)",
            "heal": "+12 Health Score"
        },
        difficulty=3,
        notes="Crush root, mix with honey. Basis: Adaptogen for stress."
    ),
    # Medicines (Life-Saving Antibiotics)
    SuperItem(
        name="Garlic Antibiotic Paste",
        category=Category.MEDICINE_ANTIBIOTIC,
        ingredients=["Garlic cloves", "Honey", "Animal fat"],
        description="Natural paste for bacterial infections.",
        effects={
            "heal": "+40 Health Score, cures infection",
            "bonus": "Reduces infection risk 50% for 3 days"
        },
        difficulty=2,
        notes="Crush garlic, mix with honey/fat. Basis: Allicin antibacterial."
    ),
    SuperItem(
        name="Honey Wound Dressing",
        category=Category.MEDICINE_ANTIBIOTIC,
        ingredients=["Honey (scavenged/foraged)", "Clean cloth"],
        description="Antibacterial dressing for wounds.",
        effects={
            "heal": "+35 Health Score, prevents infection"
        },
        difficulty=1,
        notes="Apply honey to cloth. Basis: Enzymatic hydrogen peroxide."
    ),
    SuperItem(
        name="Oregano Oil Extract",
        category=Category.MEDICINE_ANTIBIOTIC,
        ingredients=["Oregano leaves", "Animal fat/oil"],
        description="Concentrated oil for infections.",
        effects={
            "heal": "+45 Health Score, strong antibiotic"
        },
        difficulty=3,
        notes="Infuse leaves in fat. Basis: Carvacrol/thymol antibacterial."
    ),
    SuperItem(
        name="Usnea Lichen Tincture",
        category=Category.MEDICINE_ANTIBIOTIC,
        ingredients=["Usnea lichen", "Alcohol/water"],
        description="Lichen tincture for respiratory infections.",
        effects={
            "heal": "+38 Health Score, cures lung issues"
        },
        difficulty=3,
        notes="Steep in liquid 7 days. Basis: Usnic acid antibiotic."
    ),
    SuperItem(
        name="Propolis Salve",
        category=Category.MEDICINE_ANTIBIOTIC,
        ingredients=["Bee propolis (scavenged)", "Animal fat"],
        description="Bee resin salve for wounds/infections.",
        effects={
            "heal": "+42 Health Score, antimicrobial"
        },
        difficulty=4,
        notes="Melt with fat. Basis: Flavonoids in propolis."
    ),
    # Poisons (Increase Alien Vulnerability)
    SuperItem(
        name="Death Cap Extract Poison",
        category=Category.POISON_ANTI_ALIEN,
        ingredients=["Death Cap mushroom", "Alcohol solvent"],
        description="Potent toxin to increase alien vulnerability ( +20% stun chance).",
        difficulty=5,
        notes="Distill extract. Deadly to humans—use on weapons/bait. Basis: Amatoxins."
    ),
    SuperItem(
        name="Neem-Azadirachtin Spray",
        category=Category.POISON_ANTI_ALIEN,
        ingredients=["Neem leaves", "Water/fat"],
        description="Spray to disrupt alien reproduction ( +15% weakness).",
        difficulty=3,
        notes="Boil leaves, spray. Basis: Azadirachtin anti-feedant."
    ),
    SuperItem(
        name="Fly Agaric Paralytic Dip",
        category=Category.POISON_ANTI_ALIEN,
        ingredients=["Fly Agaric mushroom", "Animal fat"],
        description="Weapon dip to paralyze aliens ( +25% stun).",
        difficulty=4,
        notes="Boil, mix with fat. Basis: Ibotenic acid neurotoxin."
    ),
    SuperItem(
        name="Mustard Glucosinolate Bait",
        category=Category.POISON_ANTI_ALIEN,
        ingredients=["Mustard seeds", "Animal meat"],
        description="Bait to make aliens sluggish ( +18% vulnerability).",
        difficulty=2,
        notes="Crush seeds into meat. Basis: Glucosinolates enzymatic toxin."
    ),
    SuperItem(
        name="Tobacco Nicotine Trap Poison",
        category=Category.POISON_ANTI_ALIEN,
        ingredients=["Tobacco leaves", "Water"],
        description="Liquid poison for traps ( +22% alien weakness).",
        difficulty=3,
        notes="Steep leaves. Basis: Nicotine insecticide."
    )
]

# =============================================================================
# Helper Functions
# =============================================================================

def filter_by_category(category: Category) -> List[SuperItem]:
    """Filter items by category."""
    return [item for item in SUPER_ITEMS if item.category == category]

def simulate_crafting(expertise_effectiveness: float = 100.0, difficulty: int = 3) -> bool:
    """Simulate crafting success (random based on difficulty/expertise)."""
    success_chance = min(1.0, 0.7 + (expertise_effectiveness - 100) / 200 - (difficulty * 0.05))
    return random.random() < success_chance

def simulate_use_effect(item: SuperItem, expertise_effectiveness: float = 100.0) -> Dict:
    """Simulate use effects (e.g., health restore, bonus application)."""
    base_effects = item.effects.copy()
    adjusted_effects = {}
    for key, value in base_effects.items():
        if isinstance(value, str) and 'kcal' in value or '%' in value:
            # Scale numeric effects by expertise (e.g., +10% bonus)
            num_value = float(''.join(filter(str.isdigit, value)))
            adjusted = num_value * (expertise_effectiveness / 100)
            adjusted_effects[key] = f"{adjusted:.1f}{value.lstrip(str(num_value))}"
        else:
            adjusted_effects[key] = value
    return adjusted_effects

# =============================================================================
# Example Usage
# =============================================================================

if __name__ == "__main__":
    # Example: Filter food items
    food_items = filter_by_category(Category.FOOD_PRESERVATION)
    print(f"Food/Preservation Items ({len(food_items)}):")
    for item in food_items[:3]:  # First 3 for brevity
        print(f"- {item.name}: Difficulty {item.difficulty}, Ingredients {item.ingredients}")
    
    # Example: Craft simulation
    if simulate_crafting(150.0, 3):
        print("\nCrafting success!")
    else:
        print("\nCrafting failed - try again with higher expertise.")
    
    # Example: Use effect simulation
    pemmican = SUPER_ITEMS[0]  # Pemmican
    effects = simulate_use_effect(pemmican, 200.0)
    print(f"\nEffects from {pemmican.name}: {effects}")