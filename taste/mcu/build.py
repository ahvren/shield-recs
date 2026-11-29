from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.formatting.rule import FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation

D="Disney+"
W,L,U,C="Watched","Likely watched","Unwatched","Confirm"
S2="Sheet2 TRUE"; S1Y="Sheet1 checked"; S1N="Sheet1 unchecked"
rows=[
("Eyes of Wakanda","Series","S1","2025-08-01","1260 BC–1896 · Phase Six",U,"Not in old tracker (released after it)",D,"Optional – animated anthology set in ancient Wakanda; watch any time"),
("Captain America: The First Avenger","Film","","2011-07-22","1943–45 · Phase One",C,f"{S2}; {S1Y}; no rating",D,""),
("Marvel One-Shot: Agent Carter","Special","","2013-09-03","1946 · Phase Two",L,f"{S1Y}; not listed in Sheet2",D+" (One-Shots)","Optional – short film"),
("Agent Carter","Series","S1","2015-01-06","1946 · Marvel Television (ABC)",L,f"{S2}; {S1Y}",D,"Side – ABC series, loosely connected"),
("Agent Carter","Series","S2","2016-01-19","1947 · Marvel Television (ABC)",L,f"{S2}; {S1Y}",D,"Side – ABC series, loosely connected"),
("Captain Marvel","Film","","2019-03-08","1995 · Phase Three",C,f"{S2}; {S1Y}; no rating",D,""),
("Iron Man","Film","","2008-05-02","2010 · Phase One",W,f"Rated 9; {S2}; {S1Y}",D,""),
("Iron Man 2","Film","","2010-05-07","2011 · Phase One",C,f"{S2}; {S1Y}; no rating",D,""),
("The Incredible Hulk","Film","","2008-06-13","2011 · Phase One",C,f"{S2}; {S1Y}; no rating",D,""),
("Marvel One-Shot: A Funny Thing Happened on the Way to Thor's Hammer","Special","","2011-10-25","2011 · Phase One",L,f"{S1Y}; not listed in Sheet2",D+" (One-Shots)","Optional – short film"),
("Thor","Film","","2011-05-06","2011 · Phase One",C,f"{S2}; {S1Y}; no rating",D,""),
("Marvel One-Shot: The Consultant","Special","","2011-09-13","2011 · Phase One",L,f"{S1Y}; not listed in Sheet2",D+" (One-Shots)","Optional – short film"),
("The Avengers","Film","","2012-05-04","2012 · Phase One",C,f"{S2}; {S1Y}; no rating",D,""),
("Marvel One-Shot: Item 47","Special","","2012-09-25","2012 · Phase One",L,f"{S1Y}; not listed in Sheet2",D+" (One-Shots)","Optional – short film"),
("Thor: The Dark World","Film","","2013-11-08","2013 · Phase Two",C,f"{S2}; {S1N} (conflict); no rating",D,""),
("Iron Man 3","Film","","2013-05-03","2013 · Phase Two",W,f"User confirmed (Oct 17, 2026); not in Sheet2; {S1N}",D,""),
("Marvel One-Shot: All Hail the King","Special","","2014-02-04","2014 · Phase Two",U,f"{S1N}; not in Sheet2",D+" (One-Shots)","Optional – short film (Iron Man 3 follow-up)"),
("Agents of S.H.I.E.L.D.","Series","S1 E1–7","2013-09-24","2013 · Marvel Television (ABC)",C,f"{S2}; {S1N} (conflict)",D,"Side – ABC series, not in Marvel's Disney+ timeline"),
("Agents of S.H.I.E.L.D.","Series","S1 E8–16","2013-09-24","2013–14 · Marvel Television (ABC)",U,"Sheet2 FALSE; "+S1N,D,"Side – watch after The Dark World"),
("Captain America: The Winter Soldier","Film","","2014-04-04","2014 · Phase Two",W,f"Rated 8; {S2}",D,""),
("Agents of S.H.I.E.L.D.","Series","S1 E17–22","2013-09-24","2014 · Marvel Television (ABC)",U,"Sheet2 FALSE",D,"Side – HYDRA fallout from The Winter Soldier"),
("Guardians of the Galaxy","Film","","2014-08-01","2014 · Phase Two",W,f"Rated 9.5 (assumed Vol. 1); {S2}",D,""),
("Guardians of the Galaxy Vol. 2","Film","","2017-05-05","2014 · Phase Three",C,f"{S2}; {S1N} (conflict); 9.5 rating may be franchise-wide",D,""),
("I Am Groot","Series","S1","2022-08-10","2014 · Phase Four (shorts)",U,"Not in old tracker",D,"Optional – 5 animated shorts"),
("I Am Groot","Series","S2","2023-09-06","2014 · Phase Five (shorts)",U,"Not in old tracker",D,"Optional – 5 animated shorts"),
("Agents of S.H.I.E.L.D.","Series","S2 E1–19","2014-09-23","2014–15 · Marvel Television (ABC)",U,"Sheet2 FALSE",D,"Side"),
("Daredevil","Series","S1","2015-04-10","2015 · Marvel Television (Netflix)",W,f"Rated 7.5 (show); {S2}",D,""),
("Jessica Jones","Series","S1","2015-11-20","2015 · Marvel Television (Netflix)",W,f"Rated 8 (show); {S2}",D,""),
("Avengers: Age of Ultron","Film","","2015-05-01","2015 · Phase Two",C,f"{S2}; {S1N} (conflict); no rating",D,""),
("Agents of S.H.I.E.L.D.","Series","S2 E20–22","2014-09-23","2015 · Marvel Television (ABC)",U,"Sheet2 FALSE",D,"Side – Age of Ultron fallout"),
("Ant-Man","Film","","2015-07-17","2015 · Phase Two",C,f"{S2}; {S1N} (conflict); no rating",D,""),
("Daredevil","Series","S2","2016-03-18","2015 · Marvel Television (Netflix)",L,f"{S2}; show rated 7.5; {S1N}",D,""),
("Luke Cage","Series","S1","2016-09-30","2015 · Marvel Television (Netflix)",C,f"{S2} only; no rating; {S1N}",D,""),
("Agents of S.H.I.E.L.D.","Series","S3 E1–19","2015-09-29","2015–16 · Marvel Television (ABC)",U,"Sheet2 FALSE",D,"Side"),
("Iron Fist","Series","S1","2017-03-17","2016 · Marvel Television (Netflix)",C,f"{S2} only; no rating",D,""),
("The Defenders","Series","S1","2017-08-18","2016 · Marvel Television (Netflix)",C,f"{S2} only; no rating",D,""),
("Captain America: Civil War","Film","","2016-05-06","2016 · Phase Three",C,f"{S2}; {S1N} (conflict); no rating",D,""),
("Agents of S.H.I.E.L.D.","Series","S3 E20–22","2015-09-29","2016 · Marvel Television (ABC)",U,"Sheet2 FALSE",D,"Side"),
("Your Friendly Neighborhood Spider-Man","Series","S1","2025-01-29","2016 (alt. universe) · Phase Five",U,"Not in old tracker",D,"Optional – animated, separate universe (Earth-86445)"),
("Black Widow","Film","","2021-07-09","2016 · Phase Four",C,f"{S2} only; no rating",D,""),
("Black Panther","Film","","2018-02-16","2016 · Phase Three",W,f"Rated 8; {S2}",D,""),
("Spider-Man: Homecoming","Film","","2017-07-07","2016 · Phase Three",C,f"{S2}; {S1N} (conflict); no rating",D+" (left Netflix Oct 1, 2026)",""),
("The Punisher","Series","S1","2017-11-17","2016 · Marvel Television (Netflix)",W,f"Rated 7 (show); {S2}",D,""),
("Doctor Strange","Film","","2016-11-04","2016–17 · Phase Three",C,f"{S2}; {S1N} (conflict); no rating",D,""),
("Agents of S.H.I.E.L.D.","Series","S4","2016-09-20","2016–17 · Marvel Television (ABC)",U,"Sheet2 FALSE",D,"Side"),
("Inhumans","Series","S1","2017-09-29","2017 · Marvel Television (ABC)",U,"Listed in Sheet1 legend only",D,"Side / Skip? – widely panned (61% RT)"),
("Jessica Jones","Series","S2","2018-03-08","2017 · Marvel Television (Netflix)",L,f"{S2}; show rated 8",D,""),
("Luke Cage","Series","S2","2018-06-22","2017 · Marvel Television (Netflix)",C,f"{S2} only; no rating",D,""),
("Iron Fist","Series","S2","2018-09-07","2017 · Marvel Television (Netflix)",C,f"{S2} only; no rating",D,""),
("Daredevil","Series","S3","2018-10-19","2017 · Marvel Television (Netflix)",L,f"{S2}; show rated 7.5",D,""),
("Runaways","Series","S1–S3","2017-11-21","2017–19 · Marvel Television (Hulu)",U,"Listed in Sheet1 legend only","Not on your services (free w/ ads on Tubi; or buy)","Side – loosely connected, not in Marvel's timeline"),
("Cloak & Dagger","Series","S1–S2","2018-06-07","2018–19 · Marvel Television (Freeform)",U,"Listed in Sheet1 legend only","Buy only (Amazon/Apple/Fandango)","Side – loosely connected, not in Marvel's timeline"),
("Thor: Ragnarok","Film","","2017-11-03","2017 · Phase Three",W,f"Rated 8; {S2}",D,""),
("The Punisher","Series","S2","2019-01-18","2018 · Marvel Television (Netflix)",L,f"{S2}; show rated 7",D,""),
("Jessica Jones","Series","S3","2019-06-14","2018 · Marvel Television (Netflix)",L,f"{S2}; show rated 8",D,""),
("Agents of S.H.I.E.L.D.","Series","S5 E1–18","2017-12-01","2018 · Marvel Television (ABC)",U,"Sheet2 FALSE",D,"Side"),
("Ant-Man and the Wasp","Film","","2018-07-06","2018 · Phase Three",C,f"{S2}; {S1N} (conflict); no rating",D,""),
("Avengers: Infinity War","Film","","2018-04-27","2018 · Phase Three",W,f"Rated 9; {S2}",D,""),
("Agents of S.H.I.E.L.D.","Series","S5 E19–22","2017-12-01","2018 · Marvel Television (ABC)",U,"Sheet2 FALSE",D,"Side – Infinity War tie-in"),
("Avengers: Endgame","Film","","2019-04-26","2018/2023 · Phase Three",W,f"Rated 9; {S2}",D,"(Endgame Encore re-release with Doomsday prologue is in theaters now – optional)"),
("Agents of S.H.I.E.L.D.","Series","S6","2019-05-10","2019 · Marvel Television (ABC)",U,"Sheet2 FALSE",D,"Side – ignores the Blip"),
("Agents of S.H.I.E.L.D.","Series","S7","2020-05-27","Time travel · Marvel Television (ABC)",U,"Sheet2 FALSE",D,"Side – series finale"),
("Helstrom","Series","S1","2020-10-16","No fixed placement · Marvel Television (Hulu)",U,"Not in old tracker","Hulu (your Hulu app is broken)","Side – loosely connected, not in Marvel's timeline"),
("Loki","Series","S1","2021-06-09","Outside time · Phase Four",U,"Sheet2 FALSE",D,""),
("What If…?","Series","S1","2021-08-11","Multiverse · Phase Four",U,"Sheet2 FALSE",D,"Animated anthology; sets up Marvel Zombies and later seasons"),
("Marvel Zombies","Series","S1","2025-09-24","2023 (alt. universe) · Phase Six",U,"Not in old tracker",D,"Optional – alt-universe What If spin-off, TV-MA"),
("WandaVision","Series","S1","2021-01-15","2023 · Phase Four",U,"Sheet2 FALSE",D,"Needed before Multiverse of Madness and Agatha"),
("Shang-Chi and the Legend of the Ten Rings","Film","","2021-09-03","2024 · Phase Four",U,"Sheet2 FALSE",D,""),
("The Falcon and the Winter Soldier","Series","S1","2021-03-19","2024 · Phase Four",U,"Sheet2 FALSE",D,""),
("Spider-Man: Far From Home","Film","","2019-07-02","2024 · Phase Three",C,f"{S2}; {S1N} (conflict); no rating",D,""),
("Eternals","Film","","2021-11-05","2024 · Phase Four",U,"Sheet2 FALSE",D,"Skip? – 48% RT; slow and contemplative"),
("Spider-Man: No Way Home","Film","","2021-12-17","2024 · Phase Four",U,"User confirmed NOT seen (Oct 17, 2026)",D,""),
("Doctor Strange in the Multiverse of Madness","Film","","2022-05-06","2024 · Phase Four",U,"User confirmed NOT seen (Oct 17, 2026)",D,"Watch WandaVision first"),
("Hawkeye","Series","S1","2021-11-24","2024 · Phase Four",U,"Sheet2 FALSE",D,""),
("Moon Knight","Series","S1","2022-03-30","2025 · Phase Four",U,"Sheet2 FALSE",D,""),
("Black Panther: Wakanda Forever","Film","","2022-11-11","2025 · Phase Four",U,"Sheet2 FALSE",D,""),
("Echo","Series","S1","2024-01-09","2025 · Phase Five",U,"Sheet2 FALSE",D,"Leads into Daredevil: Born Again"),
("She-Hulk: Attorney at Law","Series","S1","2022-08-18","2025 · Phase Four",U,"Sheet2 FALSE",D,""),
("Ms. Marvel","Series","S1","2022-06-08","2025 · Phase Four",U,"Sheet2 FALSE",D,"Leads into The Marvels"),
("Thor: Love and Thunder","Film","","2022-07-08","2025 · Phase Four",U,"Sheet2 FALSE",D,"Mixed reviews (64% RT)"),
("Ironheart","Series","S1","2025-06-24","2025 · Phase Five",U,"Sheet2 FALSE",D,""),
("Werewolf by Night","Special","","2022-10-07","Unplaced · Phase Four",U,"Sheet2 FALSE",D,"Optional – standalone horror special"),
("The Guardians of the Galaxy Holiday Special","Special","","2022-11-25","2025 · Phase Four",U,"Sheet2 FALSE",D,"Optional – short bridge to GotG Vol. 3"),
("Ant-Man and the Wasp: Quantumania","Film","","2023-02-17","2026 · Phase Five",U,"Sheet2 FALSE",D,"Skip? – 46% RT"),
("Guardians of the Galaxy Vol. 3","Film","","2023-05-05","2026 · Phase Five",C,f"{S2} only (out of order vs. rest of sheet); no rating",D,""),
("Secret Invasion","Series","S1","2023-06-21","2026 · Phase Five",U,"Sheet2 FALSE",D,"Skip? – widely panned"),
("The Marvels","Film","","2023-11-10","2026 · Phase Five",U,"Sheet2 FALSE",D,"Mixed reviews (63% RT)"),
("Loki","Series","S2","2023-10-05","Outside time · Phase Five",U,"Sheet2 FALSE",D,""),
("What If…?","Series","S2","2023-12-22","Multiverse · Phase Five",U,"Sheet2 FALSE",D,"Optional – animated anthology"),
("Deadpool & Wolverine","Film","","2024-07-26","2024 (Earth-10005) · Phase Five",U,"Sheet2 FALSE (Deadpool 1/2 ratings are Fox films, not MCU)",D,""),
("Agatha All Along","Series","S1","2024-09-18","2026 · Phase Five",U,"Sheet2 FALSE (listed as 'Agatha: Coven of Chaos')",D,""),
("What If…?","Series","S3","2024-12-22","Multiverse · Phase Five",U,"Sheet2 FALSE",D,"Optional – animated anthology"),
("Daredevil: Born Again","Series","S1","2025-03-04","2026–27 · Phase Five",U,"Sheet2 FALSE",D,""),
("Captain America: Brave New World","Film","","2025-02-14","2027 · Phase Five",U,"Sheet2 FALSE",D,"Skip? – 46% RT, but sets up Thunderbolts* (read a recap if skipped)"),
("Thunderbolts*","Film","","2025-05-02","2027 · Phase Five",U,"Sheet2 FALSE",D,""),
("The Fantastic Four: First Steps","Film","","2025-07-25","1964 (Earth-828) · Phase Six",U,"Not in old tracker",D,"Separate universe; sets up Avengers: Doomsday"),
("Wonder Man","Series","S1","2026-01-27","2025–27 · Phase Six",U,"Not in old tracker",D,"Standalone comedy; canceled after one season"),
("Daredevil: Born Again","Series","S2","2026-03-24","2027 · Phase Six",U,"Not in old tracker",D,""),
("The Punisher: One Last Kill","Special","","2026-05-12","2027 · Phase Six",U,"Not in old tracker",D,""),
("Spider-Man: Brand New Day","Film","","2026-07-31","2028 · Phase Six",U,"Not in old tracker","Rent/buy only (Amazon, Apple, Fandango at Home); Netflix expected late Nov 2026–early 2027",""),
("VisionQuest","Series","S1","2026-10-13","2028 · Phase Six",U,"Not in old tracker",D+" (airing: eps 1–2 out; 3–4 Oct 20; finale Nov 10)",""),
]
upcoming=[
("Avengers: Doomsday","Film","","2026-12-18","Phase Six","Theaters first"),
("Your Friendly Neighborhood Spider-Man","Series","S2","2027-01-13","Phase Six","Disney+"),
("Daredevil: Born Again","Series","S3","2027-03 (month)","Phase Six","Disney+"),
("Marvel Zombies: The Winter Soldier","Special","","2027-10 (month)","Phase Six","Disney+"),
("Avengers: Secret Wars","Film","","2027-12-17","Phase Six","Theaters first"),
("Untitled X-Men film","Film","","2028-05-05","Phase Seven","Theaters first"),
("Ghost Rider","Film","","2028-07-28","Phase Seven","Theaters first"),
("Black Panther III","Film","","2028-12-15","Phase Seven","Theaters first"),
("Your Friendly Neighborhood Spider-Man","Series","S3","2028 (TBA)","Phase Seven","Disney+"),
("Zodiac","Series","S1","2028 (TBA)","Phase Seven","Disney+"),
("Marvel Zombies: The Fist of Khonshu","Special","","2028-10 (month)","Phase Seven","Disney+"),
("Marvel Zombies: The Last Guardian","Special","","2029-10 (month)","Phase Seven","Disney+"),
]
wb=Workbook(); ws=wb.active; ws.title="Tracker"
hdr=["#","Title","Type","Season","Release date","Timeline era/phase","Status","Confidence/Evidence","Where to stream (US)","Optional/Skip note","Watched?"]
first=5; last=first+len(rows)-1
ws["A1"]="MCU Chronological Watch Tracker (2026) — Marvel official in-story timeline order (Marvel.com, June 2026) + side shows; streaming per JustWatch US, Oct 17, 2026"
ws["A1"].font=Font(bold=True,size=13)
ws["A2"]="NEXT UP ▶"; ws["A2"].font=Font(bold=True,color="FFFFFF"); ws["A2"].fill=PatternFill("solid",fgColor="1F4E79")
rng=lambda c:f"{c}{first}:{c}{last}"
ws["B2"]=(f'=IFERROR("#"&INDEX({rng("A")},MATCH(1,INDEX(({rng("G")}="Unwatched")*({rng("K")}<>TRUE)'
          f'*(LEFT({rng("J")},8)<>"Optional")*(LEFT({rng("J")},4)<>"Side"),0),0))&"  "&INDEX({rng("B")},MATCH(1,INDEX(({rng("G")}="Unwatched")*({rng("K")}<>TRUE)'
          f'*(LEFT({rng("J")},8)<>"Optional")*(LEFT({rng("J")},4)<>"Side"),0),0))&" "&INDEX({rng("D")},MATCH(1,INDEX(({rng("G")}="Unwatched")*({rng("K")}<>TRUE)'
          f'*(LEFT({rng("J")},8)<>"Optional")*(LEFT({rng("J")},4)<>"Side"),0),0)),"All caught up")')
ws["B2"].font=Font(bold=True,size=12,color="1F4E79")
ws["H2"]="First row with Status = Unwatched, Watched? unticked, and not Optional/Side. Tick Watched? to advance."
ws["A3"]="Counts:"; ws["A3"].font=Font(bold=True)
for i,(lab) in enumerate([W,L,C,U]):
    col=["B","C","D","E"][i]
    ws[f"{col}3"]=f'="{lab}: "&COUNTIF({rng("G")},"{lab}")'
for i,h in enumerate(hdr,1):
    c=ws.cell(row=4,column=i,value=h); c.font=Font(bold=True,color="FFFFFF"); c.fill=PatternFill("solid",fgColor="404040")
for n,r in enumerate(rows,1):
    t,ty,se,dt,era,st,ev,strm,note=r
    rr=first+n-1
    vals=[n,t,ty,se,dt,era,st,ev,strm,note,st in (W,L)]
    for i,v in enumerate(vals,1): ws.cell(row=rr,column=i,value=v)
ws.freeze_panes="C5"
ws.auto_filter.ref=f"A4:K{last}"
fills={W:"B7E1A1",L:"DFF0D8",C:"FFE599",U:"F4CCCC"}
for k,v in fills.items():
    ws.conditional_formatting.add(f"A{first}:K{last}",FormulaRule(formula=[f'$G{first}="{k}"'],fill=PatternFill("solid",start_color=v,end_color=v)))
dv=DataValidation(type="list",formula1='"Watched,Likely watched,Unwatched,Confirm"',allow_blank=True); ws.add_data_validation(dv); dv.add(rng("G"))
cb=DataValidation(type="list",formula1='"TRUE,FALSE"',allow_blank=True); ws.add_data_validation(cb); cb.add(rng("K"))
u0=last+3
ws.cell(row=u0,column=1,value="ANNOUNCED — NOT YET RELEASED (as of Oct 17, 2026)").font=Font(bold=True,size=12)
for i,h in enumerate(["#","Title","Type","Season","Expected date","Phase","Where (expected)"],1):
    c=ws.cell(row=u0+1,column=i,value=h); c.font=Font(bold=True,color="FFFFFF"); c.fill=PatternFill("solid",fgColor="7F7F7F")
for n,r in enumerate(upcoming,1):
    vals=[f"U{n}",*r[:5],r[5]]
    vals=[f"U{n}",r[0],r[1],r[2],r[3],r[4],r[5]]
    for i,v in enumerate(vals,1): ws.cell(row=u0+1+n,column=i,value=v)
ws.cell(row=u0+2+len(upcoming),column=1,value="Excluded: Marvel Studios Legends/Assembled (recap/docs), Team Thor shorts, WHiH/Slingshot web series, Sony Spider-Man Universe and Fox X-Men films (not MCU).")
widths=[5,48,9,10,13,34,15,52,44,52,10]
for i,w in enumerate(widths): ws.column_dimensions[chr(65+i)].width=w
for row in ws.iter_rows(min_row=first,max_row=last):
    for c in row: c.alignment=Alignment(vertical="top",wrap_text=c.column in (8,9,10))
wb.save("/workspace/mcu/MCU Chronological Watch Tracker (2026).xlsx")
from collections import Counter
print(len(rows),Counter(r[5] for r in rows))
for n,r in enumerate(rows,1):
    if r[5]==C: print(n,r[0],r[2])
for n,r in enumerate(rows,1):
    if r[5]==U and not r[8].startswith(("Optional","Side")): print("NEXT",n,r[0],r[2]); break
