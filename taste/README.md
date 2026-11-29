# taste/: Chris's Shield taste and rebuild state

Everything the recommender uses to decide what to put in `recs.json`, kept in the repo so it is backed up and shared across runs.
**This folder is the canonical copy.** On the box, `/workspace/taste` is a symlink to this folder.

> Heads up: this repo is public, so everything here (ratings, declines, watch history) is publicly readable.

## Where the ratings live
| Source | What it holds |
|---|---|
| `../feedback/feedback.jsonl` | **Shield app ratings/declines/watched** (append-only, written by the CT app). The newest ratings. Never edit it. |
| `../feedback/processed.json` | Event ids already folded into recs.json. |
| `data.py` | Manual and ChatGPT-handoff history: 266 movies and 105 series with scores (`title|score|qual|medium|year|tags`). Older and broader than the Shield feedback. Where both exist, the Shield feedback is newer. |
| `pending_applied_2026-11-28.jsonl` | Copy of the 16 events (13 queued on CT 114 + 3 more) that were processed on 2026-11-28 while the CT's GitHub token was expired. They are also in `feedback.jsonl` now and in `processed.json`. |

## Files
- `data.py`: the ratings table above (python module, `ROWS`).
- `analysis.py`: reads `data.py`, writes `stats.md` (genre/score statistics).
- `stats.md`: output of `analysis.py`.
- `taste-analysis.md` / `.html` / `.pdf`: the written taste profile and analysis.
- `benched_*.json`: titles set aside for one-time fresh lineups (2026-10-30, 10-30b, 11-08 Movies and Shows, 11-28 Movies and Shows). **These are NOT exclusion lists and NOT declines.** Those titles stay eligible for future top-offs and weekly rebuilds (some were later rated and are excluded for that reason only). They are a record of what was on screen.
- `mcu/`: MCU chronological watch tracker (`... v2.xlsx` is the latest) plus the script that generated it. Used for MCU next-ups.
- `tools/`: helper scripts for rebuilds (JustWatch US queries `jwq.py`/`jwlib.py`/`browse.py`/`find2.py`/`filt.py`, and `seen.py`, which answers "has he rated this?"). They use scratch files in `$SHIELD_WORK` (default `/workspace/shield-work`) and the repo at `$SHIELD_REPO` (default `/workspace/shield-recs/`).
- `examples/`: snapshots of the build scripts used for the 2026-11-27 weekly rebuild and the 2026-11-28 one-time refresh. Reference only.

See `REBUILD.md` for how runs should use and update this folder.
