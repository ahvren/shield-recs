# Using taste/ in rebuilds and top-offs

1. `git pull --rebase` in the repo clone first.
2. Treat a title as seen/rated if it is in `feedback/feedback.jsonl` (latest rating wins; skip `test:true`) **or** in `taste/data.py`. `python3 taste/tools/seen.py "Title"` checks both (Shield feedback first).
3. Process new feedback events: skip ids in `feedback/processed.json`, then append the processed ids to it. Never edit `feedback.jsonl`.
4. Save new ratings: they land in `feedback/feedback.jsonl` automatically. If you process ratings that have not synced yet (for example from the CT queue), save them as `taste/pending_applied_<date>.jsonl` and add their ids to `processed.json`. For ratings given in chat only, append a line to `taste/data.py` (same `title|score|qual|medium|year|tags` format).
5. One-time fresh lineups: write `taste/benched_<what>_<date>.json` (note field must say "NOT declined / NOT an exclusion list"). Never use it to exclude titles later.
6. MCU next-ups: update `taste/mcu/` tracker when he reports MCU watches.
7. Commit `taste/` together with `recs.json` and `feedback/processed.json`, `git pull --rebase`, then push to main (commit as ahvren / ahvren@users.noreply.github.com). Never commit tokens or secrets.

## Checking a proposed feed

The daily run fills gaps and updates offers. The weekly run also revisits the order of all three rows. Both runs start from the current main commit. With the GitHub connector, pin the head and its recursive tree instead of using a local pull. Only the final commit should advance main.

1. Read `EVENTS` from `taste/tools/seen.py` for real, deduplicated inputs and `FB` for events still in effect. Compare event IDs to `processed_ids`. Preserve old test IDs in the checkpoint. The lookup excludes both the ignored IDs and flagged tests. Pass `seen(title, tmdb, typ, year)` with `movie` or `show` so films and shows can share a name. Also check alternate titles and franchise order.
2. Prepare a candidate copy of the existing JSON. Use the existing tools to find US subscription offers and posters. Review episode or season coverage and write the reasons and synopses. Use a fresh scratch directory for the candidate and per-run caches. Put new JPEGs under `posters/` and keep previous artwork available for cached feeds.
3. From the repo root, run the commands below. Use a new staging directory each time. For a sparse copy, supply `--tree <path-to-recursive-tree.json>` to identify unchanged posters at the pinned commit. Omit `--full` for a daily update. A verified new season may be allowed with `--returning <IMDb-ID>` after checking the season itself and labeling it in the card.

```sh
python3 taste/tools/test_refresh.py
python3 taste/tools/refresh.py /tmp/shield/draft.json --stage /tmp/shield/release --full
```

The second command validates the proposed lineup, refreshes US offer links, and stages the feed and checkpoint together. It does not rank titles or publish. Without a draft, it checks the current feed. Without `--stage`, it writes nothing. An unchanged daily run produces no output files. Resolve any errors and rerun before publishing.

4. Include only the staged pair, required new posters and applicable taste updates in one commit. With the GitHub connector, base the tree on the pinned commit's tree, use the pinned commit as parent and require the same head for a non-forced main update. If main moves, reconcile the new feedback before retrying. Read back the committed files, then check the Pages build and published feed separately.
