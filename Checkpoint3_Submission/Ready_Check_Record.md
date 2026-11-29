# Fresh-clone README ready check

Complete this record after the run. The runner must be a team member who did
not write the README. They must use a fresh clone on their own computer and
follow the README without help.

## Run record

| Field | Record |
|---|---|
| Runner name | Shachi Kaushik |
| Did the runner write the README? | No. The runner confirmed this; README commit `d1e4d63` is by Aditi Nahane (`anahane-24`). |
| Company and ticker chosen by the runner | Attempt 1: NVIDIA Corporation (`NVDA`); attempt 2: Apple Inc. (`AAPL`); attempt 3: Microsoft Corporation (`MSFT`, peer `AAPL`). The MSFT run generated reports but did not pass the final evidence hook. |
| Repository clone URL | `https://github.com/anahane-24/Aditi_MSF.git` |
| Date and time of clone | 2026-11-29 14:52:02 EST |
| Exact command used to install packages | `python3.13 -m venv .venv && source .venv/bin/activate && python -m pip install --upgrade pip && python -m pip install -r requirements.txt` |
| Exact command used to start the page | `python -m streamlit run desk_ui.py --server.port 8502 --server.headless true` |
| Did the runner need help? | No |
| Exact command used to run the desk, if shown | `python desk_pipeline.py MSFT --peers AAPL` |
| Node names and order shown by the page | `Steps (1-7)` -> `Research Analyst` -> `Financial Analyst` -> `Investment Advisor` -> `Strategy Manager` (with retry loop for revisions: `Research Analyst`, `Financial Analyst`, `Investment Advisor`, then `Strategy Manager` final compile) -> `Verifier` -> `Evidence hook on agent-team output` -> `Worksheet from saved run` -> `Worksheet hook` -> `Verifier on joined report` -> `Final evidence hook` -> `Source-backed correction fallback` (stopped with the error below) |
| Run result | **Failed; report not verified.** The MSFT agent flow, worksheet, and joined-report verifier ran, and report files were generated. The final evidence hook refused 29 claims. The source-backed correction fallback then stopped with `ValueError: No saved 10-K line contains depreciation value 34300000000`. Offline replay also refused 29 claims. |
| Verified report path | **None; no report passed final verification.** Generated, unverified files: `data/MICROSOFT_CORP_20261129_150017_434786_EST/verified_report.md` and `data/MICROSOFT_CORP_20261129_150017_434786_EST/desk_final_report.md`. |
| Final evidence hook result | 2 passed, 29 refused (`final_hook_marks.json` and `replay_hook_marks.json`) across 30 evaluated claim blocks |
| Worksheet hook result | `passed` (`worksheet_hook_marks.json`: "Worksheet inputs, sources, and arithmetic match saved facts.") |
| Verifier result | Verifier completed 30 claim checks: 2 `correct`, 28 `unsupported` (`verification_marks.json`). This did not make the report verified because the final evidence hook refused 29 claims. |
| Commit containing this completed record | See the `ready-check-shachi` branch / PR commit history. The record does not embed its own commit SHA because changing the record changes that SHA. |
| Notes or error text | 1. Attempt 1 on `NVDA`: Failed at Step 5 with `KeyError: 'capex'` because the reader did not recognize NVIDIA's `PaymentsToAcquireProductiveAssets` tag for capital expenditures.<br>2. Attempt 2 on `AAPL`: Steps 1-7 and analyst nodes ran; the source-backed correction fallback stopped with `ValueError: No saved 10-K line contains depreciation value 8700000000`.<br>3. Attempt 3 on `MSFT`: The final evidence hook reported 2 passed and 29 refused; the source-backed correction fallback stopped with `ValueError: No saved 10-K line contains depreciation value 34300000000`. Offline replay ran without network or model requests and reported 2 passed and 29 refused. The MSFT report is not verified.<br>4. The three pre-existing GOOGL run folders in this fresh clone were preserved without modification. |

## Runner confirmation

I followed the repository README from my fresh clone. I record the run result
above. I did not change filings, facts, verifier marks, or hook marks to make
the run pass.

Runner initials: SK  Date: 2026-11-29
