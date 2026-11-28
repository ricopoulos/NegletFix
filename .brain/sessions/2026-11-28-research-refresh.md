# Session: November 28 Research Refresh

**Date**: 2026-11-28
**Status**: Complete

## Objectives
- Recheck the NegletFix clinical-trial, publication, Paris/institutional, and social/video discovery channels since October 5.
- Preserve a source-backed static research monitor and a distinct protocol verdict.

## Outcomes
- Rechecked all 37 October ClinicalTrials.gov records; five status changes were recorded, including `CTG-003` / NCT05894434 now recruiting for Wake Forest's randomized AV-versus-auditory-only trial with a chronic arm. No new results were posted in the followed records.
- Added `CTG-038` / NCT07959926, a five-person Prague early-stroke posture/visual-rehab pilot whose stated 12-month window excludes Eric's 2021 stroke.
- Added PubMed rows `PM-014..PM-016`: ADAPT eye-tracked motion-discrimination assessment, SEARCH scanning-versus-sham economic analysis, and a small observational prognostic model. `PM-012` was already captured despite its November print issue. Source queue now has 94 unique rows; trial snapshot has 38 unique NCT IDs.
- Rechecked AP-HP HEMIANOTACS and Rothschild/INSERM Paris/French leads. HEMIANOTACS is completed with no posted results, Rothschild is not yet recruiting. Targeted Mayo, YouTube, X and LinkedIn scans did not promote a directly applicable primary result.
- Verdict unchanged: no Quest protocol adjustment based on these leads. The next product work is measured boundary/probe/staircase retuning after the Quest returns.

## Files Modified
- `docs/research/source-queue-2026-05-25.csv`, `docs/research/clinical-trials-watchlist-2026-11-28.csv`, `docs/research/clinical-trials-watchlist-2026-11-28.md`, `docs/research/research-refresh-2026-11-28.md`, and `docs/research/research-monitor-2026-11-28.html`.
- `scripts/generate-research-monitor-2026-11-28.py`.
- `.brain/index.json`, `.brain/wiki/index.md`, `.brain/wiki/clinical-trials-watchlist.md`, `.brain/wiki/research-papers-index.md`, and this session summary.
- `.brain/backlog.md` checked; Quest wait and retuning plan are still accurate, so no edit.

## Validation
- ClinicalTrials.gov v2 API queried for all 37 prior IDs and first-posted window; PubMed E-utilities searched by publication and entry dates, with primary abstracts read for promoted papers.
- JSON parsing, CSV field/ID/NCT uniqueness, source-queue-to-watchlist consistency, HTML parse/card count/local-link checks, generator syntax and `git diff --check` completed before commit. Browser visual inspection was blocked by the in-app browser's `file:` URL policy; no alternate browser route was used. No Unity, headset or clinical testing was performed.

## Remote Drift Check
- Skipped: no remote server configured for NegletFix.

## Branch Status
- `main` synchronized with `origin/main` at start; no unmerged remote branches. Historical `elated-kepler` checkout left untouched.

## Dirty Tree Status
- Session-owned research/memory files listed above are selectively committed and pushed during closeout.
- Pre-existing/user-owned: `docs/Eric Files/`, the previous BioRender report/draft images, older YouTube episode HTML, and two Compass markdown artifacts. Untouched and not staged.
- Generated/local candidates: `.codex/`, root `SmokeResults/`, Unity `.utmp/`, untracked Unity smoke logs/CSVs/XML/screenshots, tutorial/template assets, and contrast screenshots. Untouched and not staged.
- No tracked Unity, release or protocol-relevant code was modified.

## Wiki / Relationships
- Updated trial, papers and wiki index pages with source-mapped current-status claims; preserved earlier snapshots as dated history.
- `.brain/relationships.md` checked for actual contacts; none occurred in this research-only session, so no relationship changes.
- Obsidian inbox scan showed no new NegletFix-specific note.

## Next Steps
- On Quest return, perform measured `-5°`/`-8°` boundary probes, catch/probe trials and bounded contrast staircase work; record fatigue and keep assessment separate from rehabilitation.
- Watch NCT05894434 for protocol/results, HEMIANOTACS for deposited/verified linked results, Rothschild for actual recruitment, and ADAPT for replication or clinical availability.
