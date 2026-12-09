import json
D={}
heat={
 "E":("electric heating","Electric heaters give clean, flame-free heat and are the simplest to install wherever three-phase power is available.","Electric heaters",None),
 "M":("diesel heating","A diesel burner supplies the heat, which suits farms where electricity is limited or expensive; the fans and controls still run on 380 V.","Diesel burner","Diesel"),
 "P":("pellet heating","The pellet burner also accepts dried walnut and hazelnut shells, so part of your own harvest waste becomes free drying fuel.","Pellet burner (pellets, walnut or hazelnut shells)","Pellets, walnut shells, hazelnut shells"),
 "G":("gas heating","A gas burner running on LPG, natural gas or propane gives fast, steady heat; the electrics can be 380 V or 220 V.","Gas burner (LPG, natural gas or propane)","LPG, natural gas or propane"),
}
size={"2600":("2,800 L","1.5–2 t"),"5200":("5,200 L","2–3 t"),"5600":("5,600 L","2–3 t"),"6500":("6,500 L","3–3.5 t")}
energy={"2600E":"Average 6 kWh, max 11.5 kWh","5200E":"Average 9.5 kWh, max 18.5 kWh","6500E":"Average 9.5 kWh, max 18.5 kWh"}
for m in ["2600E","5200E","5200M","5200P","5600E","5600M","5600P","6500E","6500M","6500P","6500G"]:
    s,h=m[:4],m[4]
    vol,kg=size[s]; hn,hp,hl,fuel=heat[h]
    power="380 V three-phase" if h!="G" else "380 V three-phase or 220 V single-phase"
    D[m]={"short":f"{vol} programmable walnut, hazelnut and almond dryer with {hn}. Dries about {kg} of nuts per load with independent fan, temperature and auger control.",
      "body":[f"The {m} is a mobile silo dryer for walnuts, hazelnuts and almonds. Warm air is pushed up through a {vol} silo while a vertical auger lifts and turns the nuts, so the whole load dries evenly instead of over-drying at the bottom and staying damp at the top.",
              f"{hp} You set the target temperature and how many minutes the auger should run in every two-hour cycle; precise sensors hold the temperature where you set it. A drawbar and adjustable height make it easy to move the dryer and to fill sacks or a conveyor straight from the outlet."],
      "features":[f"{vol} silo, about {kg} per load",hl,"Programmable auger run time per 2-hour cycle","Independent fan, temperature and auger control","Drawbar and height adjustment for easy unloading"],
      "specs":[["Silo volume",f"{vol} (about {kg} depending on crop and moisture)"],["Heating",hl]]+([["Fuel",fuel]] if fuel else [])+[["Power supply",power]]+([["Energy use",energy[m]]] if m in energy else [])+[["Controls","Programmable mixer time, independent fan / temperature / auger control, precision sensors"],["Crops","Walnut, hazelnut, almond"]]}
D["2600EMF"]=json.loads(json.dumps(D["2600E"]))
D["2600EMF"]["short"]="2,800 L programmable nut dryer that runs on 220 V household power. Dries 1.5–2 t of walnuts, hazelnuts or almonds per load, no three-phase needed."
D["2600EMF"]["body"][1]="Unlike the standard 2600E, this version is built for single-phase 220 V supply, so it can work on farms without industrial power. You set the target temperature and the auger run time in each two-hour cycle; precise sensors keep the temperature steady. A drawbar and adjustable outlet height make moving and unloading easy."
D["2600EMF"]["features"][1]="Electric heaters on 220 V single-phase"
D["2600EMF"]["specs"]=[["Silo volume","2,800 L (about 1.5–2 t depending on crop and moisture)"],["Heating","Electric heaters"],["Power supply","220 V single-phase"],["Energy use","Average 6 kWh, max 11.5 kWh"],["Controls","Programmable mixer time, independent fan / temperature / auger control, precision sensors"],["Crops","Walnut, hazelnut, almond"]]
json.dump(D,open("desc/02a_silo_dryers.json","w"),ensure_ascii=False,indent=0)
print(len(D))
