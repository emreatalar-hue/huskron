"""Texts and assets of the "Dökümhane" (foundry) design, 2026-12-24.
HOME: new homepage strings (English text in index.html -> translation); applied by i18n/build.py after the numbered tables.
PAGE: strings used by products/build_catalog.py and pages/build_pages.py.
CUT: transparent machine cut-outs in /images/dk/ (c-<name>.webp) and the tile tone each one reads best on.
HERO: background photo of a category page (product photo file, or dk:<name> for /images/dk/<name>.webp)."""
_L = ("es", "fr", "ar", "ru", "it", "tr")
_H = {
"Steel with": ("Acero con", "De l’acier", "فولاذ", "Сталь", "Acciaio", "Dişli"),
"teeth": ("dientes", "qui mord", "بأنياب", "с зубами", "che morde", "çelik"),
"Walnut hullers, nut dryers, graders and crackers built in Turkey for family orchards and full processing plants. This is the inside of a 350-litre drum.": (
 "Peladoras de nueces, secadoras, calibradoras y partidoras fabricadas en Turquía para la finca familiar y para plantas completas. Este es el interior de un tambor de 350 litros.",
 "Écaleuses à noix, séchoirs, calibreuses et casse-noix fabriqués en Turquie, du verger familial à l’usine complète. Vous voyez ici l’intérieur d’un tambour de 350 litres.",
 "آلات تقشير الجوز ومجففات المكسرات وآلات التدريج والكسارات، تُصنع في تركيا للبساتين العائلية والمصانع الكاملة. ما ترونه هنا هو داخل أسطوانة سعتها 350 لترًا.",
 "Машины для очистки грецкого ореха, сушилки, калибраторы и орехоколы. Производство — Турция: для семейного сада и для целого завода. На фото — барабан на 350 литров изнутри.",
 "Smallatrici per noci, essiccatoi, calibratrici e schiaccianoci costruiti in Turchia, dal frutteto di famiglia all’impianto completo. Questo è l’interno di un tamburo da 350 litri.",
 "Yeşil kabuk soymadan boş ceviz ayırmaya ve boylamaya: aile bahçesi için de komple tesis için de Türkiye’de üretilen makineler. Fotoğrafta 350 litrelik bir tamburun içini görüyorsunuz."),
"Menu": ("Menú", "Menu", "القائمة", "Меню", "Menu", "Menü"),
"1,350 litres, non-stop": ("1.350 litros, sin parar", "1 350 litres, sans arrêt", "1,350 لترًا بلا توقف", "1 350 литров без остановки", "1.350 litri, senza sosta", "1.350 litre, hiç durmadan"),
"The Magnum 3 hulls continuously with twin horizontal drums: the outer drum strips the green husk while a second drum rotates inside it. Filled, it holds about 600–700 kg of walnuts.": (
 "La Magnum 3 pela en continuo con dos tambores horizontales: el exterior arranca la cáscara verde mientras un segundo tambor gira en su interior. Llena, contiene unos 600–700 kg de nueces.",
 "La Magnum 3 écale en continu avec deux tambours horizontaux : le tambour extérieur arrache le brou pendant qu’un second tambour tourne à l’intérieur. Pleine, elle contient environ 600 à 700 kg de noix.",
 "تقشّر Magnum 3 الجوز باستمرار بأسطوانتين أفقيتين: تنزع الأسطوانة الخارجية القشرة الخضراء بينما تدور أسطوانة ثانية بداخلها. تتسع عند امتلائها لنحو 600–700 كغ من الجوز.",
 "Magnum 3 очищает орех непрерывно, двумя горизонтальными барабанами: наружный снимает зелёную кожуру, а внутри него вращается второй. При полной загрузке вмещает около 600–700 кг ореха.",
 "La Magnum 3 smalla in continuo con due tamburi orizzontali: quello esterno stacca il mallo mentre un secondo tamburo ruota al suo interno. Piena, contiene circa 600–700 kg di noci.",
 "Magnum 3, iki yatay tamburla ara vermeden soyar: dış tambur yeşil kabuğu alırken içinde ikinci bir tambur döner. Dolu tambur yaklaşık 600–700 kg ceviz alır."),
"View Magnum 3": ("Ver la Magnum 3", "Voir la Magnum 3", "شاهدوا Magnum 3", "Смотреть Magnum 3", "Vedi la Magnum 3", "Magnum 3’ü incele"),
"Five steps, tree to kernel": ("Cinco pasos, del árbol al grano", "Cinq étapes, de l’arbre au cerneau", "خمس خطوات من الشجرة إلى اللب", "Пять шагов: от дерева до ядра", "Cinque passi, dall’albero al gheriglio", "Beş adımda ağaçtan iç cevize"),
"We equip the whole plant": ("Equipamos la planta entera", "Nous équipons toute l’usine", "نجهّز لكم المصنع بالكامل", "Оснащаем весь цех", "Realizziamo l’impianto completo", "Tesisin tamamını kuruyoruz"),
"Tell us your tonnage": ("Díganos sus toneladas", "Donnez-nous votre tonnage", "أخبرونا بكمية إنتاجكم", "Укажите свой тоннаж", "Diteci le vostre tonnellate", "Tonajınızı söyleyin"),
"Inside the Master 350 drum: steel graters and the toothed mixer blade": ("Interior del tambor de la Master 350: ralladores de acero y pala mezcladora dentada", "Intérieur du tambour de la Master 350 : râpes en acier et pale de mélangeur dentée", "داخل أسطوانة Master 350: مبارد فولاذية وشفرة خلاط مسننة", "Барабан Master 350 изнутри: стальные тёрки и зубчатая лопасть мешалки", "Interno del tamburo della Master 350: grattugie in acciaio e pala del miscelatore dentata", "Master 350 tamburunun içi: çelik rendeler ve dişli mikser kanadı"),
"Magnum 3 with its hood open: the long horizontal hulling drum": ("Magnum 3 con la tapa abierta: el largo tambor horizontal de pelado", "Magnum 3 capot ouvert : le long tambour d’écalage horizontal", "Magnum 3 وغطاؤها مفتوح: أسطوانة التقشير الأفقية الطويلة", "Magnum 3 с открытой крышкой: длинный горизонтальный барабан", "Magnum 3 con il cofano aperto: il lungo tamburo orizzontale di smallatura", "Kapağı açık Magnum 3: uzun yatay soyma tamburu"),
"A finished plant: a row of MX20E multi-layer dryers inside a steel hall": ("Planta terminada: una fila de secadoras multicapa MX20E en una nave de acero", "Usine terminée : une rangée de séchoirs multi-étages MX20E dans un bâtiment en acier", "مصنع مكتمل: صف من مجففات MX20E متعددة الطبقات داخل قاعة فولاذية", "Готовый цех: ряд многоярусных сушилок MX20E в стальном ангаре", "Impianto finito: una fila di essiccatoi multistrato MX20E in un capannone in acciaio", "Tamamlanmış tesis: çelik holde sıralı MX20E katlı kurutma makineleri"),
"Huskron is a brand of Batı Teknoloji and a dealer of Kadıoğlu Makine.": ("Huskron es una marca de Batı Teknoloji y distribuidor de Kadıoğlu Makine.", "Huskron est une marque de Batı Teknoloji et revendeur de Kadıoğlu Makine.", "Huskron علامة تجارية تابعة لشركة Batı Teknoloji وموزّع لشركة Kadıoğlu Makine.", "Huskron — бренд компании Batı Teknoloji и дилер Kadıoğlu Makine.", "Huskron è un marchio di Batı Teknoloji e rivenditore di Kadıoğlu Makine.", "Huskron, bir Batı Teknoloji markasıdır ve Kadıoğlu Makine bayisidir."),
}
HOME = {l: {k: v[i] for k, v in _H.items()} for i, l in enumerate(_L)}
_P = {
"inside": ("Inside the drum", "Dentro del tambor", "Dans le tambour", "داخل الأسطوانة", "Внутри барабана", "Dentro il tamburo", "Kazanın içi"),
"h1": ("Grater wall", "Pared de ralladores", "Paroi de râpes", "جدار المبارد", "Стенка из тёрок", "Parete di grattugie", "Rendeli duvar"),
"d1": ("The drum is lined with 1.2 mm ST37 steel graters that strip the green husk.", "El tambor está revestido con ralladores de acero ST37 de 1,2 mm que arrancan la cáscara verde.", "Le tambour est garni de râpes en acier ST37 de 1,2 mm qui arrachent le brou.", "الأسطوانة مبطنة بمبارد من فولاذ ST37 بسماكة 1.2 مم تنزع القشرة الخضراء.", "Барабан выложен тёрками из стали ST37 толщиной 1,2 мм: они снимают зелёную кожуру.", "Il tamburo è rivestito di grattugie in acciaio ST37 da 1,2 mm che staccano il mallo.", "Kazanın içi, yeşil kabuğu alan 1,2 mm ST37 çelik rendelerle kaplıdır."),
"h2": ("Mixer blade", "Pala mezcladora", "Pale de mélangeur", "شفرة الخلاط", "Лопасть мешалки", "Pala del miscelatore", "Karıştırıcı kanadı"),
"d2": ("The mixer keeps the load turning, which matters more as batch weight increases.", "El mezclador mantiene la carga en movimiento, algo tanto más importante cuanto más pesa el lote.", "Le mélangeur maintient la charge en mouvement : plus le lot est lourd, plus cela compte.", "يُبقي الخلاط الكمية في حركة، وتزداد أهمية ذلك كلما زاد وزن الدفعة.", "Мешалка постоянно ворошит орех — чем тяжелее загрузка, тем это важнее.", "Il miscelatore tiene il carico in movimento: più il lotto è pesante, più questo conta.", "Karıştırıcı yükü sürekli çevirir; parti ağırlaştıkça bunun önemi artar."),
"photos": ("Photos", "Fotos", "Photos", "صور", "Фото", "Foto", "Fotoğraflar"),
}
PAGE = {l: {k: v[i] for k, v in _P.items()} for i, l in enumerate(("en",) + _L)}
# sku: (file, tone) – tone a = amber tile, d = charcoal tile
CUT = {"CKS40": ("cks40", "a"), "CKS100": ("cks100", "a"), "CKS90D": ("cks90d", "a"), "CKS130180EKO": ("eko180", "a"), "CKS90160": ("cks90160", "a"),
       "1300E": ("d1300", "a"), "Master350": ("master", "d"), "Master350S": ("m350s", "d"), "Nutmec180": ("n180", "d"), "Nutmec280ED2": ("ed2", "d"),
       "PRE3": ("pre3", "d"), "MAGNUM3": ("magnum", "d"), "C200E": ("c200", "d"), "CKK50": ("ckk50", "a"), "HM600": ("vibrope", "a"), "HM600EKO": ("veko", "a"),
       "HM600M": ("vm", "a"), "HM600X": ("vx", "a"), "HM600V": ("vega", "a"), "CKAPRO1": ("line", "d")}
# headline figure behind the machine (from the product's own specification sheet)
BIG = {"CKS40": "40 L", "CKS100": "100 L", "CKS130180EKO": "180 L", "CKS90160": "180 L", "1300E": "1300 L", "Master350": "350 L", "Master350S": "350 L",
       "Nutmec180": "190 L", "Nutmec280ED2": "280 L", "MAGNUM3": "1350 L"}
# pixel sizes of the cut-outs (width, height)
SIZE = {"c200": (698, 643), "ckk50": (302, 555), "cks100": (523, 752), "cks40": (436, 623), "cks90160": (460, 625), "cks90d": (502, 682), "d1300": (647, 731), "ed2": (702, 409), "eko180": (548, 728), "line": (823, 415), "m350s": (782, 567), "magnum": (728, 685), "master": (733, 668), "n180": (762, 364), "pre3": (620, 663), "vega": (862, 829), "veko": (730, 385), "vibrope": (876, 708), "vm": (519, 666), "vx": (642, 793)}
# advance widths (em) of the 900 display fonts, used to fit the giant code on product pages
WIDTH = {'en': {'A': 0.478, 'B': 0.472, 'C': 0.49, 'D': 0.495, 'E': 0.408, 'F': 0.406, 'G': 0.493, 'H': 0.485, 'I': 0.23, 'J': 0.453, 'K': 0.496, 'L': 0.402, 'M': 0.745, 'N': 0.543, 'O': 0.496, 'P': 0.47, 'Q': 0.496, 'R': 0.477, 'S': 0.474, 'T': 0.419, 'U': 0.487, 'V': 0.494, 'W': 0.8, 'X': 0.471, 'Y': 0.465, 'Z': 0.418, '0': 0.507, '1': 0.274, '2': 0.49, '3': 0.504, '4': 0.511, '5': 0.515, '6': 0.498, '7': 0.485, '8': 0.5, '9': 0.499, ' ': 0.22, '.': 0.25, '-': 0.446}, 'ru': {'A': 0.463, 'B': 0.44, 'C': 0.468, 'D': 0.469, 'E': 0.395, 'F': 0.389, 'G': 0.473, 'H': 0.48, 'I': 0.216, 'J': 0.216, 'K': 0.462, 'L': 0.361, 'M': 0.582, 'N': 0.481, 'O': 0.472, 'P': 0.421, 'Q': 0.472, 'R': 0.452, 'S': 0.408, 'T': 0.404, 'U': 0.472, 'V': 0.464, 'W': 0.645, 'X': 0.446, 'Y': 0.446, 'Z': 0.404, '0': 0.439, '1': 0.383, '2': 0.398, '3': 0.411, '4': 0.455, '5': 0.417, '6': 0.438, '7': 0.409, '8': 0.442, '9': 0.437, ' ': 0.126, '.': 0.247, '-': 0.343}}
def width(s, lang):
    w = WIDTH["ru" if lang == "ru" else "en"]
    return sum(w.get(c, .5) for c in s.upper())
