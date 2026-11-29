# Future live-release decision status

Checked: 2026-11-29

Status: **Team decision required. No qualifying live report is claimed.**

The tracked Checkpoint 3 notes do not name all required decision fields. They
do not establish a selected company and ticker, an expected release date, a
primary runner, a backup runner, the members who agreed, or a decision date.
The November 22 GOOGL and MSFT work was completed after the course's 24-hour
window and is practice evidence only.

The team must complete this block itself:

```text
Company:
Ticker:
Expected release date, or "date not announced":
Investor Relations or EDGAR page to watch:
Primary runner:
Backup runner:
Team members who agreed:
Decision date:
```

After the eligible filing appears, the assigned runner must:

1. Record the SEC filing URL, form, accession number, and EDGAR `Accepted`
   time with its time zone.
2. Start the desk no later than 24 hours after that `Accepted` time.
3. Save the original run folder, filing texts, facts, market-data output, node
   inputs and outputs, report, verifier marks, worksheet marks, evidence-hook
   marks, run time, and any errors.
4. Keep a failed run and its original marks. Correct only the source, code, or
   instructions, then rerun. Do not edit filings, facts, or marks to force a
   pass.
5. Record the result in `runs/live` or the team's documented live-run location
   and update the Checkpoint 3 live-record table.

Until the team completes the decision block and an eligible filing occurs,
the live-release item remains pending.
