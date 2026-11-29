# Seeker factor evidence status

Checked: 2026-11-29

Status: **No candidate can be ranked from the evidence tracked in this
repository. Do not fill or estimate any missing factor.**

## Evidence checked

- `config/spinoff_factors.md` and `config/spinoff_factors.json` declare a
  90-day window and four factors.
- `spinoff_seeker.py` reads the factor configuration and marks a candidate
  unranked when any declared feature is not numeric.
- `tests/test_spinoff_seeker.py` proves that a missing feature produces an
  unranked candidate and no total score.
- `week4_prework_status.md` and the team action plan refer to
  `screens/latest/20261122_152259/screen.md` and say that the run found 56 Form
  10 filings. That screen and its `registry.json` are not tracked in the
  current branch, the base branch, or PR #2. The 56-candidate result therefore
  cannot be inspected or treated as repository evidence.

## Factor-by-factor result

| Declared factor | Feature field | Supported source path in current code | Evidence result | Required treatment |
|---|---|---|---|---|
| Post-distribution selling pressure | `window_return` | If a filing supplies a distribution date, SEC ticker mapping supplies a ticker, and the configured closes reader returns prices, code calculates `(last close / first close) - 1` for the available portion of the 90-day window. | No tracked screen or registry shows the input closes, price dates, source, or calculated value for a candidate. The code also uses the run end date when the full 90-day window has not elapsed. | Leave unavailable. Do not call a partial window a 90-day return. |
| Spinoff relative capitalization size | `relative_size_ratio` | None. The configuration defines the field, but `spinoff_seeker.py` does not fetch or calculate the spinoff and parent market capitalizations. | Unsupported. | Leave unavailable until both capitalization values, dates, sources, and arithmetic are saved. |
| Clean spinoff balance-sheet leverage | `debt_to_equity` | None. The configuration defines the field, but the seeker does not extract debt or stockholders' equity from a filing or facts file. | Unsupported. | Leave unavailable until the filing, statement type, period, tags or lines, and arithmetic are saved. |
| Direct insider ownership and alignment | `insider_ownership_pct` | None. The configuration defines the field, but the seeker does not parse beneficial-ownership tables or Form 4 transactions into this percentage. | Unsupported. | Leave unavailable until the numerator, denominator, ownership date, filing section, and arithmetic are saved. Do not substitute Form 4 purchase counts for ownership percentage. |

## Conclusion

The ranking remains an unvalidated hypothesis. The configuration, scoring
rule, and synthetic tests are present, but the tracked repository has no
candidate-level evidence for the four declared feature values. A future
supported run must save the screen, registry, price dates and sources, filing
accessions and lines or tags, calculations, and explicit unavailable fields.
Until then, every affected candidate remains unranked.

Screens, not recommendations.
