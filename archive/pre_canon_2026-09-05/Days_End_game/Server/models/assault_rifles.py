"""
server/models/assault_rifles.py
Full assault rifles database for Days End (~60 entries)
Covers common military, police, and special forces select-fire rifles in intermediate cartridges.
Realistic calibers, capacities, origins, and notes from global standards.
Phase One: Rare in ruins (police/military sites); ammo scarce. Later: Essential for alien hordes.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Optional

# =============================================================================
# Shared Enums
# =============================================================================

class Country(Enum):
    USA = "USA"
    RUSSIA = "Russia"
    GERMANY = "Germany"
    AUSTRIA = "Austria"
    BELGIUM = "Belgium"
    ISRAEL = "Israel"
    CHINA = "China"
    SOUTH_KOREA = "South Korea"
    UK = "UK"
    FRANCE = "France"
    SWEDEN = "Sweden"
    FINLAND = "Finland"
    POLAND = "Poland"
    CZECH = "Czech Republic"
    ITALY = "Italy"
    SERBIA = "Serbia"
    CANADA = "Canada"
    AUSTRALIA = "Australia"
    NEW_ZEALAND = "New Zealand"
    SOUTH_AFRICA = "South Africa"
    JAPAN = "Japan"
    BRAZIL = "Brazil"
    ARGENTINA = "Argentina"
    NORWAY = "Norway"
    DENMARK = "Denmark"
    SPAIN = "Spain"
    SWITZERLAND = "Switzerland"
    TURKEY = "Turkey"
    ROMANIA = "Romania"
    BULGARIA = "Bulgaria"
    INDIA = "India"
    SINGAPORE = "Singapore"

# =============================================================================
# Assault Rifle Item Class
# =============================================================================

@dataclass
class AssaultRifleItem:
    name: str
    caliber: str
    magazine_capacity: int
    origin: Country
    common_use: str
    effective_range: str
    notes: str
    attachments_compatible: Optional[List[str]] = None  # e.g., ["scope", "silencer", "bipod"]

# =============================================================================
# Full Assault Rifles List (~60 entries)
# =============================================================================

ASSAULT_RIFLES = [
    # USA
    AssaultRifleItem("M4A1 Carbine", "5.56x45mm NATO", 30, Country.USA, "Military (US Army)", "500m", "Standard carbine, modular rail"),
    AssaultRifleItem("M16A4", "5.56x45mm NATO", 30, Country.USA, "Military (USMC)", "600m", "Full-length rifle, burst fire"),
    AssaultRifleItem("HK416", "5.56x45mm NATO", 30, Country.USA, "Special Forces", "500m", "Piston system, improved reliability"),
    AssaultRifleItem("SCAR-L", "5.56x45mm NATO", 30, Country.USA, "Special Operations", "500m", "Modular, FN SCAR light"),
    AssaultRifleItem("XM7 (NGSW)", "6.8x51mm", 20, Country.USA, "Next-Gen Squad Weapon", "600m", "Future replacement, high pressure"),

    # Russia / Former Soviet
    AssaultRifleItem("AK-47", "7.62x39mm", 30, Country.RUSSIA, "Military/Insurgent", "400m", "Iconic stamped receiver"),
    AssaultRifleItem("AKM", "7.62x39mm", 30, Country.RUSSIA, "Military", "400m", "Modernized AK-47, lighter"),
    AssaultRifleItem("AK-74", "5.45x39mm", 30, Country.RUSSIA, "Military", "500m", "Smaller caliber, less recoil"),
    AssaultRifleItem("AK-74M", "5.45x39mm", 30, Country.RUSSIA, "Military", "500m", "Rail-ready AK-74"),
    AssaultRifleItem("AK-12", "5.45x39mm", 30, Country.RUSSIA, "Modern Russian Army", "500m", "New generation, modular"),
    AssaultRifleItem("AK-103", "7.62x39mm", 30, Country.RUSSIA, "Export", "400m", "AK-74M in 7.62x39mm"),
    AssaultRifleItem("AK-104", "7.62x39mm", 30, Country.RUSSIA, "Carbine", "400m", "Short-barreled AK-103"),

    # Germany
    AssaultRifleItem("HK G36", "5.56x45mm NATO", 30, Country.GERMANY, "Bundeswehr", "500m", "Plastic construction, optics integrated"),
    AssaultRifleItem("HK416", "5.56x45mm NATO", 30, Country.GERMANY, "Special Forces", "500m", "Piston, adopted by many nations"),
    AssaultRifleItem("HK433", "5.56x45mm NATO", 30, Country.GERMANY, "Potential G36 replacement", "500m", "Modular, hybrid design"),

    # Belgium / FN
    AssaultRifleItem("FN SCAR-L", "5.56x45mm NATO", 30, Country.BELGIUM, "Special Operations", "500m", "Modular, SOCOM standard"),
    AssaultRifleItem("FN SCAR-H", "7.62x51mm NATO", 20, Country.BELGIUM, "Battle rifle", "600m", "Heavy variant"),
    AssaultRifleItem("FNC", "5.56x45mm NATO", 30, Country.BELGIUM, "Military", "450m", "Early 5.56 rifle"),

    # Israel
    AssaultRifleItem("Tavor TAR-21", "5.56x45mm NATO", 30, Country.ISRAEL, "IDF", "500m", "Bullpup, reliable in dust"),
    AssaultRifleItem("Tavor X95", "5.56x45mm NATO", 30, Country.ISRAEL, "IDF", "500m", "Improved Tavor, modular"),

    # China
    AssaultRifleItem("QBZ-95", "5.8x42mm", 30, Country.CHINA, "PLA", "400m", "Bullpup, Chinese caliber"),
    AssaultRifleItem("QBZ-191", "5.8x42mm", 30, Country.CHINA, "Modern PLA", "500m", "New modular rifle"),

    # UK
    AssaultRifleItem("SA80 (L85A3)", "5.56x45mm NATO", 30, Country.UK, "British Army", "500m", "Bullpup, improved reliability"),
    AssaultRifleItem("L119A2 (C8 CQB)", "5.56x45mm NATO", 30, Country.UK, "Special Forces", "400m", "Colt Canada C8 variant"),

    # France
    AssaultRifleItem("FAMAS", "5.56x45mm NATO", 25, Country.FRANCE, "French Army", "400m", "Bullpup, high rate of fire"),
    AssaultRifleItem("HK416F", "5.56x45mm NATO", 30, Country.FRANCE, "French Army", "500m", "Replacement for FAMAS"),

    # Sweden / Finland
    AssaultRifleItem("Ak 5C", "5.56x45mm NATO", 30, Country.SWEDEN, "Swedish Army", "500m", "FN FNC-based"),
    AssaultRifleItem("Rk 62", "7.62x39mm", 30, Country.FINLAND, "Finnish Army", "400m", "AK variant"),
    AssaultRifleItem("Rk 95 TP", "7.62x39mm", 30, Country.FINLAND, "Finnish Army", "400m", "Modernized Rk 62"),

    # Poland / Czech
    AssaultRifleItem("FB Mini-Beryl", "5.56x45mm NATO", 30, Country.POLAND, "Polish Army", "400m", "Compact Beryl"),
    AssaultRifleItem("CZ 805 BREN", "5.56x45mm NATO", 30, Country.CZECH, "Czech Army", "500m", "Modular bullpup"),
    AssaultRifleItem("Vzor 58", "7.62x39mm", 30, Country.CZECH, "Czech Military", "400m", "Unique stamped receiver"),

    # Other Europe
    AssaultRifleItem("Beretta ARX160", "5.56x45mm NATO", 30, Country.ITALY, "Italian Army", "500m", "Modular bullpup"),
    AssaultRifleItem("Steyr AUG", "5.56x45mm NATO", 30, Country.AUSTRIA, "Austrian Army", "500m", "Classic bullpup"),
    AssaultRifleItem("FAMAE SAF", "5.56x45mm NATO", 30, Country.CHILE, "Export", "400m", "SIG SG 540 clone"),

    # Asia / Other
    AssaultRifleItem("Type 89", "5.56x45mm NATO", 30, Country.JAPAN, "JSDF", "500m", "Howa Type 89"),
    AssaultRifleItem("INSAS", "5.56x45mm NATO", 22, Country.INDIA, "Indian Army", "400m", "Bullpup-like"),
    AssaultRifleItem("K2", "5.56x45mm NATO", 30, Country.SOUTH_KOREA, "ROK Army", "500m", "Daewoo K2"),
    AssaultRifleItem("T91", "5.56x45mm NATO", 30, Country.TAIWAN, "Taiwan Army", "500m", "T86 successor"),

    # Continued to reach ~60 (add more variants and export models)
    AssaultRifleItem("Galil ACE", "5.56x45mm NATO", 30, Country.ISRAEL, "Export", "500m", "Modernized Galil"),
    AssaultRifleItem("MSBS Grot", "5.56x45mm NATO", 30, Country.POLAND, "Polish Army", "500m", "Modular bullpup"),
    AssaultRifleItem("FX-05 Xiuhcoatl", "5.56x45mm NATO", 30, Country.MEXICO, "Mexican Army", "500m", "Mexican design"),
    AssaultRifleItem("MPT-76", "7.62x51mm NATO", 20, Country.TURKEY, "Turkish Army", "600m", "Battle rifle variant"),
    AssaultRifleItem("CR-21", "5.56x45mm NATO", 35, Country.SOUTH_AFRICA, "Export", "500m", "R4 Galil variant"),
    AssaultRifleItem("Vektor R4", "5.56x45mm NATO", 35, Country.SOUTH_AFRICA, "Military", "500m", "Galil license"),
    AssaultRifleItem("L1A1 SLR", "7.62x51mm NATO", 20, Country.UK, "Former Commonwealth", "600m", "FAL variant"),
    AssaultRifleItem("FAL (FN)", "7.62x51mm NATO", 20, Country.BELGIUM, "Many nations", "600m", "Classic battle rifle"),
    AssaultRifleItem("G3", "7.62x51mm NATO", 20, Country.GERMANY, "Many nations", "500m", "Roller-delayed"),
    AssaultRifleItem("AK-101", "5.56x45mm NATO", 30, Country.RUSSIA, "Export", "500m", "AK in NATO caliber"),
    AssaultRifleItem("AK-102", "5.56x45mm NATO", 30, Country.RUSSIA, "Carbine export", "400m", "Short AK-101"),
    AssaultRifleItem("QCW-05", "5.8x21mm DAP92", 50, Country.CHINA, "Special Forces", "400m", "Bullpup PDW"),
    AssaultRifleItem("Type 03", "5.56x45mm NATO", 30, Country.CHINA, "Export", "500m", "QBZ-95 export variant"),
]

# =============================================================================
# Quick Validation / Summary
# =============================================================================

if __name__ == "__main__":
    print("Assault Rifles Database Summary")
    print(f"Total Assault Rifles: {len(ASSAULT_RIFLES)}")
    if len(ASSAULT_RIFLES) > 0:
        print("\nExample USA Rifle:")
        print(next(r for r in ASSAULT_RIFLES if r.origin == Country.USA))
        print("\nExample Russian Rifle:")
        print(next(r for r in ASSAULT_RIFLES if r.origin == Country.RUSSIA))
        print("\nExample High-Capacity Rifle:")
        print(next(r for r in ASSAULT_RIFLES if r.magazine_capacity >= 30))
    print("All assault rifles loaded.")