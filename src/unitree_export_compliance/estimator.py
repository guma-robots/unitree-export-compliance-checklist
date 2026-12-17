"""Fail-closed export compliance checker & EXW/FOB/DDP cost estimator."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, Dict, List, Optional

from .rules import DEST_RULES, ROBOT_PROFILES


INCOTERMS = ("EXW", "FOB", "DDP")


@dataclass
class ExportCheckResult:
    model_slug: str
    model_name: str
    destination: str
    region_name: str
    incoterm: str
    quantity: int
    status: str  # PASS | HOLD
    un_class: str
    battery_soc_pct: float
    required_certs: List[str]
    adapter_voltage: str
    exw_total_usd: float
    freight_dgr_usd: float
    customs_duty_vat_usd: float
    landed_total_usd: float
    landed_per_unit_usd: float
    bulk_tier_discount_pct: float
    blocking_reasons: List[str]
    notes: List[str]

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def check_export_compliance(
    model_slug: str,
    destination: str,
    quantity: int = 1,
    battery_soc_pct: float = 28.0,
    has_un383_summary: bool = True,
    has_msds: bool = True,
    has_dest_cert: bool = True,
    incoterm: str = "DDP",
    unit_exw_usd: Optional[float] = None,
    freight_per_kg_usd: Optional[float] = None,
    duty_vat_pct: Optional[float] = None,
) -> ExportCheckResult:
    """Validate air/ocean export readiness and compute EXW/FOB/DDP landed estimate."""
    mslug = model_slug.strip().lower().replace("_", "-")
    if mslug not in ROBOT_PROFILES:
        raise ValueError(f"Unknown model '{model_slug}'. Valid: {', '.join(sorted(ROBOT_PROFILES))}")
    dcode = destination.strip().upper()
    if dcode not in DEST_RULES:
        raise ValueError(f"Unknown destination '{destination}'. Valid: {', '.join(sorted(DEST_RULES))}")
    term = incoterm.strip().upper()
    if term not in INCOTERMS:
        raise ValueError(f"Unsupported incoterm '{incoterm}'. Valid: {', '.join(INCOTERMS)}")
    if quantity <= 0:
        raise ValueError(f"quantity must be positive, got {quantity}")
    if not (0.0 <= battery_soc_pct <= 100.0):
        raise ValueError(f"Out-of-range battery_soc_pct: {battery_soc_pct}")

    prof = ROBOT_PROFILES[mslug]
    rule = DEST_RULES[dcode]

    blocks: List[str] = []
    notes: List[str] = [rule.notes]

    if battery_soc_pct > 30.0:
        blocks.append(f"IATA_DGR_SOC: Battery SOC {battery_soc_pct:.1f}% > 30.0% UN38.3 air-freight ceiling.")
    if not has_un383_summary:
        blocks.append("MISSING_UN383: Valid UN38.3 battery test summary is mandatory before carrier booking.")
    if not has_msds:
        blocks.append("MISSING_MSDS: Current-year MSDS required for lithium pack clearance.")
    if not has_dest_cert:
        blocks.append(f"MISSING_DEST_CERT: Confirm {', '.join(rule.required_certs)} prior to handover.")
    if prof.battery_wh > 300.0:
        notes.append(f"High-capacity pack ({prof.battery_wh:.0f} Wh): requires Class 9 dangerous-goods air/ocean booking.")

    # Volume discount tier (100+ units reflects 10% wholesale tier; 10-99 units 4%)
    if quantity >= 100:
        disc_pct = 10.0
        notes.append("Bulk >=100 units: 10% tier applied; confirm factory allocation lead time.")
    elif quantity >= 10:
        disc_pct = 4.0
    else:
        disc_pct = 0.0

    base_unit = prof.default_exw_usd if unit_exw_usd is None else float(unit_exw_usd)
    if base_unit <= 0:
        raise ValueError(f"unit_exw_usd must be positive, got {base_unit}")
    exw_total = round(base_unit * quantity * (1.0 - disc_pct / 100.0), 2)

    if term == "EXW":
        freight_usd = 0.0
        duty_usd = 0.0
    elif term == "FOB":
        # Nominal China export port handling & local drayage estimate
        freight_usd = round(95.0 * quantity, 2)
        duty_usd = 0.0
    else:
        fr_rate = rule.default_freight_usd_per_kg if freight_per_kg_usd is None else float(freight_per_kg_usd)
        dv_rate = rule.default_duty_vat_pct if duty_vat_pct is None else float(duty_vat_pct)
        freight_usd = round(prof.crate_weight_kg * quantity * fr_rate, 2)
        duty_usd = round((exw_total + freight_usd) * (dv_rate / 100.0), 2)

    landed_total = round(exw_total + freight_usd + duty_usd, 2)
    landed_per_unit = round(landed_total / quantity, 2)
    status = "HOLD" if blocks else "PASS"

    return ExportCheckResult(
        model_slug=prof.slug,
        model_name=prof.name,
        destination=rule.code,
        region_name=rule.region_name,
        incoterm=term,
        quantity=quantity,
        status=status,
        un_class=prof.un_class,
        battery_soc_pct=round(battery_soc_pct, 1),
        required_certs=list(rule.required_certs),
        adapter_voltage=rule.adapter_voltage,
        exw_total_usd=exw_total,
        freight_dgr_usd=freight_usd,
        customs_duty_vat_usd=duty_usd,
        landed_total_usd=landed_total,
        landed_per_unit_usd=landed_per_unit,
        bulk_tier_discount_pct=disc_pct,
        blocking_reasons=blocks,
        notes=notes,
    )
