"""Unit tests for unitree_export_compliance (zero external dependencies)."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from unitree_export_compliance.cli import main as cli_main  # noqa: E402
from unitree_export_compliance.estimator import check_export_compliance  # noqa: E402
from unitree_export_compliance.rules import DEST_RULES, ROBOT_PROFILES  # noqa: E402


class TestUnitreeExportCompliance(unittest.TestCase):
    def test_supported_destinations_and_models_present(self) -> None:
        for d in ("KR", "EU", "US", "JP", "SG", "AE"):
            self.assertIn(d, DEST_RULES)
        for m in ("go2-edu", "r1-air", "r1-edu", "g1-edu", "b2", "h2"):
            self.assertIn(m, ROBOT_PROFILES)

    def test_kr_100_unit_r1_bulk_ddp_passes_with_10pct_tier(self) -> None:
        res = check_export_compliance("r1-edu", "KR", quantity=100, battery_soc_pct=28.0, incoterm="DDP")
        self.assertEqual(res.status, "PASS")
        self.assertEqual(res.bulk_tier_discount_pct, 10.0)
        self.assertEqual(res.exw_total_usd, 945000.0)
        self.assertGreater(res.landed_total_usd, res.exw_total_usd)

    def test_soc_above_30_triggers_hold_and_cli_nonzero(self) -> None:
        res = check_export_compliance("g1-edu", "EU", battery_soc_pct=65.0)
        self.assertEqual(res.status, "HOLD")
        self.assertTrue(any("IATA_DGR_SOC" in b for b in res.blocking_reasons))
        self.assertEqual(cli_main(["check", "--model", "g1-edu", "--dest", "EU", "--soc", "65"]), 1)

    def test_missing_un383_and_msds_blocked(self) -> None:
        res = check_export_compliance("go2-edu", "JP", has_un383_summary=False, has_msds=False)
        self.assertEqual(res.status, "HOLD")
        self.assertGreaterEqual(len(res.blocking_reasons), 2)

    def test_missing_dest_cert_blocked(self) -> None:
        res = check_export_compliance("b2", "US", has_dest_cert=False)
        self.assertEqual(res.status, "HOLD")
        self.assertTrue(any("MISSING_DEST_CERT" in b for b in res.blocking_reasons))

    def test_exw_zero_freight_and_duty(self) -> None:
        res = check_export_compliance("r1-air", "SG", quantity=2, incoterm="EXW")
        self.assertEqual(res.freight_dgr_usd, 0.0)
        self.assertEqual(res.customs_duty_vat_usd, 0.0)
        self.assertEqual(res.landed_total_usd, res.exw_total_usd)

    def test_invalid_destination_raises(self) -> None:
        with self.assertRaises(ValueError):
            check_export_compliance("r1-edu", "ZZ")

    def test_cli_list_and_pass_check_exit_zero(self) -> None:
        self.assertEqual(cli_main(["list", "--format", "json"]), 0)
        self.assertEqual(cli_main(["check", "--model", "r1-edu", "--dest", "SG", "--qty", "10", "--format", "json"]), 0)


if __name__ == "__main__":
    unittest.main()
