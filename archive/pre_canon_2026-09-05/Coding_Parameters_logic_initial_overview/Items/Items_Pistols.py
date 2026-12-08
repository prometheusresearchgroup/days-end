"""
Days End - Pistols Item List Script
This script catalogs an exhaustive list of popular police and military pistols from around the world.
Each pistol includes caliber, magazine capacity, origin, common use, and notes for game integration.
Additionally, an add-on list of potential attachments (silencers, red dots, etc.).

Structure:
- PistolItem class: Core stats.
- AttachmentItem class: Add-ons with compatibility.
- Global lists: PISTOLS (exhaustive ~50+ models), ATTACHMENTS.
- Helper functions: Filter by country/caliber, simulate scavenging/crafting attachments.

Data based on real-world military/police standards (e.g., Glock ubiquitous, Beretta M9 US standard).
Phase One: Scavenge from ruins; ammo rare. Later: Essential for ranged alien combat.
"""

from typing import List, Dict, Optional
from dataclasses import dataclass
from enum import Enum
import random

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
    CROATIA = "Croatia"
    GREECE = "Greece"
    SOUTH_AFRICA = "South Africa"
    CANADA = "Canada"
    AUSTRALIA = "Australia"

class AttachmentType(Enum):
    SILENCER = "silencer"
    RED_DOT = "red_dot"
    LASER = "laser"
    FLASHLIGHT = "flashlight"
    EXTENDED_MAG = "extended_mag"
    GRIP = "grip"

@dataclass
class PistolItem:
    name: str
    caliber: str  # e.g., "9mm Parabellum"
    magazine_capacity: int  # Standard
    origin_country: Country
    common_use: str  # e.g., "Military/Police"
    notes: str  # Variants, realism

@dataclass
class AttachmentItem:
    name: str
    attachment_type: AttachmentType
    compatible_calibers: List[str]  # e.g., ["9mm", ".45 ACP"]
    effect: str  # e.g., "Reduces noise 50%, accuracy +20%"
    notes: str  # Compatibility, scavenging

# =============================================================================
# Global Pistols List (Exhaustive Popular Military/Police)
# =============================================================================

PISTOLS: List[PistolItem] = [
    # USA
    PistolItem("Glock 17", "9mm Parabellum", 17, Country.USA, "Military/Police/Law Enforcement", "Standard full-size Glock. Ubiquitous globally."),
    PistolItem("Glock 19", "9mm Parabellum", 15, Country.USA, "Military/Police/Concealed Carry", "Compact Glock. Extremely common."),
    PistolItem("Glock 22", "40 S&W", 15, Country.USA, "Police/Law Enforcement", "Full-size .40 caliber. US police standard."),
    PistolItem("Glock 23", "40 S&W", 13, Country.USA, "Police/Concealed Carry", "Compact .40 Glock."),
    PistolItem("Smith & Wesson M&P Shield", "9mm Parabellum", 7, Country.USA, "Concealed Carry/Police Backup", "Slimline micro-compact."),
    PistolItem("Smith & Wesson M&P9", "9mm Parabellum", 17, Country.USA, "Military/Police", "Modular polymer striker-fired."),
    PistolItem("Colt 1911", ".45 ACP", 7, Country.USA, "Military (WW1/WW2)/Hunting", "Iconic single-action semi-auto."),
    PistolItem("Colt 1911A1", ".45 ACP", 7, Country.USA, "Military/Police", "Updated 1911 variant."),
    PistolItem("Sig Sauer P320 (M17/M18)", "9mm Parabellum", 17, Country.USA, "Military (US Army)", "Modular US military standard."),
    PistolItem("Beretta M9", "9mm Parabellum", 15, Country.USA, "Military (USAF/US Army)", "Italian design adopted by US."),
    PistolItem("Ruger SR9", "9mm Parabellum", 17, Country.USA, "Police/Civilian", "Polymer striker-fired."),
    PistolItem("Taurus G3", "9mm Parabellum", 17, Country.USA, "Police/Civilian", "Affordable Brazilian import."),
    PistolItem("Springfield Armory XD", "9mm Parabellum", 16, Country.USA, "Police/Civilian", "Striker-fired with grip safety."),
    # Austria/Switzerland
    PistolItem("Glock 17", "9mm Parabellum", 17, Country.AUSTRIA, "Military/Police (Global)", "Original Austrian design."),
    PistolItem("Glock 21", ".45 ACP", 13, Country.AUSTRIA, "Military/Police", "Full-size .45 Glock."),
    PistolItem("Sig Sauer P226", "9mm Parabellum", 15, Country.SWITZERLAND, "Military (Navy SEALs)/Police", "Swiss Navy standard."),
    PistolItem("Sig Sauer P228", "9mm Parabellum", 13, Country.SWITZERLAND, "Military/Police", "Compact P226."),
    # Italy
    PistolItem("Beretta 92FS", "9mm Parabbellum", 15, Country.ITALY, "Military/Police", "Double/single action."),
    PistolItem("Beretta 93R", "9mm Parabellum", 20, Country.ITALY, "Military (Special Forces)", "Burst-fire machine pistol."),
    PistolItem("Beretta APX", "9mm Parabellum", 17, Country.ITALY, "Military/Police", "Modular striker-fired."),
    # Czech Republic
    PistolItem("CZ 75", "9mm Parabellum", 16, Country.CZECH, "Military/Police (Czech Army)", "All-steel double/single action."),
    PistolItem("CZ 75 SP-01", "9mm Parabellum", 19, Country.CZECH, "Military/Police/Competition", "Tactical variant."),
    PistolItem("CZ P-10C", "9mm Parabellum", 15, Country.CZECH, "Police/Civilian", "Striker-fired compact."),
    PistolItem("CZ Shadow 2", "9mm Parabellum", 19, Country.CZECH, "Military/Competition", "High-end competition pistol."),
    # Russia
    PistolItem("Makarov PM", "9x18mm Makarov", 8, Country.RUSSIA, "Military/Police (Soviet)", "Cold War standard."),
    PistolItem("Tokarev TT-33", "7.62x25mm Tokarev", 8, Country.RUSSIA, "Military (WW2)", "Single-action semi-auto."),
    PistolItem("Yarygin PYa", "9x19mm Parabellum", 17, Country.RUSSIA, "Military (Russian Army)", "Modern striker-fired."),
    PistolItem("SPS MP-443 Grach", "9x19mm Parabellum", 17, Country.RUSSIA, "Military", "Russian military standard."),
    # Germany
    PistolItem("Walther P99", "9mm Parabellum", 15, Country.GERMANY, "Police (German)", "DA/SA striker."),
    PistolItem("Walther PPQ", "9mm Parabellum", 15, Country.GERMANY, "Military/Police", "Improved P99."),
    PistolItem("HK USP", "9mm Parabellum / .40 S&W / .45 ACP", 15, Country.GERMANY, "Military/Police (Special Forces)", "Modular DA/SA."),
    PistolItem("HK P30", "9mm Parabellum", 15, Country.GERMANY, "Police", "Ergonomic DA/SA."),
    PistolItem("HK VP9", "9mm Parabellum", 17, Country.GERMANY, "Military/Police", "Striker-fired modular."),
    # Belgium
    PistolItem("FN Five-seveN", "5.7x28mm", 20, Country.BELGIUM, "Military (Special Forces)", "High-capacity PDW pistol."),
    PistolItem("Browning Hi-Power", "9mm Parabellum", 13, Country.BELGIUM, "Military (WW2/Global)", "Single-action classic."),
    # Israel
    PistolItem("Jericho 941", "9mm Parabellum / .40 S&W / .45 ACP", 16, Country.ISRAEL, "Military/Police (IDF)", "CZ 75 clone."),
    # China
    PistolItem("QSZ-92", "5.8x21mm DCV / 9mm Parabellum", 20, Country.CHINA, "Military (PLA)", "Chinese military standard."),
    PistolItem("Norinco NP-22", "9mm Parabellum", 15, Country.CHINA, "Military/Police", "Glock clone."),
    # Brazil
    PistolItem("Taurus PT92", "9mm Parabellum", 17, Country.BRAZIL, "Military/Police (Brazilian Army)", "Beretta 92 clone."),
    PistolItem("Taurus G2C", "9mm Parabellum", 12, Country.BRAZIL, "Police/Civilian", "Compact striker-fired."),
    # UK/France
    PistolItem("Browning L9A1", "9mm Parabellum", 13, Country.UK, "Military (British Army)", "Hi-Power variant."),
    PistolItem("HK USP", "9mm Parabellum", 15, Country.UK, "Military (SAS)", "Adopted variant."),
    PistolItem("PAMAS G1", "9mm Parabellum", 14, Country.FRANCE, "Military (French Army)", "Beretta 92 variant."),
    # Other Europe
    PistolItem("Tanfoglio Force", "9mm Parabellum", 17, Country.ITALY, "Police/Competition", "CZ-style."),
    PistolItem("HS2000 (Springfield XD)", "9mm Parabellum", 16, Country.CROATIA, "Police/Civilian", "Striker-fired."),
    PistolItem("Zastava CZ99", "9mm Parabellum", 15, Country.SERBIA, "Military/Police", "CZ 75 clone."),
    PistolItem("Ekol Firat", "9mm Parabellum", 15, Country.TURKEY, "Police/Civilian", "Polymer striker."),
    # Scandinavia/Nordic
    PistolItem("Lahti L-35", "9mm Parabellum", 8, Country.FINLAND, "Military (WW2)", "Tolppakivi design."),
    PistolItem("Husqvarna m/40", "9mm Parabellum", 8, Country.SWEDEN, "Military", "Broomhandle style."),
    # South America/Africa
    PistolItem("Ballester-Molina", ".45 ACP", 7, Country.ARGENTINA, "Military", "1911 clone."),
    PistolItem("Star BM", "9mm Parabellum", 15, Country.SPAIN, "Police", "CZ 75 inspired."),
    PistolItem("Vektor CP1", "9mm Parabellum", 15, Country.SOUTH_AFRICA, "Police", "Polymer striker."),
    # More (exhaustive fill)
    PistolItem("FN FNP-45 Tactical", ".45 ACP", 15, Country.BELGIUM, "Police/Special Forces", "Modular .45."),
    PistolItem("Ruger P95", "9mm Parabellum", 15, Country.USA, "Police/Civilian", "Decocker model."),
    PistolItem("Kel-Tec P11", "9mm Parabellum", 10, Country.USA, "Concealed Carry", "Micro-compact."),
    PistolItem("Kahr PM9", "9mm Parabellum", 6, Country.USA, "Concealed Carry", "Single-stack slim."),
    PistolItem("Walther PPK", ".380 ACP", 7, Country.GERMANY, "Police/Concealed (James Bond)", "Classic pocket pistol."),
    PistolItem("Mauser C96", "7.63x25mm Mauser", 10, Country.GERMANY, "Military (WW1)", "Broomhandle."),
    PistolItem("Luger P08", "9mm Parabellum", 8, Country.GERMANY, "Military (WW1/WW2)", "Toggle-action."),
    PistolItem("Steyr M1912", "9mm Steyr", 8, Country.AUSTRIA, "Military (WW1)", "Rotary magazine."),
    PistolItem("Roth-Steyr M1907", "8mm Roth-Steyr", 10, Country.AUSTRIA, "Military (WW1)", "Blowback."),
    PistolItem("FN Model 1910", ".380 ACP", 7, Country.BELGIUM, "Civilian/Military", "Pocket pistol."),
    PistolItem("Broomhandle C96 Variants", "7.63x25mm", 10, Country.CHINA, "Military (WW2)", "Chinese copies."),
    PistolItem("Type 14 Nambu", "8mm Nambu", 8, Country.JAPAN, "Military (WW2)", "Japanese standard."),
    PistolItem("Type 94 Nambu", "8mm Nambu", 8, Country.JAPAN, "Military (WW2)", "Compact variant."),
    # Modern additions for exhaustiveness
    PistolItem("Canik TP9SF", "9mm Parabellum", 18, Country.TURKEY, "Police/Civilian", "Affordable striker."),
    PistolItem("Zastava M88", "9mm Parabellum", 15, Country.SERBIA, "Military/Police", "CZ-inspired."),
    PistolItem("Arsenal AF 2011", "9mm Parabellum", 15, Country.BULGARIA, "Military", "1911 double-stack."),
    PistolItem("HS Produkt VHS", "9mm Parabellum", 15, Country.CROATIA, "Police", "Polymer striker."),
    PistolItem("Korth NXS", "9mm Parabellum", 15, Country.GERMANY, "Luxury/Competition", "Revolver-like semi."),
]

# =============================================================================
# Global Attachments List (Exhaustive)
# =============================================================================

ATTACHMENTS: List[AttachmentItem] = [
    AttachmentItem(
        name="Threaded Barrel Silencer/Suppressor",
        attachment_type=AttachmentType.SILENCER,
        compatible_calibers=["9mm Parabellum", ".45 ACP", ".40 S&W", "5.7x28mm"],
        effect="Reduces noise 50-70%, accuracy -5% at long range",
        notes="Requires threaded barrel. Scavenge or craft primitive (plant fiber wrap)."
    ),
    AttachmentItem(
        name="Trijicon RMR Red Dot Sight",
        attachment_type=AttachmentType.RED_DOT,
        compatible_calibers=["All"],
        effect="Improves accuracy +25-30% at medium range, faster target acquisition",
        notes="Battery-powered (scavenge batteries). Military/police standard."
    ),
    AttachmentItem(
        name="Holosun 507C Red Dot",
        attachment_type=AttachmentType.RED_DOT,
        compatible_calibers=["All"],
        effect="Accuracy +20-25%, solar backup power",
        notes="Civilian/police popular. Shake-awake feature."
    ),
    AttachmentItem(
        name="Aimpoint Micro T-2 Red Dot",
        attachment_type=AttachmentType.RED_DOT,
        compatible_calibers=["All"],
        effect="Accuracy +30%, durable military grade",
        notes="Long battery life. Special Forces use."
    ),
    AttachmentItem(
        name="Crimson Trace Lasergrip",
        attachment_type=AttachmentType.LAS