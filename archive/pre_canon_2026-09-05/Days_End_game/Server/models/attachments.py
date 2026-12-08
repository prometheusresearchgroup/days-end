"""
server/models/attachments.py
Full attachments database for Days End (~40 entries)
Covers scopes, bipods, silencers, red dots, lasers, flashlights, slings, grips, etc.
Realistic effects on accuracy, noise, stability, and compatibility.
Phase One: Scavenge from military/police/sporting ruins; later: Craft primitive versions.
"""

from dataclasses import dataclass
from enum import Enum
from typing import List, Optional

# =============================================================================
# Shared Enums
# =============================================================================

class AttachmentType(Enum):
    SCOPE = "scope"
    BIPOD = "bipod"
    SLING = "sling"
    SUPPRESSOR = "suppressor"
    FLASHLIGHT = "flashlight"
    RED_DOT = "red_dot"
    LASER = "laser"
    GRIP = "grip"
    MAGNIFIER = "magnifier"
    NIGHT_VISION = "night_vision"

# =============================================================================
# Attachment Item Class
# =============================================================================

@dataclass
class AttachmentItem:
    name: str
    attachment_type: AttachmentType
    compatible_calibers: List[str]          # e.g., ["9mm Parabellum", "5.56x45mm NATO", "All"]
    compatible_weapon_types: List[str]      # e.g., ["rifle", "pistol", "bow", "crossbow", "All"]
    effect: str                             # e.g., "Accuracy +25-30%, faster target acquisition"
    notes: str                              # Realism, scavenging, battery needs, etc.

# =============================================================================
# Full Attachments List (~40 entries)
# =============================================================================

ATTACHMENTS = [
    # Scopes / Optics
    AttachmentItem(
        name="Leupold VX-3i 3.5-10x40",
        attachment_type=AttachmentType.SCOPE,
        compatible_calibers=["All rifle calibers"],
        compatible_weapon_types=["rifle", "crossbow"],
        effect="Accuracy +30-40% at 100-300m, variable zoom",
        notes="Classic hunting scope; clear glass"
    ),
    AttachmentItem(
        name="Trijicon ACOG 4x32",
        attachment_type=AttachmentType.SCOPE,
        compatible_calibers=["5.56x45mm NATO", "7.62x39mm", "All intermediate"],
        compatible_weapon_types=["rifle"],
        effect="Fixed 4x magnification, tritium illuminated, +25% accuracy",
        notes="Military standard, no batteries needed"
    ),
    AttachmentItem(
        name="Vortex Viper PST Gen II 5-25x50",
        attachment_type=AttachmentType.SCOPE,
        compatible_calibers=["All rifle calibers"],
        compatible_weapon_types=["rifle"],
        effect="Long-range precision +40-50%, illuminated reticle",
        notes="High-end tactical scope"
    ),
    AttachmentItem(
        name="Nightforce ATACR 5-25x56",
        attachment_type=AttachmentType.SCOPE,
        compatible_calibers=["All rifle calibers"],
        compatible_weapon_types=["rifle"],
        effect="Extreme clarity, +50% long-range accuracy",
        notes="Elite sniper scope"
    ),
    AttachmentItem(
        name="Holosun HM3X Magnifier",
        attachment_type=AttachmentType.MAGNIFIER,
        compatible_calibers=["All"],
        compatible_weapon_types=["rifle", "pistol"],
        effect="3x flip-to-side magnifier, pairs with red dot",
        notes="Quick transition close to mid-range"
    ),

    # Red Dots / Holographic
    AttachmentItem(
        name="Trijicon RMR Type 2",
        attachment_type=AttachmentType.RED_DOT,
        compatible_calibers=["All"],
        compatible_weapon_types=["rifle", "pistol"],
        effect="Accuracy +25-30% medium range, fast acquisition",
        notes="Battery-powered, military grade"
    ),
    AttachmentItem(
        name="Holosun 507C",
        attachment_type=AttachmentType.RED_DOT,
        compatible_calibers=["All"],
        compatible_weapon_types=["rifle", "pistol"],
        effect="Accuracy +20-25%, solar backup, shake-awake",
        notes="Popular civilian/police"
    ),
    AttachmentItem(
        name="Aimpoint Micro T-2",
        attachment_type=AttachmentType.RED_DOT,
        compatible_calibers=["All"],
        compatible_weapon_types=["rifle"],
        effect="Accuracy +30%, durable, long battery",
        notes="Special Forces favorite"
    ),
    AttachmentItem(
        name="EOTech EXPS3",
        attachment_type=AttachmentType.RED_DOT,
        compatible_calibers=["All"],
        compatible_weapon_types=["rifle"],
        effect="Holographic, +25% target acquisition, NV compatible",
        notes="Close-quarters battle"
    ),
    AttachmentItem(
        name="Sig Romeo5",
        attachment_type=AttachmentType.RED_DOT,
        compatible_calibers=["All"],
        compatible_weapon_types=["rifle", "pistol"],
        effect="Accuracy +20%, MOTAC (motion-activated)",
        notes="Budget-friendly red dot"
    ),

    # Suppressors / Silencers
    AttachmentItem(
        name="SilencerCo Omega 36M",
        attachment_type=AttachmentType.SUPPRESSOR,
        compatible_calibers=["9mm Parabellum", ".45 ACP", "5.56x45mm", ".300 BLK"],
        compatible_weapon_types=["rifle", "pistol"],
        effect="Noise reduction 30-40 dB, accuracy -5% long range",
        notes="Multi-caliber, modular"
    ),
    AttachmentItem(
        name="SureFire SOCOM556-RC2",
        attachment_type=AttachmentType.SUPPRESSOR,
        compatible_calibers=["5.56x45mm NATO"],
        compatible_weapon_types=["rifle"],
        effect="Noise reduction 30 dB, flash suppression",
        notes="US SOCOM standard"
    ),
    AttachmentItem(
        name="Dead Air Sandman-S",
        attachment_type=AttachmentType.SUPPRESSOR,
        compatible_calibers=["5.56x45mm", "7.62x39mm", ".300 BLK"],
        compatible_weapon_types=["rifle"],
        effect="Noise reduction 30-35 dB, durable",
        notes="Full-auto rated"
    ),
    AttachmentItem(
        name="Primitive Suppressor (Oil Can)",
        attachment_type=AttachmentType.SUPPRESSOR,
        compatible_calibers=["9mm", ".45 ACP"],
        compatible_weapon_types=["pistol"],
        effect="Noise reduction 10-20 dB, accuracy -10%",
        notes="Crafted from oil filter; makeshift"
    ),

    # Bipods & Stability
    AttachmentItem(
        name="Harris Bipod 6-9\"",
        attachment_type=AttachmentType.BIPOD,
        compatible_calibers=["All rifle calibers"],
        compatible_weapon_types=["rifle"],
        effect="Stability +30-40% when prone, reduces recoil",
        notes="Classic adjustable bipod"
    ),
    AttachmentItem(
        name="Atlas BT10-LW17",
        attachment_type=AttachmentType.BIPOD,
        compatible_calibers=["All rifle calibers"],
        compatible_weapon_types=["rifle"],
        effect="Stability +40%, pan/tilt, lightweight",
        notes="Precision shooting bipod"
    ),

    # Lasers & Lights
    AttachmentItem(
        name="Crimson Trace Lasergrip",
        attachment_type=AttachmentType.LASER,
        compatible_calibers=["All pistol calibers"],
        compatible_weapon_types=["pistol"],
        effect="Faster target acquisition +20%, low-light aim",
        notes="Grip-integrated laser"
    ),
    AttachmentItem(
        name="Streamlight TLR-1 HL",
        attachment_type=AttachmentType.FLASHLIGHT,
        compatible_calibers=["All"],
        compatible_weapon_types=["rifle", "pistol"],
        effect="Illumination + weapon visibility, blinding flash",
        notes="1000 lumens, rail-mounted"
    ),
    AttachmentItem(
        name="AN/PEQ-15",
        attachment_type=AttachmentType.LASER,
        compatible_calibers=["5.56x45mm NATO", "All rifle"],
        compatible_weapon_types=["rifle"],
        effect="IR laser + illuminator, NVG compatible",
        notes="Military standard laser"
    ),

    # Slings & Grips
    AttachmentItem(
        name="Two-Point Sling",
        attachment_type=AttachmentType.SLING,
        compatible_calibers=["All rifle calibers"],
        compatible_weapon_types=["rifle"],
        effect="Stability +10% when slung, quick transition",
        notes="Standard carry sling"
    ),
    AttachmentItem(
        name="Magpul MS4 Dual Sling",
        attachment_type=AttachmentType.SLING,
        compatible_calibers=["All rifle calibers"],
        compatible_weapon_types=["rifle"],
        effect="Convertible single/two-point, quick adjust",
        notes="Tactical sling"
    ),
    AttachmentItem(
        name="Vertical Foregrip",
        attachment_type=AttachmentType.GRIP,
        compatible_calibers=["All rifle calibers"],
        compatible_weapon_types=["rifle"],
        effect="Recoil control +15%, better handling",
        notes="Rail-mounted grip"
    ),
    AttachmentItem(
        name="Angled Foregrip",
        attachment_type=AttachmentType.GRIP,
        compatible_calibers=["All rifle calibers"],
        compatible_weapon_types=["rifle"],
        effect="Stability +10%, faster target transitions",
        notes="Magpul AFG style"
    ),

    # Additional Attachments to reach ~40
    AttachmentItem("EOTech HHS II (Holo + Magnifier)", AttachmentType.RED_DOT, ["All"], ["rifle"], "Holographic + 3x magnifier", "Close to mid-range combo"),
    AttachmentItem("Aimpoint CompM5", AttachmentType.RED_DOT, ["All"], ["rifle"], "Accuracy +30%, compact", "Military red dot"),
    AttachmentItem("Vortex Razor AMG UH-1", AttachmentType.RED_DOT, ["All"], ["rifle"], "Holographic, durable", "Gen 2 holographic"),
    AttachmentItem("SureFire M300 Mini Scout Light", AttachmentType.FLASHLIGHT, ["All"], ["rifle", "pistol"], "500 lumens, compact", "Scout light"),
    AttachmentItem("Cloud Defensive REIN 2.0", AttachmentType.FLASHLIGHT, ["All"], ["rifle"], "1200 lumens, weapon light", "High-output tactical"),
    AttachmentItem("PEQ-2 Laser", AttachmentType.LASER, ["5.56x45mm"], ["rifle"], "IR laser/illuminator", "Older military PEQ"),
    AttachmentItem("Single-Point Sling", AttachmentType.SLING, ["All rifle"], ["rifle"], "Quick drop/swing", "CQB sling"),
    AttachmentItem("Harris Bipod 9-13\"", AttachmentType.BIPOD, ["All rifle"], ["rifle"], "Stability +35% prone", "Longer adjustable bipod"),
    AttachmentItem("Atlas CAL", AttachmentType.BIPOD, ["All rifle"], ["rifle"], "Stability +45%, pan/tilt", "Advanced bipod"),
    AttachmentItem("Magpul MOE Grip", AttachmentType.GRIP, ["All rifle"], ["rifle"], "Recoil control +10%", "Ergonomic grip"),
    AttachmentItem("KAC Vertical Grip", AttachmentType.GRIP, ["All rifle"], ["rifle"], "Stability +15%", "Knight's Armament grip"),
    AttachmentItem("Trijicon RCR", AttachmentType.RED_DOT, ["All"], ["rifle", "pistol"], "Enclosed emitter, rugged", "New RMR variant"),
    AttachmentItem("Holosun AEMS", AttachmentType.RED_DOT, ["All"], ["rifle"], "Solar + battery, enclosed", "Advanced red dot"),
    AttachmentItem("SilencerCo Hybrid 46M", AttachmentType.SUPPRESSOR, [".223 to .45-70"], ["rifle"], "Multi-caliber suppressor", "Versatile can"),
    AttachmentItem("Dead Air Nomad-30", AttachmentType.SUPPRESSOR, ["5.56 to .300 Win Mag"], ["rifle"], "Lightweight, modular", "Popular suppressor"),
]

# =============================================================================
# Quick Validation / Summary
# =============================================================================

if __name__ == "__main__":
    print("Attachments Database Summary")
    print(f"Total Attachments: {len(ATTACHMENTS)}")
    if len(ATTACHMENTS) > 0:
        print("\nExample Scope:")
        print(next(a for a in ATTACHMENTS if a.attachment_type == AttachmentType.SCOPE))
        print("\nExample Suppressor:")
        print(next(a for a in ATTACHMENTS if a.attachment_type == AttachmentType.SUPPRESSOR))
        print("\nExample Red Dot:")
        print(next(a for a in ATTACHMENTS if a.attachment_type == AttachmentType.RED_DOT))
    print("All attachments loaded.")