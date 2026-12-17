"""Export regulatory profiles and hardware shipping baselines for Unitree platforms."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class RobotShippingProfile:
    slug: str
    name: str
    crate_weight_kg: float
    battery_wh: float
    un_class: str
    default_exw_usd: float


@dataclass(frozen=True)
class DestinationRule:
    code: str
    region_name: str
    required_certs: List[str]
    adapter_voltage: str
    default_freight_usd_per_kg: float
    default_duty_vat_pct: float
    notes: str


ROBOT_PROFILES: Dict[str, RobotShippingProfile] = {
    "go2-edu": RobotShippingProfile("go2-edu", "Unitree Go2 EDU", 28.0, 432.0, "UN3481 (PI 967)", 11200.0),
    "r1-air": RobotShippingProfile("r1-air", "Unitree R1 AIR", 36.0, 388.0, "UN3481 (PI 967)", 4900.0),
    "r1-edu": RobotShippingProfile("r1-edu", "Unitree R1 EDU", 39.0, 432.0, "UN3481 (PI 967)", 10500.0),
    "r1-a7": RobotShippingProfile("r1-a7", "Unitree R1-A7 (Dual-Arm)", 43.0, 432.0, "UN3481 (PI 967)", 15800.0),
    "g1-basic": RobotShippingProfile("g1-basic", "Unitree G1 Basic", 52.0, 432.0, "UN3481 (PI 967)", 14500.0),
    "g1-edu": RobotShippingProfile("g1-edu", "Unitree G1 EDU", 58.0, 432.0, "UN3481 (PI 967)", 36500.0),
    "b2": RobotShippingProfile("b2", "Unitree B2 Industrial", 85.0, 2250.0, "UN3480/UN3481 Class 9 (>300Wh)", 48000.0),
    "h2": RobotShippingProfile("h2", "Unitree H2 Full-Size", 98.0, 864.0, "UN3481 Class 9 (>300Wh)", 29000.0),
}

DEST_RULES: Dict[str, DestinationRule] = {
    "KR": DestinationRule(
        code="KR",
        region_name="South Korea",
        required_certs=["KC (Adapter / RF-EMC Scope)", "UN38.3 Summary", "MSDS"],
        adapter_voltage="220V / 60Hz (Type C/F)",
        default_freight_usd_per_kg=9.5,
        default_duty_vat_pct=10.0,
        notes="Confirm Korean importer KC clearance scope before shipping 100-unit batches.",
    ),
    "EU": DestinationRule(
        code="EU",
        region_name="European Union",
        required_certs=["CE (Machinery / EMC / RED)", "RoHS DoC", "UN38.3 Summary", "MSDS"],
        adapter_voltage="230V / 50Hz (Type E/F)",
        default_freight_usd_per_kg=12.0,
        default_duty_vat_pct=19.0,
        notes="Verify local EOR VAT/EORI registration for DDP delivery.",
    ),
    "US": DestinationRule(
        code="US",
        region_name="United States",
        required_certs=["FCC Part 15 DoC", "UN38.3 Summary", "MSDS"],
        adapter_voltage="120V / 60Hz (Type A/B)",
        default_freight_usd_per_kg=12.5,
        default_duty_vat_pct=25.0,
        notes="Check Section 301 HTS code classification prior to air/ocean booking.",
    ),
    "JP": DestinationRule(
        code="JP",
        region_name="Japan",
        required_certs=["TELEC / Giteki (Radio)", "PSE (AC Adapter)", "UN38.3 Summary", "MSDS"],
        adapter_voltage="100V / 50-60Hz (Type A)",
        default_freight_usd_per_kg=8.5,
        default_duty_vat_pct=10.0,
        notes="Verify diamond/circle PSE mark on external charger and radio band 2.4/5GHz conformity.",
    ),
    "SG": DestinationRule(
        code="SG",
        region_name="Singapore",
        required_certs=["IMDA Equipment Registration Check", "UN38.3 Summary", "MSDS"],
        adapter_voltage="230V / 50Hz (Type G)",
        default_freight_usd_per_kg=8.0,
        default_duty_vat_pct=9.0,
        notes="Supports direct DDP door-to-lab clearance with local GST invoice.",
    ),
    "AE": DestinationRule(
        code="AE",
        region_name="United Arab Emirates (Dubai)",
        required_certs=["TDRA Radio Check", "ECAS / RoHS", "UN38.3 Summary", "MSDS"],
        adapter_voltage="230V / 50Hz (Type G)",
        default_freight_usd_per_kg=10.5,
        default_duty_vat_pct=10.0,
        notes="Confirm DDP customs broker before loading Class 9 spare battery crates.",
    ),
}
