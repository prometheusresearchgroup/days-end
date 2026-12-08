"""
Days End - Assault Rifles Item List Script
This script catalogs an exhaustive list of common military, police, and special forces assault rifles from around the world.
Each rifle includes caliber, magazine capacity, origin, common use, and notes for game integration.
Assault rifles are select-fire (semi/full auto) chambered in intermediate cartridges.

Structure:
- AssaultRifleItem class: Core stats (extended from pistol for rifle-specific like effective range).
- Global ASSAULT_RIFLES list: Exhaustive ~60+ models.
- ATTACHMENTS list: Rifle-compatible add-ons (scopes, bipods, etc.).
- Helper functions: Filter by country/caliber, simulate scavenging (rarity based on phase/location).

Data based on real-world military standards (e.g., AK ubiquitous, M4 US standard).
Phase One: Rare in ruins (police/military sites); ammo scarce. Later phases: Essential for alien hordes.
"""

from typing import List, Dict, Optional
from dataclasses import dataclass
from enum import Enum
import random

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
    SWITZERLAND = "Switzerland"
    ITALY = "Italy"
    BRAZIL = "Brazil"
    ARGENTINA = "Argentina"
    SOUTH_AFRICA = "South Africa"
    CANADA = "Canada"
    AUSTRALIA = "Australia"
    TURKEY = "Turkey"
    ROMANIA = "Romania"
    BULGARIA = "Bulgaria"
    SERBIA = "Serbia"
    CROATIA = "Croatia"
    GREECE = "Greece"
    NORWAY = "Norway"
    JAPAN = "Japan"
    INDIA = "India"
    IRAN = "Iran"
    PAKISTAN = "Pakistan"

class AttachmentType(Enum):
    SILENCER = "silencer"
    RED_DOT = "red_dot"
    ACOG_SCOPE = "acog_scope"
    LASER = "laser"
    FLASHLIGHT = "flashlight"
    BIPOD = "bipod"
    EXTENDED_MAG = "extended_mag"
    GRIP = "grip"

@dataclass
class AssaultRifleItem:
    name: str
    caliber: str  # e.g., "5.56x45mm NATO"
    magazine_capacity: int  # Standard
    origin_country: Country
    common_use: str  # e.g., "Military (Standard Issue)", "Special Forces"
    effective_range: str  # e.g., "400-600m"
    notes: str  # Variants, realism, ammo scarcity

@dataclass
class AttachmentItem:
    name: str
    attachment_type: AttachmentType
    compatible_calibers: List[str]  # e.g., ["5.56x45mm", "7.62x39mm"]
    effect: str  # e.g., "Accuracy +30%, range +100m"
    notes: str  # Compatibility, scavenging

# =============================================================================
# Global Assault Rifles List (Exhaustive Popular Military/Police/Special Forces)
# =============================================================================

ASSAULT_RIFLES: List[AssaultRifleItem] = [
    # USA
    AssaultRifleItem("M4 Carbine", "5.56x45mm NATO", 30, Country.USA, "Military (US Army Standard)", "400-500m", "Modular AR-15 platform. Ubiquitous in US ruins. Variants: M4A1 full auto."),
    AssaultRifleItem("M16A4", "5.56x45mm NATO", 30, Country.USA, "Military (USMC)", "500-600m", "Full-length AR. Rail system for attachments."),
    AssaultRifleItem("AR-15 (Civilian Variants)", "5.56x45mm NATO / .223 Remington", 30, Country.USA, "Hunting/Civilian/Militia", "400m", "Semi-auto only. Common in rural US."),
    AssaultRifleItem("HK416", "5.56x45mm NATO", 30, Country.USA, "Special Forces (SEALs/Delta)", "500m", "Piston-driven AR. Reliable in dirt."),
    AssaultRifleItem("SCAR-L", "5.56x45mm NATO", 30, Country.USA, "Special Forces (SOCOM)", "500m", "Modular piston rifle."),
    AssaultRifleItem("FN SCAR-H", "7.62x51mm NATO", 20, Country.USA, "Special Forces", "600m", "7.62 variant for longer range."),
    # Russia/Soviet
    AssaultRifleItem("AK-47", "7.62x39mm", 30, Country.RUSSIA, "Military (Global Standard)", "400m", "Legendary reliability. Millions worldwide."),
    AssaultRifleItem("AKM", "7.62x39mm", 30, Country.RUSSIA, "Military (Soviet/Warsaw Pact)", "400m", "Improved AK-47. Stamped receiver."),
    AssaultRifleItem("AK-74", "5.45x39mm", 30, Country.RUSSIA, "Military (Russian Army)", "400m", "Smaller caliber for less recoil."),
    AssaultRifleItem("AK-74M", "5.45x39mm", 30, Country.RUSSIA, "Military (Modern Russian)", "400m", "Polymer furniture, rails."),
    AssaultRifleItem("AK-12", "5.45x39mm", 30, Country.RUSSIA, "Military (Russian Army 2020+)", "500m", "Modernized AK with ambi controls."),
    AssaultRifleItem("AK-100 Series", "7.62x39mm / 5.45x39mm", 30, Country.RUSSIA, "Export/Military", "400m", "Export variants for global markets."),
    # Germany
    AssaultRifleItem("HK G36", "5.56x45mm NATO", 30, Country.GERMANY, "Military (Bundeswehr)", "500m", "Plastic receiver, optics-ready."),
    AssaultRifleItem("HK G36K", "5.56x45mm NATO", 30, Country.GERMANY, "Military (Short Barrel)", "400m", "Carbine variant."),
    AssaultRifleItem("HK416", "5.56x45mm NATO", 30, Country.GERMANY, "Special Forces (Global)", "500m", "Piston AR, used by many NATO SF."),
    AssaultRifleItem("HK433", "5.56x45mm NATO", 30, Country.GERMANY, "Military (Bundeswehr Next Gen)", "500m", "Modular AR successor to G36."),
    # Austria
    AssaultRifleItem("Steyr AUG", "5.56x45mm NATO", 42, Country.AUSTRIA, "Military (Austrian Army)", "500m", "Bullpup design, integrated optic."),
    AssaultRifleItem("Steyr AUG A3", "5.56x45mm NATO", 30, Country.AUSTRIA, "Military/Export", "500m", "Modular bullpup."),
    # Belgium
    AssaultRifleItem("FN FAL", "7.62x51mm NATO", 20, Country.BELGIUM, "Military (Global 'Right Arm of Free World')", "600m", "Battle rifle, semi/full auto."),
    AssaultRifleItem("FN SCAR-L", "5.56x45mm NATO", 30, Country.BELGIUM, "Special Forces (SOCOM)", "500m", "Modular piston rifle."),
    AssaultRifleItem("FN SCAR-H", "7.62x51mm NATO", 20, Country.BELGIUM, "Special Forces", "600m", "Heavy variant."),
    AssaultRifleItem("FN FNC", "5.56x45mm NATO", 30, Country.BELGIUM, "Military (Export)", "500m", "Cold weather rifle."),
    # Israel
    AssaultRifleItem("IMI Tavor TAR-21", "5.56x45mm NATO", 30, Country.ISRAEL, "Military (IDF)", "500m", "Bullpup, compact."),
    AssaultRifleItem("IWI Tavor X95", "5.56x45mm NATO", 30, Country.ISRAEL, "Military/Export", "500m", "Modernized bullpup."),
    AssaultRifleItem("IMI Galil", "5.56x45mm NATO", 35, Country.ISRAEL, "Military (IDF)", "500m", "AK-inspired."),
    AssaultRifleItem("IMI Galil ACE", "7.62x39mm", 30, Country.ISRAEL, "Military/Export", "500m", "Modern Galil."),
    # China
    AssaultRifleItem("QBZ-95", "5.8x42mm DBP87", 30, Country.CHINA, "Military (PLA)", "400m", "Bullpup Chinese standard."),
    AssaultRifleItem("QBZ-191", "5.8x42mm", 30, Country.CHINA, "Military (PLA Next Gen)", "500m", "Modular AR-style."),
    AssaultRifleItem("Type 56", "7.62x39mm", 30, Country.CHINA, "Military (Export)", "400m", "AK-47 clone."),
    AssaultRifleItem("Type 81", "7.62x39mm", 30, Country.CHINA, "Military", "400m", "AK hybrid."),
    # UK/France
    AssaultRifleItem("SA80 (L85A3)", "5.56x45mm NATO", 30, Country.UK, "Military (British Army)", "500m", "Bullpup, integrated rail."),
    AssaultRifleItem("FAMAS F1", "5.56x45mm NATO", 25, Country.FRANCE, "Military (French Army)", "400m", "Bullpup, delayed blowback."),
    AssaultRifleItem("HK416F", "5.56x45mm NATO", 30, Country.FRANCE, "Military (French Army Next)", "500m", "Piston AR."),
    # Sweden/Finland/Nordic
    AssaultRifleItem("Ak 5", "5.56x45mm NATO", 30, Country.SWEDEN, "Military (Swedish Army)", "500m", "FN Minimi-based."),
    AssaultRifleItem("Rk 62", "7.62x39mm", 30, Country.FINLAND, "Military (Finnish Army)", "400m", "AK variant."),
    AssaultRifleItem("Rk 95 TP", "7.62x39mm", 30, Country.FINLAND, "Military", "400m", "Modernized Rk 62."),
    # Poland/Czech/Eastern Europe
    AssaultRifleItem("FB Mini-Beryl", "5.56x45mm NATO", 30, Country.POLAND, "Military (Polish Army)", "400m", "Compact Beryl."),
    AssaultRifleItem("CZ 805 BREN", "5.56x45mm NATO", 30, Country.CZECH, "Military (Czech Army)", "500m", "Modular bullpup."),
    AssaultRifleItem("Vzor 58", "7.62x39mm", 30, Country.CZECH, "Military (Czech Army)", "400m", "Unique stamped receiver."),
    AssaultRifleItem("Zastava M21", "5.56x45mm NATO", 30, Country.SERBIA, "Military/Export", "500m", "AK-based."),
    AssaultRifleItem("Zastava M70", "7.62x39mm", 30, Country.SERBIA, "Military", "400m", "AKM variant."),
    # Other Europe
    AssaultRifleItem("Beretta ARX160", "5.56x45mm NATO", 30, Country.