import unittest
from unittest.mock import patch

import desk_steps


class DeskStepsFactTests(unittest.TestCase):
    def test_capex_uses_alternate_productive_assets_concept(self):
        def row(tag, val):
            return {
                "form": "10-K",
                "filed": "2026-02-25",
                "start": "2025-01-27",
                "end": "2026-01-25",
                "fp": "FY",
                "fy": 2026,
                "accn": "0001045810-26-000021",
                "val": val,
            }

        payload = {
            "facts": {
                "us-gaap": {
                    "Revenues": {"units": {"USD": [row("Revenues", 200_000_000_000)]}},
                    "PaymentsToAcquireProductiveAssets": {
                        "units": {"USD": [row("PaymentsToAcquireProductiveAssets", -6_042_000_000)]}
                    },
                }
            }
        }
        filing = {"report_date": "2026-01-25", "date": "2026-02-25"}
        with patch.object(desk_steps, "json_get", return_value=payload):
            facts = desk_steps.get_facts("0001045810", "test-agent", filing)

        self.assertEqual(facts["capex"]["tag"], "PaymentsToAcquireProductiveAssets")
        self.assertEqual(facts["capex"]["val"], -6_042_000_000)


if __name__ == "__main__":
    unittest.main()
