
# Movie & TV Taste Analysis: Blind, Independent Calibration

*Prepared for Chris Campbell on Oct 17, 2026. Source: the full ratings export (371 scored rows, 133 rows marked -1, 4 qualitative rows). The analysis was done from scratch. No earlier assistant recommendations or theories were used.*

## 0. Method and data handling

- **Primary modeling set (n = 355):** exact whole-title scores (348) plus exact season-block scores (7: Squid Game S1/S2, Umbrella Academy early/later, Westworld early/later, BEEF S1). Season blocks are separate units and are never averaged into an overall score for the show.
- **Kept qualified and left out of the primary statistics (16 rows):** approximate scores (AHS early ~10, AHS S13 ~4, Family Guy early ~9 / current ~7.5, SAO early ~10, TWD late ~2, Hokum ~6), "so far" scores (Alice in Borderland ~7.9, Reacher 8, Wheel of Time 7), ranges (Room 104 first 5 episodes 4–6, Secret Level episodes 7–8.5, TWD early 8–9), single episodes (AHS Stories best and worst), and recalled scores (The Crow, 8, last seen about 30 years ago). These rows still count as **qualitative evidence**. A sensitivity check that included them with range midpoints changed nothing: the mean went from 8.21 to 8.17, and the median stayed at 8.
- **Excluded from modeling:** all -1 rows (unseen or not remembered, **never** a dislike) and the 4 unscored rows in section D. Section C titles are eligible as recommendations.
- **Ambiguous versions:** "Total Recall" has no year (1990 or 2012), so I left it out of the release-era analysis. "Poltergeist (newer film)" is treated as the 2015 remake.
- **Genre buckets are my own** and are subjective. A title can carry several tags. All tables come from a Python script (`/workspace/taste/analysis.py`, data in `data.py`).
- Viewing histories were not used.

## 0.1 Your scale: an 8 is average

| Statistic | Value |
|---|---|
| Mean / median / SD | 8.21 / **8.0** / 1.25 |
| Percentiles: 10th / 25th / 50th / 75th / 90th / 95th | 7 / 7.5 / 8 / 9 / 9.8 / 10 |
| Most common scores | 8 (84 titles), 9 (67), 7 (49), 8.5 (28), 7.5 (24), 10 (23) |
| Share of titles at 10 or higher | 10% (34 titles); 11 or higher is 3% (9) |
| Share at 6 or lower | 6% |

**Reading your scale:** 7 is about the 7th percentile, and 8 is about the 30th. An **8.5 is a coin flip**: 45% of titles score at or above it. A **9 is top third**, 9.5 or higher is top 14%, 10 or higher is top 10%, and 11 or higher is top 3%. Your genuine dislikes are rare (6% at 6 or below). When you do dislike something, the score drops sharply (2–5).

**Series score higher than films:** the series median is **9.0** (mean 8.73, 23% at 10 or higher), while the film median is **8.0** (mean 8.03, 5% at 10 or higher). *Hypothesis:* this is partly survivorship. Shows you didn't like tend to get dropped unrated (Peaky Blinders, The Last Kingdom, BEEF S2, Room 104), while every film you finish gets a score. So for shows you stick with past episode 3, I start predictions around 8.7, not 8.0.

## 1. Preference patterns (evidence and counterexamples)

### Strong positives

**1. Large-scale, world-built epics. This is your strongest film signal.**
The 9 titles tagged *epic* average **10.0**, and 56% of them score 10 or higher: Fellowship 12, Two Towers 11, Return of the King 11, The Hobbit: An Unexpected Journey 10, Dune 10, Gladiator 9.5, Kingdom of Heaven (DC) 9, The Last Samurai 9, Troy 8.5. The same appetite shows up on TV (Game of Thrones 10, The Witcher 10, House of the Dragon 9, Shōgun 9) and in anime (Hunter x Hunter 13, FMA: Brotherhood 10.5, Frieren 10).
*Counterexamples:* Warcraft 7.5, Narnia 7.5, The Wheel of Time 7 *(so far)*, Rogue One 3, Dune: Prophecy 8, Oppenheimer 7.5. Scale by itself doesn't get there. The winners pair scale with strong craft and a clear central quest. The misses are weaker executions, family-pitched, or (Rogue One) unclear (see section 2).

**2. Rule-based high concepts: puzzles with internal logic.**
The Matrix 10, Inception 10, The Martian 10, Dark 10, Westworld early seasons 11, Black Mirror 10, The Truman Show 9.8, Looper 9, The Prestige 9, Edge of Tomorrow 9, Shutter Island 9, Equilibrium 9, Under the Skin 9, Mr. Robot 9.5, Squid Game S1 10. In anime the same signal shows up as rules-heavy power systems and strategic fights: Hunter x Hunter 13 and FMA: Brotherhood 10.5.
*Counterexamples:* Arrival 8, Blade Runner 2049 8, Ex Machina 8, The OA 7, ARQ 7, TAU 7, Time Trap 7.5, The Cloverfield Paradox 7, The Sixth Sense 7.9. *Hypothesis:* the concept has to come with momentum and a payoff. Slow, contemplative sci-fi (Arrival, BR2049) and low-budget one-room concepts land at your average, not above it.

**3. Irreverent wit layered on a genre. This is the clearest cross-medium pattern.**
In films, comedy mixed with genre, spoof, or satire averages **8.31** (n = 43), while comedy with no genre hook averages **7.26** (n = 31; 0% at 10 or higher). Examples: Idiocracy 10, Shaun of the Dead 10, The Truman Show 9.8, Guardians of the Galaxy 9.5, Bullet Train 9.5, Hot Fuzz 9, Don't Look Up 9, Zombieland 9, Warm Bodies 9.
Superhero titles split the same way. Irreverent ones average about **9.3** (The Boys 10, Umbrella Academy early 10, Spider-Verse 11, Guardians 9.5, Deadpool 9 and 9, The Suicide Squad 9, Kick-Ass 8, Thor: Ragnarok 8). Grounded, serious ones average about **8.2** (The Punisher 7, Daredevil 7.5, Jessica Jones 8, Man of Steel 7, BvS 8, Watchmen TV 8, the Nolan films 9, Logan 9).
On TV, the top tier is genre comedy: Archer 11, Futurama 11, Rick and Morty 10, Wednesday 10.1, Fallout 9.9, The Orville 9.5.
*Counterexamples:* Galaxy Quest 7, Men in Black 7, Ghostbusters 6, Back to the Future 6, Free Guy 7, South Park 6, The Good Place 6. Genre plus jokes is a strong prior, not a guarantee.

**4. Competent professionals under pressure: assassins, operators, criminals who are good at the job.**
The *assassin* tag averages 8.61, with none at 6 or below: John Wick 10, Kate 9, Kill Bill 9 and 9, Wanted 9, The Accountant 8.9, The Equalizer 8.7, Ava 8.5. Crime drama follows the same logic: Ozark 11, Breaking Bad 9.5, Dexter 9.5, Catch Me If You Can 9.5, Better Call Saul 9, The Lincoln Lawyer 9.
*Counterexamples:* The Mother 7, Mr. Right 7, Sweet Girl 7, 6 Underground 7, The Gray Man 8. Generic Netflix-tier action has a floor around 7–8. The 9-plus scores need a distinctive world or style (Wick, Kill Bill, Bullet Train).

**5. Western adult animation and anthology formats.**
Western adult animation has the highest share of 10s in any medium: **36%** score 10 or higher (mean 9.0). Examples: Archer 11, Futurama 11, Rick and Morty 10, Love, Death & Robots 10, American Dad 9.5, Castlevania 9, Disenchantment 9. Short-form sci-fi anthologies also do well: Black Mirror 10, Love, Death & Robots 10, Oats Studios 10.
*Counterexamples:* Arcane 7, South Park 6, Secret Level 7–8.5 *(episode range)*, AHS anthology swings (seasons ~10 down to ~4; AHS Stories 7).

### Strong negatives and penalties

**6. Sports, family animation, and uplift dramas.**
Sports films average 6.5 (Remember the Titans 4, Talladega Nights 7, Dodgeball 7.5, Benchwarmers 7). Family animation averages about 7.1 (The Secret Life of Pets 6, WALL-E 6.5, Shrek 7, The Boss Baby 7.5). Prestige or inspirational dramas also run low: The Shawshank Redemption 6, The Devil Wears Prada 5, The Social Network 7, Oppenheimer 7.5, The Dropout 7.5, Cast Away 7.5.
*Counterexamples:* Forrest Gump 9, Catch Me If You Can 9.5, The Wolf of Wall Street 8.5, Chernobyl 9, The Queen's Gambit 8.5. *Hypothesis:* sentimental uplift is the penalty, not drama. Con-artist energy or a high-stakes disaster lifts a drama.

**7. Seasons that decline. You score seasons independently, and a decline costs a show heavily.**
Westworld 11 → 4, Squid Game 10 → 7, Umbrella Academy 10 → 8, TWD 8–9 → ~2, AHS ~10 → ~4 (S13), Family Guy ~9 → ~7.5, and SAO declined later (no number). BEEF S1 was an 8, and S2 was dropped after one episode.
*Counterexamples:* Game of Thrones 10 overall despite its widely criticized ending, and Altered Carbon 10 despite the S2 recast. **What the evidence shows:** later seasons often score far below early ones. **Unproven:** whether endings in particular drive your overall scores.

**8. Sequels slip, but only by about half a point.**
Across 17 film franchises, later entries average **0.54 points below** the first (24 comparisons: 15 lower, 7 equal, 2 higher). Examples: Pirates 10 → 9 → 8, Zombieland 9 → 7, Raimi Spider-Man 8 → 7.5 → 7. Even the LOTR sequels came in below Fellowship (12 → 11 → 11).

**9. Remade or generic supernatural horror.**
Poltergeist (2015) 2, Evil Dead (2013) 6, Elm Street 6 and 6, Hokum ~6, The Conjuring 7.7, The Grudge 7.8, 1408 7.8.
Horror built on a premise or rule set does much better: 28 Days Later 9, I Am Legend 9, The Ring 9, The Village 9, Under the Skin 9, The Cabin in the Woods 8.9, Saw 8.7, The Purge 8.7, Final Destination 8.6.
*Hypothesis:* horror works for you when it carries a puzzle, a rule set, or a twist. The Ring (supernatural, but built on investigation and a rule) supports this. The Others 8 and The Sixth Sense 7.9 are mild counterexamples.

### Other dimensions (weaker evidence)

- **Pacing:** films with momentum outscore slow burns (Arrival 8, BR2049 8, Oppenheimer 7.5, The Social Network 7). Early dropouts (Peaky Blinders and The Last Kingdom after about 2 episodes, Room 104 after 5) suggest a **slow first act is a real drop risk on TV**.
- **Visual style:** you enjoy stylized, kinetic films even when critics pan them: Sucker Punch 9, Underworld 9, Sin City 9, 300 8, Constantine 9, Equilibrium 9, Spider-Verse 11.
- **Critics vs. you:** critic consensus is a weak predictor in both directions. Critics ranked these lower than you did: Sucker Punch, Underworld, Constantine, Warm Bodies 9, I Am Number Four 8, Dracula Untold 8.5, Black Adam 8.5. Acclaimed titles that you rated lower: Shawshank 6, Arcane 7, The Good Place 6, Back to the Future 6, Everything Everywhere 8, Arrival 8. **That's the main reason my uncertainty ranges are wide.**
- **Characterization:** your top TV titles are ensembles of charismatic, morally gray people with consistent voices (Ozark, Breaking Bad, Shameless 9.5, Orange Is the New Black 9.8, Arrested Development 9.6, Archer). Characters who are flat, saintly, or mainly there to deliver lessons line up with your low scores (Remember the Titans, Shawshank, The Good Place). This is a hypothesis, not a tested result.

### How much does genre explain? Honestly, not much.

A ridge regression on medium plus about 20 genre tags, scored with leave-one-out, reached **RMSE 1.16 vs. 1.26** for "always predict 8" (MAE 0.84 vs. 0.91). That's a real but small gain. The baseline lands within ±1 point more often (79% vs. 67%) simply because so many titles sit at 8.

**Takeaway:** genre tells you roughly where a title starts. What separates a 9 from an 11 is execution: world-building, coherent rules, wit, and payoff. So every prediction below carries a range of about ±1.

Largest negative misses (actual vs. model): Poltergeist (2015) 2 vs. 7.5, Rogue One 3 vs. 8.0, Westworld later seasons 4 vs. 8.7, Last Crusade 5 vs. 8.0, Demon Slayer 6 vs. 8.9, The Good Place 6 vs. 8.8, South Park 6 vs. 8.5, Arcane 7 vs. 9.4.
Largest positive misses: Hunter x Hunter 13 vs. 8.9, Fellowship 12 vs. 9.7, Westworld early seasons 11 vs. 8.7, Spider-Verse 11 vs. 8.9, Futurama 11, Archer 11, The Martian 10, The Matrix 10, Frieren 10, Ozark 11, John Wick 10.

## 2. Surprising outliers and conflicting ratings

| Conflict | Evidence | Plausible explanations (**hypotheses**) |
|---|---|---|
| **Rogue One 3** (the second-lowest film score), while sci-fi war and ensemble action usually land 8–9 | Star Trek (2009) 7 is the only other mainstream space-opera franchise entry you rated. No other Star Wars titles are rated. | (a) Indifference to the Star Wars franchise; (b) a prequel whose outcome is known, with thin ensemble characters, so nothing pays off; (c) the circumstances of that viewing. **Untested.** Follow-up Q1 and calibration titles 1 and 10 would settle it. |
| **1975–1989 films average 6.64** (n = 7; 71% score 6 or lower) | Back to the Future 6, Ghostbusters 6, Last Crusade 5, Elm Street 6 and 6 | (a) You saw these canonical classics as an adult, after the hype, so there was no nostalgia lift; (b) the dated effects and pacing of 80s family-adventure films. **Counterexamples:** Monty Python 9, Blade Runner Final Cut 8.5, and 1990s films average 8.15. So it isn't simply age; it's the "beloved 80s blockbuster" group. Follow-up Q2. |
| **Parks and Recreation 9.5 vs. The Good Place 6** (same creator) | Arrested Development 9.6, Scrubs 9, The Office 8 | The Good Place's philosophy-lecture premise, frequent resets, and sweetness may not fit you, while Parks is character-driven workplace comedy. This could also connect with the uplift penalty. |
| **South Park 6 vs. American Dad 9.5, Family Guy early ~9, and Rick and Morty 10** | Satire films are high (Idiocracy 10, Don't Look Up 9) | Broad satire built on one premise works for you, while topical, issue-of-the-week shock humor does not. A weaker possibility: crude animation with little continuity. |
| **Arcane 7 vs. Castlevania 9 and Love, Death & Robots 10** | Prestige animation isn't automatically a win | Arcane's slow political and family melodrama, plus League of Legends lore, may weigh more than its action. This connects to the slow-burn penalty. |
| **Demon Slayer 6 vs. My Hero Academia 9.7 and Hunter x Hunter 13** | Grim, gore-forward anime averages 7.25 (AoT 7, Chainsaw Man 7, JJK 8, Tokyo Ghoul 7); other anime averages 8.94 | Demon Slayer's spectacle runs ahead of its plot, with a repetitive villain-of-the-week structure. Your top anime have strategic power systems and long arcs. Mushoku Tensei 7 vs. Slime 9 and SAO early ~10 shows that isekai isn't uniform. Mushoku's protagonist is a likely factor, but that's a guess. |
| **Westworld early seasons 11 → later 4** | The largest season swing in the data | A mystery box that paid off, followed by seasons that lost their rules and coherence. This matches pattern 2 (rules) and pattern 7 (decline). |
| **The Shawshank Redemption 6** (the top-rated film on IMDb) | Forrest Gump 9, The Green Mile 8 | Uplift penalty plus hype. Forrest Gump is a counterexample, perhaps because of its comic tone. |
| **Sucker Punch 9 and Underworld 9 vs. Oppenheimer 7.5** | Style over prestige | Visual energy and genre fun count for more with you than awards credentials. This is consistent with the critic-divergence finding. |

## 3. Medium by medium

| Medium | n | Mean | Median | 10 or higher | Notes |
|---|---|---|---|---|---|
| Live-action film | 255 | 8.03 | 8.0 | 5% | Epics, rule-based sci-fi, genre comedy, competent-assassin action |
| Western animated film | 7 | 7.64 | 7.0 | 14% | Spider-Verse 11 is the exception; family films 6–7.5 |
| Anime film | 2 | 9.0 | 9.0 | 0% | Too few to model |
| Live-action series | 62 | 8.73 | 9.0 | 21% | Crime, high-concept sci-fi, ensemble comedy |
| Western adult animation | 11 | 9.00 | 9.0 | 36% | Highest share of 10s |
| Anime series | 18 | 8.57 | 8.5 | 22% | Very spread out (SD 1.7). Strategic long-arc series score high; gore-forward series score low |

**What generalizes across media:** scale and world-building (LOTR and Dune, GoT and The Witcher, Hunter x Hunter and Frieren). Coherent rules (Inception and The Matrix, Dark and early Westworld, Hunter x Hunter and FMA: Brotherhood). Competence under pressure (John Wick, Ozark and Breaking Bad). Distaste for formulaic or remade product.

**What does not generalize:**

- **Plain comedy** is weak in films (7.26) but strong in TV sitcoms (Arrested Development 9.6, Parks 9.5, Scrubs 9). Long-form character comedy works for you, while one-off studio comedies don't.
- **Grim tone** is fine in crime TV (Breaking Bad, Ozark) but costs points in superhero titles and anime.
- **Thrillers** score higher on TV (9.18 vs. 8.10 for films), and so does **horror** (8.62 vs. 7.93), but that's partly survivorship.
- **Animation:** Western adult animation scores very high, family animation scores low.

## 4. Calibrated recommendation model

**Starting point:** 8.0 for films, about 8.7 for a series you'd keep watching.

**Bonuses (rough):**

- +1.0 to +1.5 for an epic or world-building entry with strong craft, especially a sequel to something you scored 10 or higher
- +0.5 to +1.0 for coherent high-concept rules with momentum
- +0.5 to +1.0 for irreverent wit on a genre chassis
- +0.5 for competent-professional action with a distinctive style
- +0.5 for Western adult animation with continuity

**Penalties:**

- −0.5 for a sequel, on average
- −0.5 to −1.5 for a slow first act (TV drop risk)
- −0.5 to −1.0 for uplift, sports, or family framing
- −1 or more for a remake or generic supernatural horror
- On TV, a range that widens to cover the risk of later seasons declining

**Ranges** are rough 80% intervals. Critic consensus is not used as a signal.

**Why an ideal-sounding premise can still underperform:** your scores track execution, not premise. Examples: Arcane 7, Rogue One 3, The Wheel of Time 7 *(so far)*, Dune: Prophecy 8, Squid Game S2 7. Sequels drop about half a point on average. Slow openings get shows dropped. And a 10-plus needs both a strong world and a payoff, which can't be predicted from a logline.

## 5. Recommendations

Rules applied: no rated titles and no section D titles (section C allowed). Only Netflix, Prime Video, HBO Max, Disney+, and Crunchyroll count; no Hulu-only titles, nothing theatrical-only, no anime. **Availability was checked on JustWatch US on Oct 17, 2026**, and everything below is **included with a subscription**. JustWatch marks Dune: Part Two, Spider-Verse, Project Hail Mary, and Guardians Vol. 3 as also playing in some theaters, but all four are streaming on your services.

### Movies

| # | Title | Where (incl. with sub) | Est. | ~80% range | P(10 or higher) | Why it fits | Why it could underperform |
|---|---|---|---|---|---|---|---|
| 1 | **Dune: Part Two** (2024) | HBO Max | **9.8** | 8.5–11 | ~45% | Direct sequel to a 10, epic scale (your strongest film signal) | Average sequel slip; 2h46m; Villeneuve's slower films (Arrival, BR2049) landed at 8 for you |
| 2 | **Spider-Man: Across the Spider-Verse** (2023) | Disney+, HBO Max | **9.7** | 8.5–11 | ~40% | Sequel to an 11; same style and wit | Ends on a cliffhanger (part 1 of 2); regression from an 11 is likely |
| 3 | **Project Hail Mary** (2026) | Prime Video | **9.4** | 8–10.5 | ~30% | The Martian (10) DNA: problem-solving competence, humor, a sci-fi puzzle | Buddy and sentimental beats; first-contact material (Arrival 8) |
| 4 | **The Hobbit: The Desolation of Smaug** (2013) | HBO Max | **9.0** | 8–10 | ~10% | Sequel to a 10, Middle-earth scale | Sequel slip; heavier CGI and padding |
| 5 | **Memento** (2000) *(section C)* | Netflix, Prime Video | **8.8** | 7.5–10 | ~10% | Nolan rule-based structure (Inception 10, The Prestige 9) | Small and dialogue-driven; Oppenheimer 7.5 shows Nolan isn't automatic |
| 6 | **Guardians of the Galaxy Vol. 3** (2023) | Disney+ | **8.8** | 8–9.8 | ~5% | Guardians 9.5; irreverent superhero (about 9.3 avg) | Heavier emotional arc; Vol. 2 is also unrated, so watch it first (I didn't check Vol. 2's availability) |
| 7 | **Snatch** (2000) *(section C)* | Prime Video | **8.7** | 7.5–9.5 | ~5% | Ensemble crime comedy like Bullet Train 9.5 and Pulp Fiction 9 | Thick accents; a style from its era |
| 8 | **Extraction** (2020) | Netflix | **8.5** | 7.5–9.3 | ~2% | Competent-operator action (John Wick 10, Kate 9) | Generic Netflix action has a floor around 7–8 (The Gray Man 8, 6 Underground 7) |
| 9 | **Deadpool & Wolverine** (2024) | Disney+ | **8.5** | 7.5–9.3 | ~2% | Deadpool 9 and 9 | Cameo- and fan-service-heavy multiverse plot |
| 10 | **The Batman** (2022) | HBO Max | **8.4** | 7.5–9.5 | ~2% | Nolan Batman 9 and 9 | Slow three-hour noir; grounded and serious (about 8.2 avg) |

### Series

| # | Title | Where (incl. with sub) | Est. | ~80% range | P(10 or higher) | Why it fits | Why it could underperform |
|---|---|---|---|---|---|---|---|
| 1 | **Invincible** (4 seasons) | Prime Video | **9.6** | 8.5–11 | ~35% | The Boys 10 plus Western adult animation (36% at 10 or higher) plus MHA-style progression (9.7) | Season decline risk (S3 was widely seen as weaker); teen drama early in S1 |
| 2 | **The Expanse** (6 seasons, complete) | Prime Video | **9.3** | 8–10.5 | ~25% | Rule-consistent hard sci-fi; Altered Carbon 10, Dark 10 | **Slow S1 opening**, a real drop risk; compressed 6-episode final season |
| 3 | **Pantheon** (2 seasons, complete) | Netflix | **9.2** | 7.5–10.5 | ~25% | Mind-upload sci-fi like Black Mirror 10, Altered Carbon 10, Mr. Robot 9.5 | Plain animation style; S2 compresses huge time jumps |
| 4 | **Peacemaker** (2 seasons) | HBO Max | **9.0** | 8–10 | ~10% | The Suicide Squad 9 and Guardians 9.5 (Gunn); irreverent superhero | Crude humor can tip toward South Park (6) territory; S2 reception less unanimous than S1 |
| 5 | **Blue Eye Samurai** | Netflix | **9.0** | 8–10 | ~10% | Castlevania 9, Kill Bill 9, Shōgun 9 | Prestige animation can land like Arcane (7); slower revenge drama |
| 6 | **Barry** (4 seasons, complete) | HBO Max | **8.6** | 7.5–10 | ~8% | Hitman dark comedy like Ozark 11, Breaking Bad 9.5, Dexter 9.5 | Gets darker and more arty in S3–4, a decline risk |
| 7 | **Harley Quinn** (5 seasons) | HBO Max | **8.6** | 7.5–9.5 | ~4% | Archer-style adult animated action comedy | Shock humor; could land like Solar Opposites (8) |
| 8 | **The Haunting of Hill House** *(section C)* | Netflix | **8.6** | 7.5–9.5 | ~4% | Flanagan: The Fall of the House of Usher 8.5, Bates Motel 9 | More family-trauma drama than puzzle |
| 9 | **1899** *(section C)* | Netflix | **8.5** | 7–10 | ~10% | From the creators of Dark (10) | **Cancelled after one season with an unresolved cliffhanger**, a hard ceiling given your sensitivity to payoffs and seasons |
| 10 | **Hannibal** *(section C)* | Netflix, Prime Video | **8.5** | 7–9.8 | ~9% | Dexter 9.5, Bates Motel 9 | S3 becomes surreal and slow |

**Verified alternates (all included with a subscription):** Gen V (Prime Video), Castlevania: Nocturne (Netflix), Primal and Scavengers Reign (HBO Max), Mindhunter, Narcos, and The Gentlemen series (Netflix), The Penguin and Station Eleven (HBO Max), Mickey 17 and Sicario *(C)* (HBO Max), Nightcrawler *(C)* and Extraction 2 (Netflix), Oblivion *(C)* and Coherence (Prime Video), Andor (Disney+). Andor is a deliberately risky test given Rogue One 3.

**Considered but not available on your services (checked on JustWatch Oct 17):**

- Rent or buy only: Mad Max: Fury Road *(C)*, Tenet, Prisoners *(C)*, Children of Men *(C)*, The Nice Guys *(C)*.
- Peacock: The World's End, Train to Busan, Nobody.
- Channel add-ons or free ad-supported services only: Predestination, Source Code *(C)*, Limitless *(C)*, Kiss Kiss Bang Bang *(C)*.
- Hulu only: Prison Break *(C)*.

### The 3 strongest contenders for beating your favorites

Your favorites sit at 11–13: Hunter x Hunter 13, Fellowship 12, the two LOTR sequels, Archer, Futurama, Ozark, early Westworld, and Spider-Verse at 11.

1. **Spider-Man: Across the Spider-Verse** (Disney+ / HBO Max), estimate **9.7** (8.5–11). It's the only candidate that's a direct sequel to an 11, with the same craft team.
2. **Dune: Part Two** (HBO Max), estimate **9.8** (8.5–11). It's the closest match to your LOTR-tier epic signal.
3. **Invincible** (Prime Video), estimate **9.6** (8.5–11). It combines three of your strongest signals: irreverent superheroes, Western adult animation, and long-arc power progression.

**Caveat:** my rough odds that any one of these reaches **11 or higher are about 8–12% each**. The odds of beating Fellowship (12) or Hunter x Hunter (13) are low single digits. They're the best bets, not likely new all-time favorites.

## 6. Ten high-information titles to rate next

None of these has a numeric score from you. Rate them from memory if you've seen them, and score TV seasons separately.

| # | Title | Where (verified) | What it tests |
|---|---|---|---|
| 1 | The Empire Strikes Back (1980) | Disney+ | Is Rogue One 3 about Star Wars or that one film? Also tests the 80s-classic penalty |
| 2 | Die Hard (1988) | Prime Video | 80s classic vs. your competent-operator action preference |
| 3 | Aliens (1986) | Netflix | 80s classic plus sci-fi horror (Prometheus 9) |
| 4 | The Silence of the Lambs (1991) | Prime Video | Prestige thriller vs. Se7en 8.5 and Dexter 9.5; awards-classic penalty |
| 5 | Harry Potter and the Sorcerer's Stone (2001) | HBO Max | World-building fantasy pitched at families (LOTR 12 vs. Narnia 7.5) |
| 6 | Avatar (2009) | Disney+ | Visual spectacle vs. thin writing (Sucker Punch 9 vs. Warcraft 7.5) |
| 7 | The Simpsons (classic seasons vs. later seasons) | Disney+ | Animated comedy split (Futurama 11 vs. South Park 6), with seasons scored separately |
| 8 | Friends | HBO Max | Hang-out sitcom vs. Arrested Development 9.6 and The Office 8 |
| 9 | Heroes (S1 vs. later seasons) | Netflix | Superhero mystery box plus the size of your season-decline penalty |
| 10 | The Mandalorian | Disney+ | Star Wars on TV, a second probe of the Rogue One question |

## 7. Follow-up questions (3)

1. **Rogue One (3):** was it Star Wars in general, or something specific to that film, such as the characters, the bleak ending, or knowing how it ends?
2. **Low-rated classics** (Back to the Future, Ghostbusters, Last Crusade, Shawshank): did you first watch them as an adult, or recently? That decides whether I apply a "canonical classic" penalty.
3. **Slow starts:** if a show is slow for its first 2–3 episodes but has a strong reputation (The Expanse, for example), will you push through, or should I treat a slow opening as a likely drop?

## Appendix A: Limitations and what I couldn't verify

- Genre tags and the "irreverent vs. grounded superhero" and "concept vs. supernatural horror" splits are my own buckets. The small groups (sports n = 5, family n = 7, satire n = 5, pre-1990 films n = 7) are suggestive, not conclusive.
- The P(10 or higher) figures assume a normal distribution over my ranges. They're for calibration only.
- I did **not** verify Guardians Vol. 2's availability or the episode details of Blue Eye Samurai's newer seasons. Availability changes often, and JustWatch snapshots were taken on Oct 17, 2026.
- The export notes that some older scores may be missing.

## Appendix B: Key tables (from `analysis.py`)

**By tag** (all media; tags with n of 5 or more): epic 10.0 (n 9) · satire 9.1 (5) · shonen 8.92 (10) · adventure 8.91 (11) · fantasy 8.67 (46) · crime 8.67 (25) · assassin 8.61 (10) · history 8.58 (12) · spy 8.5 (7) · mystery 8.49 (27) · spoof 8.44 (9) · superhero 8.41 (38) · thriller 8.40 (40) · drama 8.36 (48) · action 8.33 (142) · sci-fi 8.23 (121) · comedy 8.16 (101) · horror 8.09 (56) · romance 7.72 (6) · family 7.07 (7) · sports 6.5 (5).

**Films vs. series, same tag:**

| Tag | Films | Series |
|---|---|---|
| Comedy | 7.87 | 8.96 |
| Thriller | 8.10 | 9.18 |
| Horror | 7.93 | 8.62 |
| Sci-fi | 8.06 | 8.81 |
| Drama | 8.01 | 8.76 |
| Crime | 8.46 | 8.87 |
| Fantasy | 8.62 | 8.74 |
| Superhero | 8.39 | 8.47 |
| Mystery | 8.50 | 8.47 |

**Live-action films by release era** (Total Recall excluded):

| Era | Mean | n |
|---|---|---|
| 1975–89 | 6.64 | 7 |
| 1990s | 8.15 | 32 |
| 2000s | 8.23 | 96 |
| 2010s | 7.92 | 94 |
| 2020s | 7.96 | 25 |

**Film franchises (release order):** LOTR 12 → 11 → 11 · Pirates 10 → 9 → 8 · Rush Hour 9 → 8 → 8 · Raimi Spider-Man 8 → 7.5 → 7 · Zombieland 9 → 7 · Enola Holmes 8 → 7.5 · Kingsman 8 → 8 · Deadpool 9 → 9 · Kill Bill 9 → 9 · 28 Days 9 → 8.4 · Apes 9 → 8 · Riddick 7 → 8 → 8 · Elm Street 6 → 6 · Avengers 9 → 9 · Austin Powers 8.5 → 8.5 → 8.5 · Blade Runner 8.5 → 8 · Cloverfield 8.2 → 7.5 → 7.
