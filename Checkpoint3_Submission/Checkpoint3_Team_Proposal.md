# Checkpoint 3 — Three Checks

**Team:** Three Checks  
**Members:** Aditi Nahane, Shachi, and Mrunalini

## Desk design and joins

```mermaid
flowchart TD
    A[Streamlit page or one command] --> B{Input}
    B -->|ticker| E[Selected ticker]
    B -->|screen| C[EDGAR spinoff seeker]
    C --> D[Candidate registry and ranked pick]
    D --> E
    E --> F[Seven SEC data steps]
    F --> G[Timestamped run folder: filings, facts, market close, node records]
    G --> H[Fixed CrewAI Flow: Research Analyst, Financial Analyst, Investment Advisor, Strategy Manager, Verifier]
    H --> I[Agent report and in-flow verifier marks]
    I --> J[Agent-report evidence hook]
    J --> K[Worksheet reads the saved run]
    K --> L[Worksheet hook]
    L --> M[Join: agent report plus worksheet output]
    M --> N[Verifier checks the joined report]
    N --> O[Final evidence hook]
    O -->|pass| P[Verified final report]
    O -->|refuse| Q[Source-backed correction]
    Q --> N
```

Our skill-team join is the pipeline: one command runs the seven SEC data steps, the fixed CrewAI Flow, and the worksheet in order, using the timestamped run folder as the file contract. The worksheet reads saved facts and market data after the agent team. No role calls the seeker or worksheet as a tool. The evidence hook is the guard: it checks the agent report and worksheet outputs and can refuse unsupported claims. The Verifier checks filing meaning and saves marks.

**Current implementation:** The public repository contains the seven SEC steps, fixed CrewAI Flow, Verifier, LSEG close reader, Streamlit page, EDGAR seeker, worksheet, evidence hook, and one-command pipeline. The original GOOGL and MSFT model outputs remain preserved and were refused by the evidence hook. Separate corrected reports were checked against saved SEC text, facts, and the worksheet. Each corrected report has 21/21 model-verifier marks correct, 21 evidence-hook passes, and a passing worksheet hook. The original refusals remain in their run folders. The team-authored valuation inputs agree on the course formula, rates, deciding number, and $10,000,000 client portfolio.

A local seeker run used LSEG data. Its generated screen and detailed evidence are kept local and Git-ignored while the team checks the data-sharing terms. This page does not publish LSEG prices, market capitalizations, or derived scores. The public repository does not yet contain a shareable ranked-screen artifact.

The ready-check record preserves four earlier failed attempts by Shachi on November 29 and their exact errors. It also preserves Shachi's reported AAPL retry: its worksheet hook passed, but its final evidence hook refused 1 of 14 claims because the report rounded diluted shares to 14,720 million while the saved facts say 14,720,306,000. Her review reports 17 team-hook refusals with no source entries and maps each claim to the saved files needed for assessment; that map does not establish that the claims are correct. PR #10's exact-share-count fix was merged at `e896e005`; it does not alter the failed run or its marks.

A later AI-assisted practice by Mrunalini used Python 3.13, passed the model-access check and all 49 tests, and ran MSFT through the page. The original model report remained refused. Its deterministic source-backed correction produced 13 of 13 correct Verifier marks, a passing worksheet hook, a final evidence hook with 13 passed and 0 refused, and an offline replay with 13 passed and 0 refused. The record states that AI assistance was used. Under the current project rule, this proves that the corrected technical path can run, but it does not satisfy the unaided ready-check gate. PR #12 contains the evidence fix and signed practice record and was merged into `main` at commit `6f0ceea`.

## What the team owns

**Three Checks owns the filing evidence hook and audit trail.** The hook checks numbers against saved SEC facts, filings, or printed calculations. It writes marks in each run folder and stops a report that fails the checks.

## Member roles

- **Aditi Nahane:** integrate SEC and LSEG data, the run workflow, and the filing-backed run evidence.
- **Shachi:** lead claim audits and check the Verifier's marks against saved filing text.
- **Mrunalini:** lead the valuation worksheet and report interface, and record assumptions and limits.

## Live record so far

There is no eligible report in `runs/live`. The original and corrected GOOGL and MSFT practice reports were saved on 2026-11-22, after their October 28 releases. They are not views recorded within 24 hours of a release. No commit time is recorded. The team selected Salesforce (CRM), with Aditi as primary runner and Mrunalini as backup, and DocuSign (DOCU), with Aditi as primary runner and Shachi as backup. Their expected releases are December 2 and December 3, 2026, respectively. These are plans; neither is a completed live report.

| Ticker | Filing and Accepted time (Eastern) | Run time (Eastern) | Original report and hook marks | Corrected report checks | Live within 24 hours? |
|---|---|---|---|---|---|
| GOOGL | 2026-10-28 16:01:33 | 2026-11-22 17:50:45 | Overall refused. Summary: 1 passed, 6 refused; 6 individual marks: 1 passed, 5 refused. Raw `report.md` preserved. | 21/21 verifier marks correct; evidence replay 21 passed, 0 refused; worksheet passed | No |
| MSFT | 2026-10-28 16:04:44 | 2026-11-22 17:54:27 | Overall refused. Summary: 0 passed, 7 refused; 6 individual marks: all 6 refused. Raw `report.md` preserved. | 21/21 verifier marks correct; evidence replay 21 passed, 0 refused; worksheet passed | No |

The earlier Lab 09 practice companies were Google and Microsoft. The confirmed Google ticker is `GOOGL` (Alphabet Inc., Class A). [Lab 09 comparison and partner hand-check sheet](Lab09_GOOGL_MSFT_Comparison.md). Under the updated course instruction, the cross-team exchange is optional. The internal README-only ready check remains required and has not passed.

## Checkpoint 3 status

This page contains every Checkpoint 3 proposal element: the team name, a sequential desk diagram, the pipeline and guard joins, the team-owned component, each member's role, and the live record so far. The original GOOGL and MSFT practice reports were refused by their evidence hooks; their separate corrected reports passed saved checks. Shachi's reported AAPL retry remains failed and incomplete as an audit record. The successful AI-assisted MSFT practice remains recorded without being relabeled as an unaided pass. The ready check therefore remains pending. No eligible live report is complete. The team has recorded Salesforce (CRM), with Aditi as primary runner and Mrunalini as backup, and DocuSign (DOCU), with Aditi as primary runner and Shachi as backup. These are plans, not completed live reports. The seeker evidence that uses LSEG data remains local; only data allowed by its terms may be shared. The Markdown proposal is prepared for the student to upload; no Brightspace action was performed.

Course references: [Checkpoint 3 grading entry](https://cinderzhang.github.io/FIN67110-Fall2026/grading.html) · [Lab 09 instructions](https://cinderzhang.github.io/FIN67110-Fall2026/week-05/lab-09-prove-it-together.html)

This is a learning exercise, not financial advice.

AI assistance: OpenAI ChatGPT, Codex CLI, Purdue GenAI Studio (Qwen3-Coder), Google Antigravity, and Orca. I verified the sources myself; the judgments are mine.

Any remaining errors are my own.
