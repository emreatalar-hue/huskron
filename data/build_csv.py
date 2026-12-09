#!/usr/bin/env python3
"""Build the Huskron WooCommerce import CSV from the kadmec.com product export.

Input : raw.tsv  (sku, turkish name, TRY price, image path, kadmec category indexes, stock flag)
Output: huskron-products-en.csv  (WooCommerce product CSV importer format)
"""
import csv, re, sys

RATE = 50.4            # TRY per USD, 27 Nov 2026. Change and re-run when the export price list is ready.
ONLINE_LIMIT = 3000    # USD. Above this a product is quote-only.
IMG_BASE = "https://kadmec.com/wp-content/uploads/"

KADMEC_CATS = open("kadmec_categories.txt", encoding="utf-8").read().strip().split("|")

# Huskron category tree. First matching rule wins (order = priority).
# Each rule: (category path, set of kadmec category indexes, optional name regex)
RULES = [
    ("Nut Processing > Walnut Hullers",            {12, 36, 54, 70, 71, 73, 75, 91, 96}, None),
    ("Nut Processing > Almond Hullers",            {4}, None),
    ("Nut Processing > Hazelnut Threshers",        {30}, None),
    ("Nut Processing > Pistachio Hullers",         {31}, None),
    ("Nut Processing > Nut Dryers",                {11, 29, 39, 48, 81}, None),
    ("Nut Processing > Sorting & Grading",         {1, 9, 10, 40}, None),
    ("Nut Processing > Nut Crackers",              {13, 50, 55, 57}, None),
    ("Nut Processing > Plant Units & Conveyors",   {14, 23, 82, 83}, None),
    ("Harvest > Harvest Nets & Trailers",          {35, 78}, None),
    ("Harvest > Tree Shakers",                     {3, 33}, None),
    ("Harvest > Olive Harvesters",                 {24}, None),
    ("Harvest > Harvest Spare Parts",              {34}, None),
    ("Orchard & Vineyard > Weed Sprayers",         {0, 2, 6, 25, 59, 64, 69, 79, 80}, None),
    ("Orchard & Vineyard > Inter-row Cultivators", {5, 41, 44, 56, 90}, None),
    ("Orchard & Vineyard > Mowers & Mulchers",     {45, 62, 63, 85}, None),
    ("Orchard & Vineyard > Branch Sweepers & Shredders", {16, 17, 18}, None),
    ("Orchard & Vineyard > Pruning Machines",      {84}, None),
    ("Orchard & Vineyard > Soil & Tree Removal",   {22, 27, 32}, None),
    ("Fruit & Grape Processing > Grape Crushers & Destemmers", {100, 101, 102}, None),
    ("Fruit & Grape Processing > Fruit & Grape Presses", {37, 52, 68, 77}, None),
    ("Fruit & Grape Processing > Fruit Mills",     {53}, None),
    ("Fruit & Grape Processing > Olive Tools",     {89, 95}, None),
    ("Fruit & Grape Processing > Tomato Paste Mixers", {74}, None),
    ("Grain & Feed > Mills & Feed Machines",       {8, 58, 67, 88, 92, 98}, None),
    ("Grain & Feed > Meat & Bone Grinders",        {26}, None),
    ("Poultry Equipment",                          {15, 28, 51, 65, 86}, None),
    ("Trimmer Heads & Accessories",                {7, 21, 61, 66}, None),
    ("Garden & Outdoor > Greenhouses",             {94}, None),
    ("Garden & Outdoor > Lawn Tools",              {87, 97}, None),
    ("Garden & Outdoor > Camping Stoves & Grills", {43, 60, 76}, None),
    ("Garden & Outdoor > Caravan & Trailer",       {46, 47, 72}, None),
    ("Garden & Outdoor > Firewood Tools",          {49}, None),
    ("Orchard & Vineyard > Bay Leaf Machines",     {19}, None),
    ("Spare Parts & Accessories",                  {42, 99, 103}, None),
]

# Turkish -> English phrase table, applied longest phrase first, case-insensitive.
PHRASES = {
    # nut processing
    "ceviz soyma makinesi": "Walnut Huller", "ceviz soyma makineleri": "Walnut Hullers",
    "ön ceviz soyma makinesi": "Walnut Pre-Huller", "ceviz yıkama makinesi": "Walnut Washer",
    "yatay ceviz soyma makinesi": "Horizontal Walnut Huller", "yatay ceviz soyma besleme konveyörü": "Horizontal Walnut Huller Feed Conveyor",
    "badem soyma makinesi": "Almond Huller", "çift tamburlu": "Twin-Drum",
    "fındık patozu": "Hazelnut Thresher", "fındık ayıklama makinesi": "Hazelnut Cleaning Machine",
    "kavlatma kavlama (soyma) makinesi": "Hulling Machine", "fıstık": "Pistachio", "antepfıstığı": "Antep Pistachio", "siirtfıstığı": "Siirt Pistachio",
    "kurutma makinesi": "Dryer", "kurutma kasası": "Drying Box", "kurutma makineleri için": "for Nut Dryers",
    "katlı": "Multi-layer", "programlanabilir": "Programmable", "elektrik ısıtmalı": "Electric Heated",
    "motorin ısıtmalı (dizel)": "Diesel Heated", "motorin ısıtmalı": "Diesel Heated", "pelet yakıtı ısıtmalı": "Pellet Heated",
    "pelet ısıtmalı": "Pellet Heated", "webasto (dizel) ısıtmalı": "Webasto Diesel Heated", "gazlı": "Gas Heated",
    "ev elektriği ile çalışan": "Single-Phase", "galvanizli model": "Galvanized", "karıştırma ataşmanı seti": "Mixer Attachment Set",
    "ceviz karıştırıcı ataşman": "Walnut Mixer Attachment", "modeli ile uyumludur": "Compatible",
    "boş – çürük ceviz ayırma makinesi": "Empty & Rotten Walnut Separator", "boş – profesyonel çürük ceviz ayırma makinesi": "Professional Empty & Rotten Walnut Separator",
    "boş-çürük ceviz ayırma makinesi": "Empty & Rotten Walnut Separator", "profesyonel boş – çürük ceviz ayırma makinesi": "Professional Empty & Rotten Walnut Separator",
    "yüksek iş kapasiteli": "High-Capacity", "(yüksek isabet oranı)": "(High Accuracy)", "(üfleme)": "(Air Blowing)",
    "(sürücülü ve dengeli besleme özellikli)": "(Driven, Balanced Feeding)",
    "ceviz ayıklama ve boylama makinesi seti": "Walnut Sorting & Grading Set", "ceviz ayıklama makinesi için yükseltme platformu (tekerleksiz)": "Walnut Sorter Raising Platform (No Wheels)",
    "boylama makinesi seti": "Grading Machine Set", "ara konveyör ve boylama makinesi seti": "Intermediate Conveyor & Grader Set",
    "ceviz boylama makinesi": "Walnut Grading Machine", "fındık boylama – kalibre makinesi": "Hazelnut Grading & Calibrating Machine",
    "ayıran tamburlu devir ayarlı": "Drum, Variable Speed", "ayıran tamburlu": "Drum", "(plastik kasa hariç)": "(Crates Not Included)",
    "kabuk ayırma makinesi": "Shell Separator", "kabuk ayırma özellikli fındık kırma makinesi": "Hazelnut Cracker with Shell Separation",
    "titreşimli kabuk ayırma yolu (tek yollu titreşimli elek)": "Vibrating Shell Separation Track (Single-Lane Sieve)",
    "ceviz içi ve ceviz kabuğu ayırma makinesi (titreşimli ve fanlı)": "Walnut Kernel & Shell Separator (Vibrating, with Fan)",
    "ceviz kırma ve ceviz kabuğu ayırma makineleri hattı": "Walnut Cracking & Shell Separation Line",
    "kırma ve kabuk ayırma fanı seti": "Cracking & Shell Separation Fan Set", "kırma ve kabuk ayırma makinesi seti": "Cracking & Shell Separation Set",
    "konik badem kırma üniteli badem kırma ve kabuk ayırma hattı": "Almond Cracking & Shell Separation Line with Conical Cracker",
    "ceviz ve fındık kırma makinesi": "Walnut & Hazelnut Cracker", "boylarına ayırarak kıran": "Size-Grading",
    "ceviz kırma makinesi": "Walnut Cracker", "vurmatik sistem 3 yollu": "3-Lane Impact", "(boylama istemez)": "(No Pre-Grading Needed)",
    "kırma makinesi": "Cracker", "kırma aleti": "Cracker Tool", "disk sistem elektrikli": "Disc System Electric", "disk sistem manuel": "Disc System Manual",
    "ceviz, badem, fındık, kayısı çekirdeği": "Walnut, Almond, Hazelnut & Apricot Kernel", "ceviz, badem ve fındık": "Walnut, Almond & Hazelnut",
    "ceviz, badem, fındık": "Walnut, Almond & Hazelnut", "ceviz – badem – fındık": "Walnut, Almond & Hazelnut", "ceviz, fındık, badem": "Walnut, Hazelnut & Almond",
    "ceviz – fındık": "Walnut & Hazelnut", "ceviz – badem": "Walnut & Almond", "ceviz ve badem": "Walnut & Almond", "ceviz ve fındık": "Walnut & Hazelnut",
    "(hassas-dikey kırma)": "(Precision Vertical Cracking)", "(ahşap altlık dahildir)": "(Wooden Base Included)", "(ahşap altlıklı model)": "(Wooden Base Model)",
    "( tezgahsız model )": "(Without Bench)", "(hediye ürün)": "(Gift)", "ceviz içi çıkarma aleti": "Walnut Kernel Pick",
    "konik – profesyonel": "Conical, Professional", "kırma makinesi": "Cracker",
    "kabuklu yemiş bekletme kasası": "Nut Storage Bin", "yatay konveyörlü ceviz kabul bunkeri": "Walnut Intake Hopper with Horizontal Conveyor",
    "dal – yaprak ayırma makinesi": "Branch & Leaf Separator", "badem yaprak savurma (ayırma) makinesi": "Almond Leaf Blower Separator",
    "zeytin yaprağı ayırma makinesi": "Olive Leaf Separator", "defne yaprağı silkme dökme makinesi": "Bay Leaf Stripping Machine",
    "çoklu katlı kurutma dağıtma konveyörü": "Multi-layer Dryer Distribution Conveyor", "katlı kurutma besleme konveyörü": "Multi-layer Dryer Feed Conveyor",
    "ikili silo altı boşaltım konveyörü": "Twin Silo Discharge Conveyor", "silo altı boşaltım konveyörü": "Silo Discharge Conveyor",
    "ikili silo tip kurutma dağıtma konveyörü": "Twin Silo Dryer Distribution Conveyor", "açılı kurutma makinesi yükleme konveyörü": "Inclined Dryer Loading Conveyor",
    "yükseklik ayarlı pvc konveyör bant": "Height-Adjustable PVC Conveyor Belt", "3 yollu yatay ceviz ayırma konveyör bandı": "3-Lane Horizontal Walnut Sorting Conveyor",
    "kalibre besleme konveyörü": "Grader Feed Conveyor", "açılı konveyör seti": "Inclined Conveyor Set",
    "ceviz soyma makinesi rende takımı": "Walnut Huller Grater Set", "serisi ceviz soyma makinesi rende takımı": "Series Walnut Huller Grater Set",
    "parçadan oluşur": "pieces", "serisi ceviz soyma makineleri ile uyumlu ceviz eleme sehpası": "Series Walnut Sieving Stand",
    "hassas devir ayarlı": "Variable Speed", "devir ayarlı": "Variable Speed", "rendeli tip": "Grater Type", "rendeli": "Grater",
    "bıçaklı tip": "Steel-Blade Type", "mikserli": "with Mixer", "sehpalı": "with Stand", "hobi": "Hobby",
    "traktörle çalışan": "Tractor-Driven", "profesyonel": "Professional", "2 kat hızlı": "2× Speed", "fuji": "Fuji",
    "yaprak ayırmalı hasat treyleri – yaygı makinesi – tek yönlü": "Harvest Trailer with Leaf Separation, Single-Side",
    # harvest
    "vinç sapanlı ağaç silkme makinesi": "Tree Shaker with Crane Sling", "halatlı ağaç silkme – hasat makinesi": "Rope Tree Shaker & Harvester",
    "halatlı ağaç silkme makinesi": "Rope Tree Shaker", "şanzımanlı (pistonlu)": "Gearbox (Piston)", "(silkeleme ayarlı, ağır model)": "(Adjustable, Heavy Model)",
    "(silkeleme ayarlı)": "(Adjustable)", "(olive s)": "(Olive S)", "dörtayak ceviz hasat makinesi": "Four-Leg Walnut Harvester",
    "master halatlı zeytin hasat makinesi (kısa halat, silkme ayarlı, ağır model)": "Master Rope Olive Harvester (Short Rope, Adjustable, Heavy Model)",
    "ceviz hasat makinesi seti": "Walnut Harvester Set", "master ceviz hasat makinesi seti": "Master Walnut Harvester Set", "vibrope ceviz hasat makinesi seti": "Vibrope Walnut Harvester Set",
    "halatlı silkme makineleri çelik halat takımı": "Rope Shaker Steel Rope Kit", "halatlı silkme makinesi çelik halat takımı": "Rope Shaker Steel Rope Kit",
    "serisi halatlı silkme makineleri için çelik halat takımı": "Series Rope Shaker Steel Rope Kit", "– tam takım": "– Complete Kit",
    "için hasat sapanı tam set": "Harvest Sling Complete Set", "çift sapan tam takım": "Double Sling Complete Kit", "ton": "t", "metre": "m",
    "halatlı silkeleme makineleri için vinç sapanı": "Crane Sling for Rope Shakers", "tonluk": "t",
    "yüksek devirli dal (zeytin) silkeleme aparatı": "High-Speed Branch (Olive) Shaker Attachment", "dal (zeytin) silkeleme makinesi": "Branch (Olive) Shaker",
    "güçlü motorlu zeytin hasat makinesi": "Powerful Engine Olive Harvester", "kawasaki motorlu": "Kawasaki-Powered", "ile uyumlu": "Compatible",
    "zeytin hasat makinesi (emr400) ile uyumlu yedek kanca lastikleri (4’lü paket)": "Olive Harvester (EMR400) Spare Hook Rubbers (4-Pack)",
    "(emr400) uyumlu kanca ve lastik seti (1 kanca – 2 lastik takım)": "(EMR400) Hook & Rubber Set (1 Hook, 2 Rubbers)",
    "salıncak askı": "Carrying Harness", "(iskelet profili kavisli olan modeller için)": "(for Curved-Frame Models)", "(iskelet profili düz olan modeller için)": "(for Straight-Frame Models)",
    "zeytin hasat makinesi taşıma askısı": "Olive Harvester Carrying Harness", "çin üretimi tırpanlar": "Chinese-Made Brush Cutters",
    # orchard
    "duyargalı çapa makinesi": "Inter-row Cultivator", "duyargalı freze çapa makinesi": "Inter-row Rotary Cultivator", "duyargalı şasisi ataşmansız (aparatsızdır)": "Sensor Chassis (No Attachments)",
    "duyargalı şasi": "Sensor Chassis", "duyargalı çapa aparatı": "Inter-row Cultivator Attachment", "çizel ve kültivatörler için": "for Chisels & Cultivators",
    "çapamatik": "Capamatik", "kapama ataşmanı": "Ridging Attachment", "diskaro ataşmanı": "Disc Harrow Attachment", "diskaro ataşmanlı": "with Disc Harrow Attachment",
    "diskaro": "Disc Harrow", "pulluk ataşmanı": "Plough Attachment", "bıçak ataşmanı seti": "Blade Attachment Set", "uzun bıçak ataşmanı seti": "Long Blade Attachment Set",
    "bıçak tipi çapa ile set": "Set with Blade Hoe", "star çapa ataşmanı": "Star Hoe Attachment", "dikey toprak frezesi": "Vertical Rotary Tiller",
    "star yıldız tipi bağ – bahçe çapa makinesi": "Star Orchard & Vineyard Cultivator", "disk toprak frezesi ataşmanlı set": "Set with Disc Tiller Attachment",
    "istediğiniz ataşmanlarla kendi makinenizi oluşturun": "Build Your Own with Any Attachments", "şasi ile makine oluşturma": "Chassis Configurator",
    "traktör tırpanı ataşmanı seti": "Tractor Mower Attachment Set", "traktör tırpanı ataşmanı": "Tractor Mower Attachment", "traktör tırpanı": "Tractor Mower",
    "ecoskid": "Ecoskid", "3 pistonlu kumanda kollu tekerlekli": "3-Piston, Lever-Controlled, Wheeled", "ve 500 metre misina seti": "with 500 m Trimmer Line",
    "dal süpürgesi ataşmanı": "Branch Sweeper Attachment", "dal süpürme makinesi": "Branch Sweeper", "traktör önü çift yönlü çalışan": "Front-Mounted Two-Way",
    "traktör önü tek yönlü": "Front-Mounted One-Way", "traktör arkası": "Rear-Mounted", "(traktör arkası fırça)": "(Rear Brush)", "meyve bahçeleri ve bağlar için": "for Orchards & Vineyards",
    "dal toplama ekipmanı": "Branch Collector", "dal parçalama makinesi": "Branch Shredder", "yol süpürme fırçası ataşmanı (hidromotor dahildir)": "Road Sweeping Brush Attachment (Hydraulic Motor Included)",
    "hafif tip tırpan ve süpürge şasisi": "Light Mower & Sweeper Chassis", "(çift piston)": "(Twin Piston)", "çelik denge tekerleği seti": "Steel Balance Wheel Set",
    "sıra üzeri set yapma ve ot mücadele makinesi": "In-Row Ridging & Weed Control Machine", "2 pistonlu": "2-Piston",
    "kaldırım ve kilit taşı otu temizleme biçme makinesi": "Pavement Weed Cleaning Mower", "ot malçlama ve anız kırma makinesi": "Weed Mulching & Stubble Roller",
    "bağ ve bodur meyve bahçesi filiz kesme ve budama makinesi": "Vineyard & Dwarf Orchard Shoot Trimmer", "bağ ve bodur meyve bahçesi budama makinesi": "Vineyard & Dwarf Orchard Pruner",
    "tek yönlü": "Single-Side", "çift yönlü": "Double-Side", "pistonlu": "Piston", "bıçaklı": "Blade",
    "x tipi profesyonel diskaro": "X-Type Professional Disc Harrow", "genişlik": "width", "disk çapı": "disc diameter",
    "meyve ağacı ve bağ sökme makinesi": "Fruit Tree & Vine Remover", "fidan, çalı, kazık kökleme – sökme aleti seti (krampon dahildir)": "Sapling, Bush & Stake Puller Set (Crampon Included)",
    "gübrematik katı gübre, kompost gübre dağıtma makinesi (çift helezonlu)": "Gubrematik Solid & Compost Manure Spreader (Twin Auger)",
    "matkap için fide dikim toprak burgusu": "Drill Earth Auger for Planting", "uzun model": "Long", "kısa model": "Short",
    "smart benzinli çapa makinası": "Smart Petrol Tiller",
    # sprayers
    "bağ bahçe ot ilaçlama makinesi": "Orchard Weed Sprayer", "ot ilaçlama makinesi": "Weed Sprayer", "ot ilaçlama aparatı": "Weed Spraying Applicator",
    "ilaçlama cihazı": "Sprayer", "ilaçlama aparatı nozulu (memesi) 1 adet (yedek uçlarıyla set)": "Applicator Nozzle (1 pc, with Spare Tips)",
    "ilaçlama nozulu (memesi) seti": "Nozzle Set", "ilaçlama nozulu seti": "Nozzle Set", "ilaçlama plastik uç yedekleri": "Spare Plastic Tips",
    "(2 takım ve yedekleriyle set)": "(2 Sets with Spares)", "(kolay bağlantı aparatlı – küresel vanalı)": "(Quick Connect, Ball Valve)", "– küresel vanalı": "– Ball Valve",
    "– damla önleyicili": "– Anti-Drip", "(damla önleyicili)": "(Anti-Drip)", "(2 metre çift hortumlu set)": "(2 m Twin Hose Set)",
    "bom uzatma nozulları": "Boom Extension Nozzles", "(yeni nesil çatal meme – süne memesi)": "(New-Gen Fork Nozzle)", "adet": "pcs",
    "ve micron herbi ot ilaçlama makinesi seti (2’li set fiyatıdır)": "& Micron Herbi Weed Sprayer Set (Price for Both)",
    "bahçe tipi": "Orchard Type", "tarla modeli": "Field Model", "(2 yön 2 çıkış)": "(2 Ways, 2 Outlets)", "çapraz tip": "Cross Type",
    "(6 jet 2 kol)": "(6 Jets, 2 Arms)", "(4 jet 2 kol)": "(4 Jets, 2 Arms)", "(2 jet 2 kol)": "(2 Jets, 2 Arms)", "(2 jet 1 kol)": "(2 Jets, 1 Arm)",
    "leylek": "Stork", "(pistonsuz model)": "(No Piston)", "3 pistonlu": "3-Piston", "makinesi kapağı ve fırçası": "Sprayer Cover & Brush",
    "nano ve herba için traktör önü bağlantı aparatı (yükseklik ayarlı)": "Front Tractor Mount for Nano & Herba (Height-Adjustable)",
    # fruit & grape
    "üzüm sapı alma ve üzüm patlatma makinesi": "Grape Destemmer & Crusher", "üzüm sapı ayırma ve dane patlatma makinesi": "Grape Destemmer & Crusher",
    "üzüm sapı ayırma ve tane patlatma makinesi": "Grape Destemmer & Crusher", "manuel üzüm patlatma (kırma, ezme) makinesi": "Manual Grape Crusher",
    "(karıştırıcılı)": "(with Mixer)", "manuel üzüm kırma ve çöp ayırma makinesi": "Manual Grape Crusher & Destemmer",
    "profesyonel yüksek verimle üzüm sıkma seti": "Professional High-Yield Grape Pressing Set", "pistonlu meyve ve üzüm pres makinası": "Piston Fruit & Grape Press",
    "prestoo meyve öğütme özellikli hidrolik pres makinesi": "Prestoo Hydraulic Press with Fruit Mill", "meyve öğütme makinesi": "Fruit Mill",
    "kriko ile sıkım yapılan üzüm ve meyve presi": "Jack-Operated Grape & Fruit Press", "kriko ile sıkım yapılan üzüm – meyve pres makinesi": "Jack-Operated Grape & Fruit Press",
    "dikey körüklü pnömatik meyve üzüm presi": "Vertical Bladder Pneumatic Fruit & Grape Press", "balonlu pres – devirmeli hidropres": "Bladder Press, Tilting Hydropress",
    "balonlu pres filesi (yerli üretim)": "Bladder Press Filter Bag", "balonlu pres": "Bladder Press",
    "manuel meyve, üzüm, sebze sıkım sıkma presi": "Manual Fruit, Grape & Vegetable Press", "manuel meyve, üzüm, sebze sıkma presi": "Manual Fruit, Grape & Vegetable Press",
    "manuel meyve, üzüm, sebze sıkım presi": "Manual Fruit, Grape & Vegetable Press", "(paslanmaz çelik tabanlı)": "(Stainless Steel Base)",
    "litrelik mini mutfak presi": "L Mini Kitchen Press", "tommy mini mutfak sıkma presi": "Tommy Mini Kitchen Press",
    "pres için sıkım – süzme filesi (özel üretim kalın tip)": "Press Filter Bag (Heavy Duty)", "pres için çelik filtre": "Press Steel Filter", "pres için süzme filesi": "Press Filter Bag",
    "üzüm çöpü ayırma için plastik kasa": "Plastic Crate for Grape Destemming", "grifo üzüm patlatma makineleri için çöpü ayırma eleği seti": "Destemming Sieve Set for Grifo Grape Crushers",
    "grifo üzüm patlatma makineleri için çöpü ayırma eleği": "Destemming Sieve for Grifo Grape Crushers", "paslanmaz bunkerli üzüm tahliye sehpası": "Stainless Grape Discharge Stand with Hopper",
    "paslanmaz çelik salça karıştırma makinesi (ateş yuvası ve çelik kazan dahil set)": "Stainless Steel Tomato Paste Mixer (with Fire Pit & Steel Cauldron)",
    "ev tipi zeytin kırma ve çizme – 2’si 1 arada makine": "Home Olive Cracker & Slitter, 2-in-1", "zeytin kırma aleti": "Olive Cracker Tool",
    "şişe mantarı takma (tıpalama) aleti": "Bottle Corker",
    # grain, poultry, misc
    "hububat ve bakliyat değirmeni": "Grain & Pulse Mill", "(plastik kova versiyon)": "(Plastic Hopper)", "kovasız tip": "Hopperless", "(kovasız)": "(Hopperless)", "kompakt": "Compact",
    "için elektrik motoru": "Electric Motor", "siklonlu yem kırma – öğütme makinesi": "Cyclone Feed Grinder", "yem peleti yapma makinesi": "Feed Pellet Machine",
    "pelletmaster pelet yapma makinesi": "Pelletmaster Pellet Machine", "ev tipi taş un değirmeni": "Home Stone Flour Mill", "un değirmeni (yem kırma özellikli)": "Flour Mill (Feed Grinding)",
    "mısır taneleme aleti (koçan ayırma)": "Corn Sheller (Cob Separator)", "mısır taneleme makinesi": "Corn Sheller", "bigbag çuval boşaltma roketi": "Big Bag Discharge Spout",
    "kemik kırma – öğütme makinası": "Bone Crusher & Grinder",
    "civciv ısıtma plakası": "Chick Brooder Plate", "yumurtalı kuluçka makinesi": "-Egg Incubator", "tavuk (kanatlı hayvan) tüy yolma makinesi": "Poultry Plucker",
    "matkapla çalışan": "Drill-Powered", "ışık sensörlü ve zamanlayıcılı ortadan açılır otomatik kümes kapısı": "Automatic Coop Door, Light Sensor & Timer, Centre Opening",
    "ışık sensörlü ve zamanlayıcılı yana açılır otomatik kümes kapısı": "Automatic Coop Door, Light Sensor & Timer, Side Opening",
    "ışık sensörlü ve zamanlayıcılı otomatik kümes kapısı": "Automatic Coop Door, Light Sensor & Timer", "vip ışık sensörlü alüminyum otomatik kümes kapısı": "VIP Aluminium Automatic Coop Door with Light Sensor",
    "otomatik çalışan havalandırma fanları": "Automatic Ventilation Fans", "güneş enerjili otomatik kümes, karavan, köpek kulübesi havalandırma sistemi": "Solar Automatic Ventilation for Coops, Caravans & Kennels",
    "mg serisi için folluk": "Nest Box for MG Series", "gözlü tavuk folluğu": "-Compartment Nest Box", "(dışarıya monteli tip)": "(External Mount)", "asılabilir tavuk folluğu": "Hanging Nest Box",
    "kuruluma hazır kümes": "Ready-to-Assemble Chicken Coop", "kuruluma hazır tünel sera": "Ready-to-Assemble Tunnel Greenhouse",
    "çim havalandırma silindiri": "Lawn Aerator Roller", "çim silindiri": "Lawn Roller", "çim ve yaprak toplama tırmığı saplı (3 adet paket)": "Lawn & Leaf Rake with Handle (3-Pack)",
    "çim ve yaprak toplama tırmığı sapsız (3 adet paket)": "Lawn & Leaf Rake Head (3-Pack)",
    "çanta tipi kapaklı kamp mangalı": "Briefcase Camping Grill with Lid", "maşınga kuzine soba": "Cast-Top Cooking Stove", "kamp – çadır – kuzine soba (fırınlı)": "Camping & Tent Cooking Stove (with Oven)",
    "portatif kamp – çadır – karavan sobası (mangal özellikli)": "Portable Camping, Tent & Caravan Stove (Grill Function)",
    "karavan elektrikli bisiklet ve hafif motosiklet taşıma aparatı psa uyumlu (ducato, boxer, jumper)": "Caravan E-Bike & Light Motorcycle Carrier, PSA Fit (Ducato, Boxer, Jumper)",
    "hitchmax – traktör 3 askı kolu için römork bağlantısı": "Hitchmax Trailer Hitch for Tractor 3-Point Linkage", "traktörle kütük yarma makinesi": "Tractor Log Splitter",
    "smartholder odun kapanı": "Smartholder Log Holder", "alet ve takım muhafaza kutusu": "Tool & Manual Storage Tube",
    # trimmer heads
    "kolay takmalı motorlu tırpan misina başlığı": "Easy-Fit Trimmer Head", "– 4 çıkışlı": "– 4 Lines", "stihl yan tipi tırpan uyumlu": "Stihl Side-Mount Fit",
    "stihl sırt tipi tırpan uyumlu": "Stihl Backpack Fit", "rulmanlı motorlu tırpan misina başlığı": "Bearing Trimmer Head", "kırılmaz motorlu tırpan başlığı": "Unbreakable Trimmer Head",
    "(kırılmaya karşı garantili)": "(Break-Proof Guarantee)", "husq uyumlu": "Husqvarna Fit", "motorlu tırpan başlığı yedek bıçaklar 9 adet": "Trimmer Head Spare Blades (9 pcs)",
    "profesyonel ayarlı koruyucu tırpan maskesi siperlik": "Professional Adjustable Trimmer Face Shield", "motorlu tırpan önlüğü profesyonel": "Professional Trimmer Apron",
    "motorlu tırpan önlüğü": "Trimmer Apron", "ot yatırma, desteleme, namlu yapma aparatı": "Grass Windrowing Attachment",
    "motorlu tırpanlar için fidan bitki koruma aparatı (universal)": "Sapling Guard for Brush Cutters (Universal)", "fıx kolay misina başlığı": "Fix Easy-Load Trimmer Head",
    "fix kolay misina başlığı": "Fix Easy-Load Trimmer Head", "teco tip başlık": "Teco Trimmer Head", "kolay başlık eko": "Easy Trimmer Head Eco", "kolay başlık": "Easy Trimmer Head",
    "sarmalı başlık burcu": "Trimmer Head Bushing", "uyumlu": "Fit",
    # generic words
    "seti": "Set", "set": "Set", "ve": "&", "ile": "with", "için": "for", "litre": "L", "litrelik": "L", "makinesi": "Machine", "makinası": "Machine",
    "makineleri": "Machines", "aleti": "Tool", "eko": "Eco", "universal": "Universal", "galvaniz": "Galvanized", "kadıoğlu": "", "nutmec5": "Nutmec5",
    "boost1900z": "Boost1900Z", "1900z": "Boost 1900Z", "5100z": "Boost 5100Z", "boost3200z": "Boost 3200Z", "boost500z": "Boost 500Z", "boost1900e": "Boost 1900E",
    "taşkıran": "Taskiran", "çıkçık": "Cikcik", "ufo": "UFO", "jet": "Jet", "4’lü": "4-Unit", "6’lı": "6-Unit", "3’lü": "3-Unit", "2’li": "2-Unit", "5’li": "5-Unit",
    "4’lü paket": "4-Pack", "ataşmanı": "Attachment", "ataşmanlı": "with Attachments", "3 ataşmanlı set": "Set with 3 Attachments", "+": "+",
    "klasik dikim bahçe – zeytinlik – fıstık için": "for Classic Orchards, Olive & Pistachio Groves", "extra –": "EXTRA –",
    "çelik halat takımı": "Steel Rope Kit", "hasat sapanı": "Harvest Sling",
}
PH = sorted(PHRASES.items(), key=lambda kv: -len(kv[0]))

PHRASES.update({
    "ceviz kurutma makinesi": "Walnut Dryer",
    "ceviz kurutma makineleri için ceviz karıştırıcı ataşman": "Walnut Mixer Attachment for Nut Dryers",
    "ceviz, badem, fındık ve kayısı çekirdeği": "Walnut, Almond, Hazelnut & Apricot Kernel",
    "elektrikli": "Electric", "vb.": "etc.", "şasi": "Chassis", "çap": "Diameter",
    "speedy ot ilaçlama makinesi kapağı ve fırçası": "Speedy Weed Sprayer Cover & Brush",
    "meyve bahçeleri ve bağlar için dal toplama ekipmanı": "Branch Collector for Orchards & Vineyards",
    "meyve bahçeleri ve bağlar için dal süpürme makinesi (traktör arkası fırça)": "Branch Sweeper for Orchards & Vineyards (Rear Brush)",
    "klasik dikim bahçe – zeytinlik – fıstık için duyargalı çapa makinesi": "Inter-row Cultivator for Classic Orchards, Olive & Pistachio Groves",
    "çizel ve kültivatörler için duyargalı çapa aparatı": "Inter-row Cultivator Attachment for Chisels & Cultivators",
    "mikserli ve rendeli tip profesyonel ceviz soyma makinesi": "Professional Grater Walnut Huller with Mixer",
    "mikserli sehpalı rendeli tip profesyonel ceviz soyma makinesi": "Professional Grater Walnut Huller with Mixer & Stand",
    "mikserli rendeli tip ceviz soyma makinesi": "Grater Walnut Huller with Mixer",
    "traktörle çalışan mikserli profesyonel ceviz soyma makinesi": "Tractor-Driven Professional Walnut Huller with Mixer",
    "mikserli ve bıçaklı tip 2 kat hızlı ceviz soyma makinesi": "Steel-Blade Walnut Huller with Mixer, 2× Speed",
    "hassas devir ayarlı rendeli tip sehpalı ceviz soyma makinesi": "Variable Speed Grater Walnut Huller with Stand",
    "hassas devir ayarlı bıçaklı tip sehpalı ceviz soyma makinesi": "Variable Speed Steel-Blade Walnut Huller with Stand",
    "hassas devir ayarlı bıçaklı tip ceviz soyma makinesi": "Variable Speed Steel-Blade Walnut Huller",
    "hassas devir ayarlı rendeli tip ceviz soyma makinesi": "Variable Speed Grater Walnut Huller",
    "rendeli tip sehpalı ceviz soyma makinesi": "Grater Walnut Huller with Stand",
    "bıçaklı tip sehpalı ceviz soyma makinesi": "Steel-Blade Walnut Huller with Stand",
    "bıçaklı tip ceviz soyma makinesi": "Steel-Blade Walnut Huller",
    "rendeli tip hobi ceviz soyma makinesi": "Grater Hobby Walnut Huller",
    "rendeli tip ceviz soyma makinesi": "Grater Walnut Huller",
    "fuji hassas devir ayarlı rendeli tip ceviz soyma makinesi": "Fuji Variable Speed Grater Walnut Huller",
})
PH = sorted(PHRASES.items(), key=lambda kv: -len(kv[0]))
TR_LOWER = str.maketrans({"I": "ı", "İ": "i"})

def _pat(k):
    body = "".join("[ıi]" if ch in "ıi" else re.escape(ch) for ch in k)
    return re.compile(r"(?<![\wçğıöşü])" + body + r"(?![\wçğıöşü])")
PATS = [(_pat(k), v) for k, v in PH]
TR_WORDS = re.compile(r"\b(makine\w*|aleti|ceviz|badem|fındık|fındik|soyma|kırma|ve|için|ile|çap|şasi|elektrikli|vb|ot|ilaçlama|adet|kayısı|çekirdeği|litre|tip|için)\b", re.I)
TR_CHARS = re.compile("[çğışöüÇĞİŞÖÜ]")

def special(tr):
    m = re.match(r"(BURSA\d+) (\d+) cm Genişlik (\d+) Disk (\d+) cm Disk Çapı (\d+) kg X Tipi Profesyonel Diskaro", tr)
    if m:
        a, w, n, d, kg = m.groups()
        return f"{a} X-Type Professional Disc Harrow, {w} cm Width, {n} × {d} cm Discs, {kg} kg"
    return None

def translate(tr):
    sp = special(tr)
    if sp: return sp
    src = re.sub(r"([A-Z0-9])-(?=[A-ZÇĞİÖŞÜ][a-zçğıöşü])", r"\1 – ", tr)
    s = " " + src.translate(TR_LOWER).lower() + " "
    for rx, v in PATS:
        s = rx.sub(" " + v + " " if v else " ", s)
    s = s.replace("ı", "i")
    s = re.sub(r"\s+", " ", s).strip(" –-")
    s = re.sub(r"\(\s+", "(", s); s = re.sub(r"\s+\)", ")", s); s = s.replace(" ,", ",")
    # restore model codes / brand casing from the source
    src_tokens = {}
    for t in re.findall(r"[A-Za-zÇĞİÖŞÜçğıöşü0-9\.\-/]+", src):
        if re.search(r"[A-Z]{2,}", t) or (re.search(r"\d", t) and re.search(r"[A-Z]", t)):
            src_tokens[t.lower().replace("ı","i").replace("İ","i")] = t
    def fix(m):
        w = m.group(0)
        if w.lower() in src_tokens: return src_tokens[w.lower()]
        if w.lower() in SMALL: return w.lower()
        return w[0].upper() + w[1:]
    s = re.sub(r"[A-Za-z0-9][A-Za-z0-9\.\-/]*", fix, s)
    s = re.sub(r"(\d),(\d)", r"\1.\2", s)
    s = re.sub(r"(\d) (cm|mm) X (\d)", r"\1 \2 × \3", s)
    s = re.sub(r"(\d) -(Egg|Compartment)", r"\1-\2", s)
    s = re.sub(r"(\d+) ?[Vv]\b", r"\1V", s) if re.search(r"\d ?v\b", s, re.I) else s
    s = re.sub(r"\bKw\b|\bkw\b", "kW", s)
    s = s.replace("Hp)", "hp)").replace("Vb.", "etc.").replace("STHIL", "Stihl").replace("Oleo-mac", "Oleo-Mac")
    s = re.sub(r"\(([^)]+)\) Fit$", r"(\1 Fit)", s)
    s = re.sub(r"(\d) l\b", r"\1 L", s)
    return s

SMALL = {"with","for","of","and","pcs","t","m","kg","cm","cc"}

def category(idx):
    for path, cats, rx in RULES:
        if idx & cats:
            return path
    return "Other Machines"

def slugify(s):
    s = s.lower().translate(str.maketrans("çğıöşü", "cgiosu"))
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:90]

SHORT = {
    "Walnut Hullers": "Removes the green husk from fresh walnuts quickly and cleanly. Built in Turkey; spare parts and remote support available.",
    "Almond Hullers": "Separates the hull from fresh almonds for growers and processing plants.",
    "Hazelnut Threshers": "Separates hazelnuts from their husks after harvest.",
    "Pistachio Hullers": "Removes the outer skin from fresh pistachios.",
    "Nut Dryers": "Dries walnuts, hazelnuts and almonds evenly to safe storage moisture.",
    "Sorting & Grading": "Separates empty, rotten or shell pieces and grades nuts by size for better prices.",
    "Nut Crackers": "Cracks walnuts, almonds and hazelnuts with high whole-kernel yield.",
    "Plant Units & Conveyors": "Conveyors, hoppers and units for walnut and almond processing lines.",
}
def short_desc(cat, name):
    leaf = cat.split(" > ")[-1]
    base = SHORT.get(leaf, f"{leaf} from Huskron, manufactured in Turkey.")
    return base

def main():
    rows = []
    for line in open("raw.tsv", encoding="utf-8"):
        sku, tr, price, img, cats, stock = line.rstrip("\n").split("\t")
        price = float(price)
        if sku == "C1HEDIYE":
            continue  # free gift item on kadmec, not a product to sell
        idx = {int(c) for c in cats.split(",") if c != ""}
        cat = category(idx)
        en = translate(tr)
        usd = round(price / RATE) if price else 0
        quote = (usd == 0) or (usd > ONLINE_LIMIT)
        rows.append({
            "Type": "simple", "SKU": sku, "Name": en, "Published": 1, "Is featured?": 0,
            "Visibility in catalog": "visible", "Short description": short_desc(cat, en), "Description": "",
            "In stock?": 1, "Backorders allowed?": 0, "Regular price": usd if usd else "",
            "Categories": cat, "Tags": "quote-only" if quote else "online",
            "Images": IMG_BASE + img if img else "", "Meta: huskron_quote_only": "yes" if quote else "no",
            "Meta: huskron_source_name_tr": tr, "Meta: huskron_price_try": price,
        })
    cols = list(rows[0].keys())
    with open("huskron-products-en.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
    online = sum(r["Meta: huskron_quote_only"] == "no" for r in rows)
    print(f"{len(rows)} products, {online} online, {len(rows)-online} quote-only")
    from collections import Counter
    for c, n in sorted(Counter(r["Categories"] for r in rows).items()):
        print(f"  {n:3d}  {c}")
    left = [r["Name"] for r in rows if TR_WORDS.search(r["Name"]) or TR_CHARS.search(r["Name"])]
    print("names with Turkish left:", len(left))
    for n in left: print("   ", n)

if __name__ == "__main__":
    main()
