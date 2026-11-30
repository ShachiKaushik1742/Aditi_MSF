import unittest

import agent_team


class ManagerFallbackTests(unittest.TestCase):
    def test_fallback_preserves_each_role_once_and_all_headings(self):
        outputs = {
            "Research Analyst": (
                "### Overview\nResearch overview claim.\n\n"
                "### Market Positioning and Growth Outlook\nResearch positioning claim.\n\n"
                "### Future Developments and Strategic Recommendations\nResearch outlook claim.\n\n"
                "Insight: Research claim; filing.txt, line 10."
            ),
            "Financial Analyst": (
                "## Valuation Insights\nFinancial claim.\n\n"
                "Insight: Financial claim; filing.txt, line 20."
            ),
            "Investment Advisor": (
                "## Investment Recommendation\nAdvisor claim.\n\n"
                "Insight: Advisor claim; filing.txt, line 30."
            ),
        }

        report, checks = agent_team.deterministic_manager_report(outputs)

        for claim in (
            "Research overview claim.",
            "Research positioning claim.",
            "Research outlook claim.",
            "Financial claim.",
            "Advisor claim.",
        ):
            self.assertEqual(report.count(claim), 1)
        for heading in (
            "## Overview",
            "## Market Positioning and Growth Outlook",
            "## Valuation Insights",
            "## Future Developments and Strategic Recommendations",
            "## Investment Recommendation",
        ):
            self.assertIn(heading, report)
        self.assertTrue(all(item["status"] == "pass" for item in checks))

    def test_missing_sections_fail_and_remain_unverified(self):
        outputs = {
            "Research Analyst": (
                "### Overview\nResearch overview claim.\n\n"
                "### Market Positioning and Growth Outlook\nResearch positioning claim.\n\n"
                "Insight: Research claim; filing.txt, line 10."
            ),
            "Financial Analyst": (
                "## Valuation Insights\nFinancial claim.\n\n"
                "Insight: Financial claim; filing.txt, line 20."
            ),
            "Investment Advisor": (
                "## Investment Recommendation\nAdvisor claim.\n\n"
                "Insight: Advisor claim; filing.txt, line 30."
            ),
        }

        report, checks = agent_team.deterministic_manager_report(outputs)

        self.assertEqual(report.count("Insight:"), 3)
        self.assertIn("Unverified: substantive content", report)
        self.assertNotIn("No separate claim was supplied", report)
        future_check = next(
            item for item in checks
            if item["part"] == "Future Developments and Strategic Recommendations"
        )
        self.assertEqual(future_check["status"], "fail")
        self.assertIn("substantive section content is missing", future_check["problem"].lower())

    def test_placeholder_only_section_does_not_pass(self):
        outputs = {
            "Research Analyst": (
                "### Overview\nResearch overview claim.\n\n"
                "### Market Positioning and Growth Outlook\n"
                "No separate claim was supplied for this part.\n\n"
                "### Future Developments and Strategic Recommendations\nResearch outlook claim.\n\n"
                "Insight: Research claim; filing.txt, line 10."
            ),
            "Financial Analyst": "## Valuation Insights\nFinancial claim.",
            "Investment Advisor": "## Investment Recommendation\nAdvisor claim.",
        }

        _report, checks = agent_team.deterministic_manager_report(outputs)

        positioning_check = next(
            item for item in checks
            if item["part"] == "Market Positioning and Growth Outlook"
        )
        self.assertEqual(positioning_check["status"], "fail")

    def test_verified_report_discloses_failed_manager_parts(self):
        report = "Filings read: 8-K\nRun time: now\n\n## Overview\nText."
        verified = agent_team.render_verified_report(
            report,
            [],
            "complete",
            [{"part": "Market Positioning and Growth Outlook", "status": "fail"}],
        )

        self.assertIn("Strategy Manager status: FAILED", verified)
        self.assertIn("report remains unverified", verified)
        self.assertIn("Market Positioning and Growth Outlook", verified)

    def test_source_correction_scopes_original_manager_failure(self):
        report = "Filings read: 10-K\nRun time: now\n\n## Overview\nSource-backed text."
        verified = agent_team.render_verified_report(
            report,
            [],
            "complete",
            [{"part": "Overview", "status": "fail"}],
            source_correction=True,
        )

        self.assertIn("the original model report remains unverified", verified)
        self.assertIn("this table verifies the deterministic correction", verified)
        self.assertNotIn("Strategy Manager status: FAILED — report remains unverified", verified)

    def test_exact_fact_evidence_controls_model_scale_error(self):
        items = [{
            "id": "C001",
            "text": "Revenue: $402,836 million.",
            "code_mark": None,
            "code_checks": ["Exact XBRL tag, period, accession, value, and unit match."],
            "facts": [{"val": 402_836_000_000, "unit": "USD"}],
            "correction": "",
        }]
        model = {"items": [{"id": "C001", "mark": "wrong", "reason": "Scale mismatch."}]}
        rows = agent_team.mark_rows(items, model)
        self.assertEqual(rows[0]["mark"], "correct")
        self.assertIn("deterministic exact-fact evidence controls", rows[0]["reason"])


if __name__ == "__main__":
    unittest.main()
