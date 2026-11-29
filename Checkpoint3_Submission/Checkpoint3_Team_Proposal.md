# Checkpoint 3 — Three Checks

**Team:** Three Checks  
**Members:** Aditi Nahane, Shachi, and Mrunalini

## Desk design and joins

```mermaid
flowchart TD
    A[Local page or one command] --> B{Input}
    B -->|ticker| D[Seven SEC data steps]
    B -->|screen| C[EDGAR spinoff seeker]
    C --> E[Candidate and evidence registry]
    E --> D
    D --> F[Timestamped run folder: filings, facts, and close]
    F --> G[Fixed CrewAI Flow: Research Analyst, Financial Analyst, Investment Advisor, Strategy Manager, Verifier]
    F --> H[Deterministic worksheet]
    G --> I[Five-part model report]
    H --> J[Joined report and calculation record]
    I --> J
    J --> K[Evidence hook: sources, values, periods, arithmetic]
    K --> L[Verifier marks and saved report]
```

The code fixes the order. The seeker passes a selected ticker to the seven SEC data steps. Those steps save filings and XBRL facts. The fixed CrewAI Flow writes the five-part report. The worksheet reads the saved facts and market close, then prints its formulas. The evidence hook checks the model report and worksheet. The Verifier checks filing meaning and saves marks. The hook and Verifier can refuse a report.

**Current implementation:** The public repository contains the seven SEC steps, fixed CrewAI Flow, Verifier, LSEG close reader, Streamlit page, EDGAR seeker, worksheet, evidence hook, and one-command pipeline. The original GOOGL and MSFT model outputs remain preserved and were refused by the evidence hook. Separate corrected reports were checked against saved SEC text, facts, and the worksheet. Each corrected report has 21/21 model-verifier marks correct, 21 evidence-hook passes, and a passing worksheet hook. The original refusals remain in their run folders. The team-authored valuation inputs agree on the course formula, rates, deciding number, and $10,000,000 client portfolio.

A local seeker run used LSEG data. Its generated screen and detailed evidence are kept local and Git-ignored while the team checks the data-sharing terms. This page does not publish LSEG prices, market capitalizations, or derived scores. The public repository does not yet contain a shareable ranked-screen artifact.

Shachi completed a fresh-clone attempt on November 29. Her MSFT run failed verification. Its saved hook summary and individual marks disagree on the refusal count. The ready-check record reports the mismatch without changing the marks. PR #3 records that attempt. PR #4 contains code fixes for the confirmed source-handling and hook-count issues. Both pull requests remain open and unmerged. A successful fresh-clone run is still pending.

## What the team owns

**Three Checks owns the filing evidence hook and audit trail.** The hook checks numbers against saved SEC facts, filings, or printed calculations. It writes marks in each run folder and stops a report that fails the checks.

## Member roles

- **Aditi Nahane:** integrate SEC and LSEG data, the run workflow, and the filing-backed run evidence.
- **Shachi:** lead claim audits and check the Verifier's marks against saved filing text.
- **Mrunalini:** lead the valuation worksheet and report interface, and record assumptions and limits.

## Live record so far

There is no eligible report in `runs/live`. The original and corrected GOOGL and MSFT practice reports were saved on 2026-11-22, after their October 28 releases. They are not views recorded within 24 hours of a release. No commit time is recorded. The team selected Salesforce (CRM), with Aditi as primary runner and Mrunalini as backup, and DocuSign (DOCU), with Aditi as primary runner and Shachi as backup. Their expected releases are December 2 and December 3, 2026, respectively. These are plans; neither is a completed live report.

| Ticker | Filing and Accepted time (Eastern) | Run time (Eastern) | Raw model report | Corrected report checks | Live within 24 hours? |
|---|---|---|---|---|---|
| GOOGL | 2026-10-28 16:01:33 | 2026-11-22 17:50:45 | Refused: 6 claims; preserved as `report.md` | 21/21 verifier marks correct; evidence replay 21 passed, 0 refused; worksheet passed | No |
| MSFT | 2026-10-28 16:04:44 | 2026-11-22 17:54:27 | Refused: 7 claims; preserved as `report.md` | 21/21 verifier marks correct; evidence replay 21 passed, 0 refused; worksheet passed | No |

The earlier Lab 09 practice companies were Google and Microsoft. The confirmed Google ticker is `GOOGL` (Alphabet Inc., Class A). [Lab 09 comparison and partner hand-check sheet](Lab09_GOOGL_MSFT_Comparison.md). Under the updated course instruction, the cross-team exchange is optional. The internal README-only ready check remains required and has not passed.

## Checkpoint 3 status

This Markdown page contains the team name, member names, desk diagram, joins, team-owned work, roles, and live record so far. The linked Lab 09 comparison is supporting evidence. The original GOOGL and MSFT practice reports failed the evidence hook; their separate corrected reports passed saved checks. Shachi's November 29 fresh-clone MSFT attempt failed verification, so the required internal ready check remains pending until a successful run is recorded. PR #3 records the failed attempt. PR #4 has proposed code fixes and awaits review and merge. No live report is complete. The team plans the CRM and DOCU reports for their upcoming filings and will run each within 24 hours of the filing's EDGAR Accepted time. The seeker evidence that uses LSEG data remains local; only data allowed by its terms may be shared. This page is ready for the Checkpoint 3 Brightspace upload as an honest status report; it does not claim that pending work is complete.

Course references: [Checkpoint 3 grading entry](https://cinderzhang.github.io/FIN67110-Fall2026/grading.html) · [Lab 09 instructions](https://cinderzhang.github.io/FIN67110-Fall2026/week-05/lab-09-prove-it-together.html)
