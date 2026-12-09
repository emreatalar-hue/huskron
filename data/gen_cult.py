import json
D={}
def P(sku,short,body,features,specs): D[sku]={"short":short,"body":body,"features":features,"specs":specs}
ECO="the Eco (KDM) sensor inter-row cultivator"; ROTO="the ROTO sensor inter-row cultivator"
hyd20=[["Drive","Tractor hydraulics"],["Hydraulic flow","20 L/min"],["Hydraulic outlets","Min. 2 (4 recommended for the extension cylinder)"],["Boom reach","160–260 cm right of tractor centre"],["Warranty","4 years hydraulic sensor valve, 1 year mechanical"]]
hyd20w=[r if r[0]!="Boom reach" else ["Boom reach","210–320 cm right of tractor centre"] for r in hyd20]
hyd30=[["Drive","Tractor hydraulics"],["Hydraulic requirement","180 bar, 30 L/min, 2 outlets"],["Sensor","Double-acting cylinder"],["Boom reach","160–260 cm right of tractor centre"],["Warranty","4 years hydraulic sensor valve, 1 year mechanical"]]
how="A spring-loaded sensor arm touches each trunk or vine post and the hydraulic valve swings the tool out of the way, then back into the row. You cultivate right up to the plants without damaging them and without a second worker."
P("KDM1","Eco KDM1 sensor chassis for in-row weed control in orchards and vineyards. Tractor-hydraulic, 20 L/min, 160–260 cm reach; add the attachments you need.",
 ["The KDM1 is the base of the Eco inter-row cultivator system: a side-mounted boom with a hydraulic sensor that works the strip between trees or vines, where a normal cultivator cannot reach.",how,"Choose disc harrows, ridging bodies, hoe blades or a plough as attachments; the chassis is supplied without them."],
 ["Hydraulic sensor avoids trunks and posts","Only 20 L/min hydraulic flow needed","Takes all Eco attachments","4-year sensor valve warranty"],hyd20+[["Attachments","Not included"]])
P("KDR100","ROTO KDR100 sensor chassis for inter-row cultivation, with double-acting sensor. 30 L/min, 160–260 cm reach; supplied without attachments.",
 ["The ROTO chassis is the heavier sensor platform, built to drive powered tools such as vertical rotary tillers and mower attachments as well as discs and ridgers.",how,"Supplied as a bare chassis so you can equip it for your crop."],
 ["Double-acting hydraulic sensor","Drives powered attachments","160–260 cm reach","4-year sensor valve warranty"],hyd30+[["Attachments","Not included"]])
P("KDM100","Eco inter-row cultivator with 4-disc harrow. Hydraulic sensor works the soil between trees and vines; 20 L/min tractor hydraulics.",
 ["A ready-to-work set: the KDM1 Eco chassis plus the KDM203 four-disc harrow, the most common setup for classic and semi-dwarf orchards and wide vineyards.",how],
 ["KDM1 chassis + 4-disc harrow","Hydraulic trunk sensor","20 L/min hydraulic flow","4-year sensor valve warranty"],hyd20+[["Included","KDM1 chassis, KDM203 4-disc harrow"]])
P("KDM103","Eco inter-row cultivator set with 4-disc harrow and 2-body ridging attachment. Cultivate, then build soil ridges around young trees.",
 ["This set adds the KDM201 ridging attachment to the four-disc Eco cultivator. After loosening the soil, switch to the ridger to bank earth around trunks and saplings, protecting roots and holding water.",how],
 ["4-disc harrow + 2-body ridger","Hydraulic trunk sensor","20 L/min hydraulic flow","4-year sensor valve warranty"],hyd20+[["Included","KDM1 chassis, KDM203 4-disc harrow, KDM201 ridger"]])
P("KDM500","Eco inter-row cultivator set with blade hoe. Undercuts weed roots in the tree row without disturbing deep soil.",
 ["Fitted with a horizontal hoe blade, this Eco set slices weeds just below the surface between trees and vines. It is ideal for shallow-rooted crops and for keeping the row clean between disc passes.",how],
 ["Blade hoe for shallow weeding","Hydraulic trunk sensor","20 L/min hydraulic flow","4-year sensor valve warranty"],hyd20+[["Included","KDM1 chassis, blade attachment"]])
P("KDM105U6","EXTRA wide-reach inter-row cultivator with 6-disc harrow for classic orchards, olive and pistachio groves. Reaches 210–320 cm under wide canopies.",
 ["Large traditional trees have wide canopies that keep the tractor far from the trunk. The EXTRA chassis reaches 210–320 cm from tractor centre, and the six-disc harrow works a wide strip under the crown.",how],
 ["210–320 cm extended reach","6-disc harrow","For olives, pistachios, classic orchards","4-year sensor valve warranty"],hyd20w+[["Included","EXTRA Eco chassis, KDM207 6-disc harrow"]])
P("KDM104U6","EXTRA wide-reach inter-row cultivator set: 6-disc harrow, long hoe blade and 4-body ridger. Complete in-row care for large trees.",
 ["The complete EXTRA set for traditional orchards and olive or pistachio groves. Loosen with the six discs, cut weeds with the long blade, then ridge soil around trunks with the four-body ridger.",how],
 ["210–320 cm reach","3 attachments included","For large-canopy trees","4-year sensor valve warranty"],hyd20w+[["Included","EXTRA chassis, KDM207 6-disc, KDM205U long blade, KDM2014 4-body ridger"]])
P("KDMSETYAP","Build your own Eco inter-row cultivator: choose the chassis and any combination of discs, ridgers, blades and plough. Price on request.",
 ["Every orchard and vineyard is different. Tell us your row spacing, tree size and tractor, and we will configure an Eco sensor cultivator with exactly the attachments you need.",how],
 ["Configured to your farm","Any Eco attachment","Double-acting sensor","Quote on request"],hyd20)
P("ROTOSETYAP","Build your own ROTO inter-row cultivator with any attachments: rotary tillers, discs, ridgers, blades or mower. Price on request.",
 ["The ROTO chassis can carry powered and passive tools. Tell us what your rows need and we will put together a ROTO set and quote it.",how],
 ["Configured to your farm","Powered and passive tools","Hydraulic sensor","Quote on request"],hyd20)
P("KDR101","ROTO inter-row cultivator with disc tiller attachment. 3-function joystick, double-acting sensor, 30 L/min at 180 bar.",
 ["The ROTO set comes ready to cultivate with a disc tiller. A three-function control lever puts boom reach, tool angle and sensor control under one hand.",how],
 ["3-function control lever","Double-acting sensor","Disc tiller included","4-year sensor valve warranty"],hyd30)
P("KDR101S","ROTO inter-row rotary cultivator plus tractor mower attachment. Cultivate the row in spring, mow it in summer with one chassis.",
 ["This set pairs the ROTO cultivator with the KDR203 tractor mower attachment, so one machine handles both soil work and grass control in the tree row.",how],
 ["Cultivator + mower attachment","3-function control lever","Double-acting sensor","4-year sensor valve warranty"],hyd30+[["Included","KDR101 ROTO cultivator, KDR203 mower"]])
for s,n,eco,use in [("KDM202",3,1,"narrow-planted vineyards"),("KDM203",4,1,"classic and semi-dwarf orchards and wide vineyards"),("KDM206",5,1,"classic orchards and wide-spaced vineyards"),("KDM207",6,1,"classic orchards, olive and pistachio groves with wide canopies"),
                    ("KRD2",2,0,"dwarf orchards and tight vineyard rows"),("KRD3",3,0,"dwarf orchards and narrow vineyards"),("KRD5",5,0,"classic orchards, olives, walnuts, almonds and pistachios")]:
    host=ECO if eco else ROTO
    P(s,f"{n}-disc harrow attachment for {host}. Loosens soil and cuts weeds in the row; suited to {use}.",
      [f"This {n}-disc gang mounts on {host} and turns the strip between trees or vines. More discs work a wider strip; fewer suit tighter rows.",f"Recommended for {use}."],
      [f"{n} discs",f"Fits {host.replace('the ','')}","Loosens soil, buries weeds"],[["Discs",str(n)],["Fits",host.replace("the ","").capitalize()],["Use",use.capitalize()]])
for s,n,eco in [("KDM201",2,1),("KDM2013",3,1),("KDM2014",4,1),("KRDK2",2,0)]:
    host=ECO if eco else ROTO
    P(s,f"{n}-body ridging attachment for {host}. Banks soil around trunks and saplings to protect roots and hold water.",
      [f"Ridging bodies pull soil towards the row and build a raised bed around each tree or vine. The {n}-body version mounts on {host}."],
      [f"{n} ridging bodies","Builds soil ridges in the row",f"Fits {host.replace('the ','')}"],[["Bodies",str(n)],["Fits",host.replace("the ","").capitalize()]])
P("KDM204","Plough attachment for the Eco inter-row cultivator. Works deeper than a disc harrow for heavy soils and root zones.",
 ["The plough body does the same job as the three-disc harrow but reaches much deeper, opening compacted or heavy soil in the tree row."],["Deeper than discs","For heavy soils","Fits Eco cultivator"],[["Type","Plough body"],["Fits","Eco (KDM) sensor cultivator"]])
P("KDM205","Hoe blade attachment set for the Eco inter-row cultivator. Undercuts weeds just below the surface.",["A horizontal blade slices weed roots just under the soil, without turning it over. Good for keeping the row clean between deeper cultivations."],["Shallow undercutting","Low soil disturbance","Fits Eco cultivator"],[["Type","Hoe blade, standard length"],["Fits","Eco (KDM) sensor cultivator"]])
P("KDM205U","Long hoe blade attachment set for the Eco inter-row cultivator. Wider undercut for large trees and wide rows.",["The long version of the hoe blade covers a wider strip per pass, matching the extended reach of the EXTRA chassis under big canopies."],["Long blade, wider strip","Shallow undercutting","Fits Eco and EXTRA chassis"],[["Type","Hoe blade, long"],["Fits","Eco (KDM) and EXTRA sensor cultivators"]])
P("KDR202","Hoe blade attachment set for the ROTO inter-row cultivator. Cuts weeds just below the surface in the tree row.",["Mounted on the ROTO chassis, the blade undercuts weeds without inverting soil."],["Shallow undercutting","Fits ROTO cultivator"],[["Type","Hoe blade"],["Fits","ROTO sensor cultivator"]])
for s,d,t in [("KDR20140",40,"tractors under 70 hp"),("KDR20150",50,"tractors of 70 hp and above")]:
    P(s,f"{d} cm vertical rotary tiller for the ROTO sensor chassis. Powered tines break up soil around trunks; recommended for {t}.",
      [f"A hydraulically driven rotor with vertical tines tills the soil around trees and vines, breaking clods and mixing in weeds. The {d} cm diameter model is recommended for {t}."],
      [f"{d} cm rotor","Hydraulically driven","Fits ROTO chassis"],[["Rotor diameter",f"{d} cm"],["Recommended tractor",t.capitalize()],["Fits","ROTO sensor chassis"]])
P("KS101","Star hoe attachment for the ROTO chassis. Ground-driven star wheels break the crust and pull out young weeds in the row.",["Star-shaped wheels roll along the row and stir the top layer, uprooting young weeds and breaking the soil crust without deep tillage."],["Star wheels","Breaks surface crust","Fits ROTO chassis"],[["Type","Star hoe"],["Fits","ROTO sensor chassis"]])
P("KS100","KS100 Star orchard and vineyard cultivator with 160–260 cm telescopic boom. Cultivates about 8–14 hectares a day.",
 ["The KS100 is a stand-alone star cultivator for tree and vine rows. Its telescopic boom reaches 160 to 260 cm, and the star wheels clean the row as the tractor drives.",
  "Expect to cover about 80 to 140 decares (8–14 ha) per day."],["About 8–14 ha per day","160–260 cm telescopic boom","Star-wheel action","Tractor-mounted"],[["Reach","160–260 cm telescopic"],["Daily output","About 8–14 ha"],["Drive","Tractor"]])
P("KDM600","Capamatik sensor attachment for chisels and cultivators. Adds an in-row hoe blade to your existing implement; 15 L/min, fits any tractor.",
 ["Capamatik bolts onto your existing chisel or cultivator and adds a 50 cm sensor-controlled blade that works between the trees while the main implement works the alley.",
  "It needs only 15 L/min of hydraulic flow, so it suits any make or model of tractor."],["Adds in-row blade to your implement","Single-acting sensor","50 cm blade","Only 15 L/min hydraulic flow"],[["Drive","Tractor hydraulics"],["Hydraulic flow","15 L/min"],["Sensor","Single-acting cylinder"],["Blade length","50 cm"]])
P("KDRS4","Twin-cylinder in-row ridging and weed control machine for orchards and vineyards. 160–260 cm reach; takes mower, sweeper and star hoe options.",
 ["The KDRS4 builds soil ridges along the tree or vine row and fights weeds there at the same time. Two hydraulic cylinders control reach and angle.",
  "Optional attachments include the KDR203 mower, KDM300 branch sweepers and KS100 star hoe."],["Ridging and weeding","2 hydraulic cylinders","160–260 cm reach","Optional mower, sweeper, star hoe"],[["Drive","Tractor hydraulics"],["Hydraulic outlets","Min. 2 (4 recommended)"],["Reach","160–260 cm right of tractor centre"],["Options","KDR203 mower, KDM300 / KDM300EKO sweeper, KS100 star hoe"]])
P("KDR203","Tractor mower attachment for ROTO and KM1 chassis. Hydraulic side mower for grass and weeds along tree rows.",["Fitted to a ROTO or KM1 carrier, this hydraulic mower cuts grass and weeds along and between tree rows."],["Hydraulic mower","Fits ROTO and KM1"],[["Drive","Tractor hydraulics or Kadıoğlu carrier chassis"],["Fits","ROTO, KM1"]])
P("KDM300","Branch sweeper attachment for ROTO and KM1 chassis. Sweeps pruning wood out of the tree row into the alley for shredding.",["After pruning, the KDM300 sweeps branches out from under the trees into the alley, where a shredder can pick them up."],["Clears pruning wood from the row","Hydraulic drive","Fits ROTO and KM1"],[["Drive","Tractor hydraulics or carrier chassis"],["Fits","ROTO, KM1"]])
P("KDM300EKO","Economical branch sweeper attachment for ROTO and KM1 chassis.",["The Eco version of the KDM300 sweeper for clearing pruning wood out of tree rows."],["Lower-cost sweeper","Hydraulic drive","Fits ROTO and KM1"],[["Drive","Tractor hydraulics or carrier chassis"],["Fits","ROTO, KM1"]])
P("KCP80F","Road sweeping brush attachment with hydraulic motor. Cleans farm roads and yards from a tractor or carrier chassis.",["A rotating brush driven by its own hydraulic motor, for sweeping yards, farm tracks and concrete pads."],["Hydraulic motor included","Fits tractor or carrier chassis"],[["Drive","Tractor hydraulics or Kadıoğlu carrier chassis"],["Motor","Hydraulic, included"]])
P("KDM505","Light carrier chassis with one cylinder for mower and sweeper attachments.",["A simple, light chassis that carries the KDR203 mower or KDM300 sweepers on the side of the tractor."],["Single cylinder","Light build","Carries mower and sweeper"],[["Cylinders","1"]])
P("KDM505P","Light carrier chassis with twin cylinders for mower and sweeper attachments.",["The twin-cylinder KDM505 adds a second hydraulic movement for finer positioning of mowers and sweepers."],["Twin cylinders","Light build","Carries mower and sweeper"],[["Cylinders","2"]])
P("KDM505T","Steel balance wheel set for KDM505 and ROTO chassis. Keeps attachments at an even working height.",["Steel wheels that support the outer end of the chassis, so attachments follow the ground at a steady height."],["Steel wheels","Even working height"],[["Fits","KDM505, ROTO chassis"]])
P("E5500","Petrol garden tiller, 6.5 hp, 90 cm working width. Four-gear plus belt transmission for slopes and heavy ground; 62 kg.",
 ["The E5500 combines a 6.5 hp petrol engine with a four-gear and belt drive, giving more torque than typical two-gear tillers on slopes and hard soil.",
  "It tills a 90 cm strip and has one forward and one reverse gear."],["6.5 hp petrol engine","90 cm width","Forward and reverse","62 kg"],[["Engine","6.5 hp petrol"],["Working width","90 cm"],["Gears","1 forward, 1 reverse"],["Weight","62 kg"]])
for s,l in [("X75S",25),("X75L",45)]:
    P(s,f"Drill-powered earth auger for planting, 7.5 cm wide and {l} cm long. Digs planting holes for seedlings, bulbs and vegetables in seconds.",
      [f"Fit it to a cordless drill (14 V or more recommended) and drill neat planting holes for seedlings, flowers and vegetables. The {l} cm length {'suits pots and beds' if l==25 else 'reaches deeper for saplings and bulbs'}. Made in Turkey."],
      ["7.5 cm diameter",f"{l} cm length","Fits standard drills"],[["Diameter","7.5 cm"],["Length",f"{l} cm"],["Power","Drill, 14 V+ recommended"]])
json.dump(D,open("desc/05_cultivators.json","w"),ensure_ascii=False,indent=0)
print(len(D))
