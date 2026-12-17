"""CLI entry point for unitree-export-compliance-checklist."""

from __future__ import annotations

import argparse
import json
import sys
from typing import List, Optional

from .estimator import ExportCheckResult, check_export_compliance
from .rules import DEST_RULES, ROBOT_PROFILES


def format_text(res: ExportCheckResult) -> str:
    lines = [
        f"Unitree Export Compliance & Landed Cost [{res.status}]",
        f"  Model / Qty   : {res.model_name} x{res.quantity} (Bulk Disc: {res.bulk_tier_discount_pct:.0f}%)",
        f"  Destination   : {res.destination} ({res.region_name}) | Incoterm: {res.incoterm}",
        f"  UN38.3 / SOC  : {res.un_class} | SOC={res.battery_soc_pct:.1f}%",
        f"  Required Certs: {', '.join(res.required_certs)}",
        f"  Power Supply  : {res.adapter_voltage}",
        f"  EXW Total     : USD {res.exw_total_usd:,.2f}",
        f"  Freight / DGR : USD {res.freight_dgr_usd:,.2f}",
        f"  Duty / VAT    : USD {res.customs_duty_vat_usd:,.2f}",
        f"  Landed Total  : USD {res.landed_total_usd:,.2f} (USD {res.landed_per_unit_usd:,.2f}/unit)",
    ]
    for b in res.blocking_reasons:
        lines.append(f"  [BLOCK] {b}")
    for n in res.notes:
        lines.append(f"  [NOTE] {n}")
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="unitree-export-check",
        description="Unitree export compliance validator (UN38.3, CE, FCC, KC, TELEC) & EXW/FOB/DDP estimator.",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", help="List supported robot shipping profiles and destination rules.")
    p_list.add_argument("--format", choices=("text", "json"), default="text")

    p_chk = sub.add_parser("check", help="Validate export compliance and compute landed cost.")
    p_chk.add_argument("--model", required=True, help="go2-edu, r1-air, r1-edu, r1-a7, g1-basic, g1-edu, b2, h2")
    p_chk.add_argument("--dest", required=True, help="KR, EU, US, JP, SG, AE")
    p_chk.add_argument("--qty", type=int, default=1)
    p_chk.add_argument("--soc", type=float, default=28.0, help="Battery shipping SOC percent (<=30.0 for air).")
    p_chk.add_argument("--incoterm", default="DDP", choices=("EXW", "FOB", "DDP"))
    p_chk.add_argument("--no-un383", action="store_true", help="Simulate missing UN38.3 test summary.")
    p_chk.add_argument("--no-msds", action="store_true", help="Simulate missing MSDS.")
    p_chk.add_argument("--no-dest-cert", action="store_true", help="Simulate missing destination certification.")
    p_chk.add_argument("--unit-exw-usd", type=float, default=None)
    p_chk.add_argument("--format", choices=("text", "json"), default="text")

    args = parser.parse_args(argv)

    if args.cmd == "list":
        data = {
            "models": [vars(p) for p in ROBOT_PROFILES.values()],
            "destinations": [vars(d) for d in DEST_RULES.values()],
        }
        if args.format == "json":
            print(json.dumps(data, indent=2))
        else:
            for p in ROBOT_PROFILES.values():
                print(f"{p.slug:10s} | {p.name:26s} | {p.crate_weight_kg:4.0f}kg | {p.battery_wh:5.0f}Wh | {p.un_class}")
            for d in DEST_RULES.values():
                print(f"{d.code:4s} | {d.region_name:28s} | {', '.join(d.required_certs)}")
        return 0

    try:
        res = check_export_compliance(
            model_slug=args.model,
            destination=args.dest,
            quantity=args.qty,
            battery_soc_pct=args.soc,
            has_un383_summary=not args.no_un383,
            has_msds=not args.no_msds,
            has_dest_cert=not args.no_dest_cert,
            incoterm=args.incoterm,
            unit_exw_usd=args.unit_exw_usd,
        )
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if args.format == "json":
        print(json.dumps(res.to_dict(), indent=2, ensure_ascii=False))
    else:
        print(format_text(res))

    return 1 if res.status != "PASS" else 0


if __name__ == "__main__":
    sys.exit(main())
