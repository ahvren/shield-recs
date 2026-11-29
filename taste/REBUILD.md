# Using taste/ in rebuilds and top-offs

1. `git pull --rebase` in the repo clone first.
2. Treat a title as seen/rated if it is in `feedback/feedback.jsonl` (latest rating wins; skip `test:true`) **or** in `taste/data.py`. `python3 taste/tools/seen.py "Title"` checks both (Shield feedback first).
3. Process new feedback events: skip ids in `feedback/processed.json`, then append the processed ids to it. Never edit `feedback.jsonl`.
4. Save new ratings: they land in `feedback/feedback.jsonl` automatically. If you process ratings that have not synced yet (for example from the CT queue), save them as `taste/pending_applied_<date>.jsonl` and add their ids to `processed.json`. For ratings given in chat only, append a line to `taste/data.py` (same `title|score|qual|medium|year|tags` format).
5. One-time fresh lineups: write `taste/benched_<what>_<date>.json` (note field must say "NOT declined / NOT an exclusion list"). Never use it to exclude titles later.
6. MCU next-ups: update `taste/mcu/` tracker when he reports MCU watches.
7. Commit `taste/` together with `recs.json` and `feedback/processed.json`, `git pull --rebase`, then push to main (commit as ahvren / ahvren@users.noreply.github.com). Never commit tokens or secrets.
