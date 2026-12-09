import json,re
D={}
def P(s,short,body,f,sp): D[s]={"short":short,"body":body,"features":f,"specs":sp}
fits={"HQ-JON":"HQ-JON","Stihl 30/2":"Stihl 30/2","Stihl 40/2":"Stihl 40/2","OE-PRC":"OE-PRC","ALPINA-CASTOR":"Alpina-Castor"}
heads={"T.DB.10":("UFO Jet Fix easy-load trimmer head","Pre-cut line pieces slot into the head in seconds, with no spool to wind."),
       "T.OB.91":("Teco trimmer head","A simple, durable bump-free head at an entry price."),
       "T.OB.90":("Easy trimmer head Eco","Quick line reloading without opening the head, in an economical version."),
       "T.OB.70":("Easy trimmer head","Reload line through the head without taking it apart, for less downtime.")}
names={"T.DB.108":("2","HQ-JON"),"T.DB.107":("2","Stihl 30/2"),"T.DB.106":("2","Stihl 40/2"),"T.DB.105":("2","OE-PRC"),"T.DB.100":("4","OE-PRC"),"T.DB.104":("4","HQ-JON"),"T.DB.103":("4","Stihl 30/2"),"T.DB.101":("4","Stihl 40/2"),
 "T.OB.914":"HQ-JON","T.OB.913":"Stihl 30/2","T.OB.912":"Stihl 40/2","T.OB.911":"ALPINA-CASTOR","T.OB.910":"OE-PRC","T.OB.905":"HQ-JON","T.OB.904":"Stihl 30/2","T.OB.903":"Stihl 40/2","T.OB.902":"ALPINA-CASTOR","T.OB.901":"OE-PRC",
 "T.OB.705":"HQ-JON","T.OB.704":"Stihl 30/2","T.OB.703":"Stihl 40/2","T.OB.702":"ALPINA-CASTOR","T.OB.701":"OE-PRC"}
for s,v in names.items():
    hn,txt=heads[s[:7]]
    if isinstance(v,tuple): n,fit=v; hn=f"UFO {n}-line Jet Fix easy-load trimmer head"
    else: fit=v
    P(s,f"{hn.capitalize() if hn[0].islower() else hn} for brush cutters, {fits[fit]} thread fit.",[f"{txt} This version has the {fits[fit]} thread fitting; check your brush cutter's shaft thread before ordering."],[f"{fits[fit]} fit","Quick line change"],[["Fitting",fits[fit]],["Type",hn]])
for s,fit in [("UFO4U","universal (Chinese-made, Kawasaki, Mitsubishi, Oleo-Mac and similar)"),("UFO4USS","Stihl backpack brush cutters (FR 410 C, FR 450, FR 460, FR 480)"),("UFO4USY","Stihl side-mount brush cutters (FS 450, FS 460)")]:
    P(s,f"UFO 4 easy-fit four-line trimmer head for {fit.split(' (')[0]}.",[f"Line pieces clip in and out individually, so changing line in the field takes seconds. Fits {fit}."],["4 lines","Clip-in line pieces"],[["Fits",fit]])
for s,fit in [("TOB201","universal-thread brush cutters (Chinese-made, Oleo-Mac and similar)"),("TOB205","Husqvarna brush cutters of 42 cc and above")]:
    P(s,f"Professional bearing trimmer head with Tap & Go line feed, for {fit.split(' (')[0]}. Takes 2.7–3.5 mm line.",[f"A ball bearing lets the head spin freely over the ground, and tapping it releases fresh line. The large spool holds 2.7–3.5 mm line for long work on grass and dense weeds. Suits 42–50 cc engines."],["Bearing hub","Tap & Go feed","2.7–3.5 mm line","42–50 cc engines"],[["Line feed","Tap & Go"],["Line","2.7–3.5 mm"],["Engine","42–50 cc"],["Fits",fit]])
P("TOB404","Unbreakable universal trimmer head with break-proof guarantee. Takes flat, round or square line up to 3.5 mm.",["A rugged rod-type head that will not crack against stones or posts, backed by a break-proof guarantee. Two spare line rings included."],["Break-proof guarantee","Line up to 3.5 mm","2 spare rings"],[["Fits","Universal-thread brush cutters"],["Line","Up to 3.5 mm, any profile"]])
P("SAMURAI.Y9","Spare blades for the Samurai trimmer head, pack of 9.",["Replacement cutting blades for the Samurai head."],["9 blades"],[["Contents","9 blades"]])
P("T.OBY.071","Trimmer head bushing (adapter).",["Spare bushing for fitting trimmer heads to brush cutter shafts."],["Spare bushing"],[["Type","Bushing"]])
P("TAKS011","Grass windrowing attachment for brush cutters, 58 × 34 cm. Lays cut grass into neat rows for collection.",["Fitted above the blade, it sweeps cut grass to one side into a windrow. Fits 26 and 28 mm shaft brush cutters (gearbox and blade not included)."],["Forms windrows","Fits 26/28 mm shafts"],[["Size","58 × 34 cm (windrow plate 38 × 34 cm)"],["Fits","26 and 28 mm shaft brush cutters"]])
P("TAKS0001","Universal sapling guard for brush cutters. 28 cm ring keeps the blade or line off young plants.",["Mow close to saplings and seedlings without touching them: the 28 cm guard ring surrounds the cutting tool. Fits 26 and 28 mm shafts."],["28 cm guard ring","Protects saplings","Fits 26/28 mm shafts"],[["Guard diameter","28 cm"],["Fits","26 and 28 mm shaft brush cutters"]])
P("T.MSK.006P","Professional adjustable face shield for brush cutter work. Flexible, durable and comfortable.",["Protects the face from stones and debris while trimming. Adjustable headband."],["Adjustable","Durable flexible material"],[["Type","Face shield"]])
P("ON1","Brush cutter apron. Protects legs and clothing from flying grass and debris.",["A hard-wearing apron for trimming work."],["Leg protection"],[["Type","Apron"]])
P("ON1PRO","Professional brush cutter apron, heavier fabric for daily use.",["A heavier-duty apron for professional landscapers and farm crews."],["Heavy-duty","Leg protection"],[["Type","Professional apron"]])
P("YC301A","Single NANO applicator nozzle with spare tip and insert. For speeds up to 16 km/h at 2–5 bar.",["Replacement nozzle for NANO and HERBA weed applicators."],["1 nozzle + spares","2–5 bar"],[["Contents","1 nozzle set, 1 spare tip, 1 spare insert"]])
P("SPDK1","Protective cover and brush for SPD1, SPD2 and SPDEKO weed sprayer booms.",["The cover keeps herbicide spray contained under the boom, and the brush skirt seals it against the ground to stop drift."],["Cover + brush","Reduces drift"],[["Fits","SPD1, SPD2, SPDEKO"]])
for s,n,fit in [("CKS40RN",6,"CKS40"),("CKS80RN",7,"CKS80, CKS80D"),("CKS130RN",9,"CKS130 series (EKO, EKOD, standard, D)")]:
    P(s,f"Replacement grater set for {fit.split(',')[0].split(' (')[0]} walnut hullers, {n} pieces.",[f"Graters wear with every season. Fresh graters restore clean, fast hulling. This {n}-piece set fits {fit}."],[f"{n} graters",f"Fits {fit}"],[["Contents",f"{n} graters"],["Fits",fit]])
for s,fit in [("CKS130S","CKS130 / CKS130180 series hullers"),("CKS90160S","CKS90160 series hullers")]:
    P(s,f"Sieving stand for {fit}. Separates loose husk from hulled walnuts at the outlet.",["Add a sieve stand to an existing huller. Drilling of the outlet is needed for mounting."],["Retrofit sieve stand","Removes loose husk"],[["Fits",fit]])
P("PL1900","Raising platform for the Boost 1900Z walnut separator (no wheels), to feed straight into the C200 grader.",["Lifts the Boost 1900Z to the right height to discharge directly into the C200 2+1 grader."],["Lines up separator and grader"],[["Fits","Boost 1900Z with C200"]])
P("KA1300","Walnut mixer attachment for 1300 series cabinet dryers, 220 V. Turns the load for more even drying.",["Fits the 1300E and 1300EG dryers. It moves freely on several axes to stir the nuts during drying."],["Even drying","220 V","Fits 1300 series"],[["Power supply","220 V single-phase"],["Fits","1300 series dryers"]])
for s,kw,fit in [("EM10",1.0,"Euromill 25 series"),("EM13",1.3,"Euromill 50 and 60 series")]:
    P(s,f"Spare {kw} kW, 19,000 rpm motor for {fit} grain mills.",["Genuine replacement motor to keep your mill running at full performance."],[f"{kw} kW","19,000 rpm"],[["Power",f"{kw} kW, 19,000 rpm"],["Fits",fit]])
for s,v in [("63230Y",20),("63273Y",40),("63286Y",90),("63840Y",180)]:
    P(s,f"Nylon filter bag for {v} L bladder presses (Speidel and Grifo).",["Keeps pulp inside the cage for clearer juice and easier cleaning."],[f"For {v} L presses","Nylon"],[["Material","Nylon"],["Fits",f"Speidel / Grifo {v} L bladder press"]])
P("PF650F","Heavy-duty coated filter bag for the PT650 press. Easy to clean.",["A durable coated nylon bag for the PT650 Prestoo and PT650E presses."],["Heavy duty","Easy cleaning"],[["Fits","PT650"]])
P("KE201","Filter bag for the Kriko20 jack press.",["Durable, easy-clean nylon bag."],["Nylon"],[["Fits","Kriko20"]])
P("KE202","Stainless steel filter cage for the Kriko20 press and 20 L Speidel and Grifo hydropresses.",["Replacement stainless cage."],["Stainless steel"],[["Fits","Kriko20, Speidel / Grifo 20 L"]])
P("KE1001","Stainless destemming sieve for Grifo P series grape crushers, 51 × 71 cm, 3 cm holes.",["Sits on top of the crusher; berries fall through the 3 cm holes while stems stay on top."],["3 cm holes","Stainless"],[["Size","51 × 71 × 12 cm"],["Fits","Grifo P series"]])
P("KE1002","Food-grade PE crate for the KE1001 destemming sieve.",["Collects berries under the sieve."],["Food-grade PE"],[["Fits","KE1001"]])
P("KE100","Destemming sieve set for Grifo grape crushers: stainless sieve plus food-grade crate.",["Sieve and crate together."],["Sieve + crate"],[["Fits","Grifo P series"]])
P("KSP1","Stainless grape discharge stand with hopper for Grifo DM, SM, DEN and P series crushers.",["Raises the crusher and collects crushed grapes in a stainless hopper for transfer to tanks."],["Stainless hopper"],[["Fits","Grifo DM, SM, DEN, P series"]])
P("MSK110","Bottle corker for 375 ml, 750 ml and 1.5 L bottles. Seats natural corks straight and secure.",["A sturdy floor corker for home and small wineries."],["3 bottle sizes"],[["Bottles","375 ml, 750 ml, 1.5 L"]])
P("KA001","Tool and manual storage tube, 8.2 × 31 cm.",["Keeps tools and the manual dry on the machine."],["Weatherproof tube"],[["Size","8.2 × 31 cm"]])
json.dump(D,open("desc/08_parts.json","w"),ensure_ascii=False,indent=0);print(len(D))
