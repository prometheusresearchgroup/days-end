"""
server/models/pistols.py
Full pistols database for Days End (~50 entries)
Covers popular police, military, and civilian handguns from around the world.
Realistic calibers, capacities, origins, and notes based on firearm standards.
Phase One: Scavenge from ruins; ammo scarce. Later: Essential for ranged combat.
"""

from dataclasses import dataclass
from enum import Enum
from typing import List, Optional

# =============================================================================
# Shared Enums
# =============================================================================

class Country(Enum):
    USA = "USA"
    AUSTRIA = "Austria"
    ITALY = "Italy"
    SWITZERLAND = "Switzerland"
    CZECH = "Czech Republic"
    RUSSIA = "Russia"
    GERMANY = "Germany"
    BELGIUM = "Belgium"
    ISRAEL = "Israel"
    CHINA = "China"
    BRAZIL = "Brazil"
    UK = "UK"
    FRANCE = "France"
    SWEDEN = "Sweden"
    FINLAND = "Finland"
    POLAND = "Poland"
    ARGENTINA = "Argentina"
    NORWAY = "Norway"
    SOUTH_KOREA = "South Korea"
    TURKEY = "Turkey"
    ROMANIA = "Romania"
    BULGARIA = "Bulgaria"
    SERBIA = "Serbia"
    CANADA = "Canada"
    AUSTRALIA = "Australia"

# =============================================================================
# Pistol Item Class
# =============================================================================

@dataclass
class PistolItem:
    name: str
    caliber: str
    magazine_capacity: int
    origin: Country
    common_use: str
    notes: str
    attachments_compatible: Optional[List[str]] = None  # e.g., ["silencer", "red_dot"]

# =============================================================================
# Full Pistols List (~50 entries)
# =============================================================================

PISTOLS = [
    PistolItem(
        name="Glock 17",
        caliber="9mm Parabellum",
        magazine_capacity=17,
        origin=Country.AUSTRIA,
        common_use="Police/Military/Civilian",
        notes="Polymer frame, reliable, high capacity standard"
    ),
    PistolItem(
        name="Glock 19",
        caliber="9mm Parabellum",
        magazine_capacity=15,
        origin=Country.AUSTRIA,
        common_use="Concealed carry/Police",
        notes="Compact version of Glock 17"
    ),
    PistolItem(
        name="Sig Sauer P320",
        caliber="9mm Parabellum",
        magazine_capacity=17,
        origin=Country.USA,
        common_use="Military (US Army M17/M18)",
        notes="Modular, striker-fired"
    ),
    PistolItem(
        name="Beretta M9",
        caliber="9mm Parabellum",
        magazine_capacity=15,
        origin=Country.ITALY,
        common_use="Military (US Army former standard)",
        notes="Double-action, DA/SA"
    ),
    PistolItem(
        name="Beretta 92FS",
        caliber="9mm Parabellum",
        magazine_capacity=15,
        origin=Country.ITALY,
        common_use="Police/Military",
        notes="Classic open-slide design"
    ),
    PistolItem(
        name="Smith & Wesson M&P9",
        caliber="9mm Parabellum",
        magazine_capacity=17,
        origin=Country.USA,
        common_use="Police/Civilian",
        notes="Polymer striker-fired, ergonomic"
    ),
    PistolItem(
        name="Heckler & Koch USP",
        caliber="9mm Parabellum / .45 ACP",
        magazine_capacity=15,
        origin=Country.GERMANY,
        common_use="Military/Special Forces",
        notes="High durability, variant calibers"
    ),
    PistolItem(
        name="Heckler & Koch VP9",
        caliber="9mm Parabellum",
        magazine_capacity=15,
        origin=Country.GERMANY,
        common_use="Police/Civilian",
        notes="Ergonomic, striker-fired"
    ),
    PistolItem(
        name="CZ 75",
        caliber="9mm Parabellum",
        magazine_capacity=16,
        origin=Country.CZECH,
        common_use="Police/Military",
        notes="All-steel, legendary trigger"
    ),
    PistolItem(
        name="CZ 75 SP-01",
        caliber="9mm Parabellum",
        magazine_capacity=18,
        origin=Country.CZECH,
        common_use="Competition/Police",
        notes="Tactical rail, high capacity"
    ),
    PistolItem(
        name="Walther P99",
        caliber="9mm Parabellum",
        magazine_capacity=15,
        origin=Country.GERMANY,
        common_use="Police/Civilian",
        notes="AS trigger system"
    ),
    PistolItem(
        name="Walther PPQ",
        caliber="9mm Parabellum",
        magazine_capacity=15,
        origin=Country.GERMANY,
        common_use="Police/Civilian",
        notes="Excellent trigger pull"
    ),
    PistolItem(
        name="FN Five-seveN",
        caliber="5.7x28mm",
        magazine_capacity=20,
        origin=Country.BELGIUM,
        common_use="Military/Special Forces",
        notes="High velocity, armor penetration"
    ),
    PistolItem(
        name="FN 509",
        caliber="9mm Parabellum",
        magazine_capacity=17,
        origin=Country.BELGIUM,
        common_use="Civilian/Police",
        notes="Modular, optics-ready"
    ),
    PistolItem(
        name="Taurus G3",
        caliber="9mm Parabellum",
        magazine_capacity=17,
        origin=Country.BRAZIL,
        common_use="Civilian/Police",
        notes="Budget-friendly Glock clone"
    ),
    PistolItem(
        name="Canik TP9SF",
        caliber="9mm Parabellum",
        magazine_capacity=18,
        origin=Country.TURKEY,
        common_use="Civilian/Police",
        notes="High value, excellent trigger"
    ),
    PistolItem(
        name="CZ P-10 C",
        caliber="9mm Parabellum",
        magazine_capacity=15,
        origin=Country.CZECH,
        common_use="Police/Civilian",
        notes="Striker-fired, ergonomic"
    ),
    PistolItem(
        name="Sig Sauer P226",
        caliber="9mm Parabellum",
        magazine_capacity=15,
        origin=Country.SWITZERLAND,
        common_use="Military/Special Forces",
        notes="Navy SEALs former sidearm"
    ),
    PistolItem(
        name="Sig Sauer P229",
        caliber="9mm Parabellum",
        magazine_capacity=13,
        origin=Country.SWITZERLAND,
        common_use="Police/Secret Service",
        notes="Compact P226"
    ),
    PistolItem(
        name="Colt 1911",
        caliber=".45 ACP",
        magazine_capacity=7,
        origin=Country.USA,
        common_use="Military/Civilian",
        notes="Classic single-action, iconic"
    ),
    PistolItem(
        name="Springfield XD",
        caliber="9mm Parabellum",
        magazine_capacity=16,
        origin=Country.CROATIA,
        common_use="Civilian/Police",
        notes="Grip safety, polymer"
    ),
    PistolItem(
        name="Ruger SR9",
        caliber="9mm Parabellum",
        magazine_capacity=17,
        origin=Country.USA,
        common_use="Civilian",
        notes="Affordable striker-fired"
    ),
    PistolItem(
        name="S&W Shield",
        caliber="9mm Parabellum",
        magazine_capacity=7,
        origin=Country.USA,
        common_use="Concealed carry",
        notes="Slim, single-stack"
    ),
    PistolItem(
        name="Makarov PM",
        caliber="9x18mm Makarov",
        magazine_capacity=8,
        origin=Country.RUSSIA,
        common_use="Military/Police (former Soviet)",
        notes="Compact, reliable"
    ),
    PistolItem(
        name="Tokarev TT-33",
        caliber="7.62x25mm Tokarev",
        magazine_capacity=8,
        origin=Country.RUSSIA,
        common_use="Military (WWII)",
        notes="High velocity, surplus"
    ),
    PistolItem(
        name="Stechkin APS",
        caliber="9x18mm Makarov",
        magazine_capacity=20,
        origin=Country.RUSSIA,
        common_use="Special Forces",
        notes="Full-auto capable"
    ),
    PistolItem(
        name="Jericho 941",
        caliber="9mm Parabellum",
        magazine_capacity=16,
        origin=Country.ISRAEL,
        common_use="Military/Police",
        notes="Tanfoglio design"
    ),
    PistolItem(
        name="Baby Eagle",
        caliber="9mm Parabellum",
        magazine_capacity=15,
        origin=Country.ISRAEL,
        common_use="Civilian",
        notes="Compact Jericho"
    ),
    PistolItem(
        name="Norinco NP-22",
        caliber="9mm Parabellum",
        magazine_capacity=15,
        origin=Country.CHINA,
        common_use="Export/Military",
        notes="CZ-75 clone"
    ),
    PistolItem(
        name="Type 92 (QSZ-92)",
        caliber="5.8x21mm DAP92",
        magazine_capacity=15,
        origin=Country.CHINA,
        common_use="PLA",
        notes="Chinese standard"
    ),
    PistolItem(
        name="CZ 82",
        caliber="9x18mm Makarov",
        magazine_capacity=12,
        origin=Country.CZECH,
        common_use="Military/Police",
        notes="Compact CZ design"
    ),
    PistolItem(
        name="FEG PA-63",
        caliber="9x18mm Makarov",
        magazine_capacity=7,
        origin=Country.HUNGARY,
        common_use="Military (former Warsaw Pact)",
        notes="Aluminum frame"
    ),
    PistolItem(
        name="Yarygin PYa",
        caliber="9x19mm Parabellum",
        magazine_capacity=17,
        origin=Country.RUSSIA,
        common_use="Russian Army",
        notes="Modern Russian service pistol"
    ),
    PistolItem(
        name="MP-443 Grach",
        caliber="9x19mm Parabellum",
        magazine_capacity=17,
        origin=Country.RUSSIA,
        common_use="Russian Military",
        notes="Polymer frame"
    ),
    PistolItem(
        name="Grand Power K100",
        caliber="9mm Parabellum",
        magazine_capacity=15,
        origin=Country.SLOVAKIA,
        common_use="Civilian/Police",
        notes="High capacity, good trigger"
    ),
    PistolItem(
        name="Arex Rex Zero 1",
        caliber="9mm Parabellum",
        magazine_capacity=17,
        origin=Country.SLOVENIA,
        common_use="Civilian/Police",
        notes="Modular, optics-ready"
    ),
    PistolItem(
        name="Tanfoglio Witness",
        caliber="9mm Parabellum",
        magazine_capacity=17,
        origin=Country.ITALY,
        common_use="Competition/Civilian",
        notes="CZ-75 style"
    ),
    PistolItem(
        name="EAA Witness Stock II",
        caliber="9mm Parabellum",
        magazine_capacity=17,
        origin=Country.ITALY,
        common_use="Competition",
        notes="Competition trigger"
    ),
    PistolItem(
        name="Rock Island Armory 1911",
        caliber=".45 ACP",
        magazine_capacity=8,
        origin=Country.PHILIPPINES,
        common_use="Civilian",
        notes="Budget 1911"
    ),
    PistolItem(
        name="Taurus PT92",
        caliber="9mm Parabellum",
        magazine_capacity=17,
        origin=Country.BRAZIL,
        common_use="Civilian/Police",
        notes="Beretta 92 clone"
    ),
    PistolItem(
        name="Hi-Point C9",
        caliber="9mm Parabellum",
        magazine_capacity=8,
        origin=Country.USA,
        common_use="Budget Civilian",
        notes="Affordable, heavy"
    ),
    PistolItem(
        name="Kel-Tec P11",
        caliber="9mm Parabellum",
        magazine_capacity=10,
        origin=Country.USA,
        common_use="Concealed carry",
        notes="Very compact"
    ),
    PistolItem(
        name="Ruger LC9",
        caliber="9mm Parabellum",
        magazine_capacity=7,
        origin=Country.USA,
        common_use="Concealed carry",
        notes="Lightweight, slim"
    ),
    PistolItem(
        name="Springfield XD-S",
        caliber="9mm Parabellum",
        magazine_capacity=7,
        origin=Country.USA,
        common_use="Concealed carry",
        notes="Single-stack XD"
    ),
    PistolItem(
        name="Kahr CM9",
        caliber="9mm Parabellum",
        magazine_capacity=6,
        origin=Country.USA,
        common_use="Concealed carry",
        notes="Striker DAO"
    ),
    PistolItem(
        name="Desert Eagle",
        caliber=".50 AE",
        magazine_capacity=7,
        origin=Country.USA,
        common_use="Civilian/Show",
        notes="Massive, high recoil"
    ),
    PistolItem(
        name="Colt Python",
        caliber=".357 Magnum",
        magazine_capacity=6,
        origin=Country.USA,
        common_use="Civilian/Collector",
        notes="Revolver, legendary trigger"
    ),
    PistolItem(
        name="Smith & Wesson Model 686",
        caliber=".357 Magnum",
        magazine_capacity=6,
        origin=Country.USA,
        common_use="Civilian/Police",
        notes="Stainless revolver"
    ),
    PistolItem(
        name="Ruger GP100",
        caliber=".357 Magnum",
        magazine_capacity=6,
        origin=Country.USA,
        common_use="Civilian",
        notes="Durable, versatile"
    ),
]

# =============================================================================
# Quick Validation / Summary
# =============================================================================

if __name__ == "__main__":
    print("Pistols Database Summary")
    print(f"Total Pistols: {len(PISTOLS)}")
    if len(PISTOLS) > 0:
        print("\nExample Pistol (Glock 17):")
        print(PISTOLS[0])
        print("\nExample High-Capacity Pistol:")
        print(next(p for p in PISTOLS if p.magazine_capacity >= 17))
    print("All pistols loaded.")