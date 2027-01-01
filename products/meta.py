"""Head texts shared by every generator (home, catalogue, information pages, Turkish pass):
title without the brand suffix when it would be too long, descriptions of at most DESC_MAX characters, share image tags."""
import html, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "i18n"))
import dk
from cats_i18n import intro as cat_intro
from kargo_tr import ESIK, KARGO_TL, GENEL
TITLE_LIMIT, DESC_MAX, SUFFIX = 65, 160, " | Huskron"
BRAND_IMG = "https://huskron.com/og-image.jpg"   # 1200 × 630, the inside of a 350 L huller drum

def fit_title(t):
    """The name is never cut: a long title only loses " | Huskron"."""
    return t[:-len(SUFFIX)] if len(t) > TITLE_LIMIT and t.endswith(SUFFIX) else t

def first_fit(options):
    """First text that fits; the options go from the full text to the shortest one."""
    options = [re.sub(r"\s{2,}", " ", o).strip() for o in options]
    ok = next((o for o in options if len(o) <= DESC_MAX), None)
    assert ok, f"meta description over {DESC_MAX} characters: {options[-1]}"
    return ok

# Product descriptions: end with a whole sentence, else at a clause, else the text in HAND; never "…".
DESC_MIN = 70
_ABBR = set("""m mm cm km kg g l ml hp cv ch vb vs st nr no n nº art max min maks approx env ca aprox máx mín máks sn dk dak saat örn ör bkz yakl
т г м см мм кг л ч мин макс сек шт др пр руб об руб ок напр прибл uu ee inc ltd std ref pcs pz""".split())
def _sentence_ends(s):
    for m in re.finditer(r"[.!?؟](?=\s|$)", s):
        w = re.split(r"[\s(/·.]", s[:m.start()])[-1].lower()
        # "env. 600", "UFO vb. x" go on; "220 V. Separa" ends (a unit after a figure, then a capital letter)
        if m.group(0) == "." and m.end() < len(s) and ((w in _ABBR or re.fullmatch(r"[^\W\d]", w)) and not re.search(r"\d\s?[^\W\d]+[³²]?(?:/[^\W\d]+)?$", s[:m.start()]) or not re.match(r"\s+[^\W_a-zа-яçğışöüàâéèêîôûñ]", s[m.end():])): continue
        yield m.end()
_LIST = re.compile(r"[,،:].*[,،]|\s(?:and|or|y|e|o|u|et|ou|ed|od|ve|veya|ya da|и|или|أو)\s|\sو", re.I | re.S)
_EXTRA = re.compile(r", (?:con|avec|pensada|lista|listo|juego completo|prête|à la place)\s", re.I)
_OPEN = re.compile(r"(?:için|ile|olan|gibi|ve|:\s[^.,]*)$", re.I)
# Hand-written endings where the source text has no clean stop within DESC_MAX (long part lists, one-sentence texts).
HAND = {
("es", "BOOST3200Z"): "Separadora profesional de nueces vacías y podridas Boost 3200Z para líneas de proceso: cinta de alimentación integrada y ajuste preciso del aire.",
("es", "cikcik"): "Punzón Cikcik para sacar el grano de nuez: pequeña herramienta manual para extraer el grano de la cáscara partida.",
("es", "HMXS1"): "Juego de recambio de gancho y gomas para vareadoras de aceitunas HMX y EMR400: un gancho de cosecha, dos fundas de goma y dos tornillos de montaje.",
("es", "KHMY6HM"): "Kit de cable de acero para el vibrador de árboles Vibrope Master: 10 m de cable de 8 mm, cuatro sujetacables, dos protectores y un soporte en U.",
("es", "KHMY6HS"): "Kit completo de cable de acero para el vibrador de árboles Vibrope: 10 m de cable de 8 mm, sujetacables, protectores, conector, gancho de grúa y eslinga.",
("es", "KHMY6HX"): "Kit completo de cable de acero para Vibrope X y Vibrope Eco: 10 m de cable de 8 mm, cuatro sujetacables, dos protectores, gancho de grúa y eslinga.",
("es", "KDM600"): "Capamatik, accesorio intercepas para chisels y cultivadores: cuchilla de 50 cm guiada por palpador que trabaja entre árboles.",
("es", "KDR101S"): "Intercepas rotativo ROTO con desbrozadora para tractor KDR203: un solo chasis con palpador para labrar en primavera y controlar la hierba.",
("es", "KDMSETYAP2"): "Configure su máquina sobre el chasis portaherramientas KDM505 de un cilindro: elija desbrozadora, barredora de ramas o cepillos.",
("es", "KSP1"): "Soporte de descarga de uva KSP1 con tolva de acero inoxidable para estrujadoras de las series DM, SM, DEN y P.",
("es", "UFO4U"): "Cabezal de desbrozadora UFO 4 de montaje fácil, 4 hilos, universal para máquinas de 1,8 CV o más.",
("es", "NG7"): "Ponedero colgante NG7 para gallinas, de plástico ABS y PP, con cámara de rodadura que lleva los huevos a un compartimento aparte.",
("fr", "NUTMEC1"): "Convoyeur de vidange qui vide deux séchoirs silos à fruits à coque des séries 5200 ou 6500 sur une bande modulaire de 6,5 m.",
("fr", "cikcik"): "Pique à cerneaux de noix Cikcik : petit outil manuel pour extraire les cerneaux des coques cassées.",
("fr", "KHMY6HM"): "Kit câble acier pour secoueur d’arbres Vibrope Master : 10 m de câble acier de 8 mm, quatre serre-câbles, deux protège-câbles et un étrier en U.",
("fr", "KHMY6HMS"): "Kit câble complet pour Vibrope Master : 10 m de câble acier de 8 mm, serre-câbles, protège-câbles, étrier en U, crochet de levage et élingue polyester.",
("fr", "KHMY6HX"): "Kit câble acier complet pour Vibrope X et Vibrope Eco : 10 m de câble de 8 mm, 4 serre-câbles, 2 protège-câbles, crochet et élingue polyester.",
("fr", "KDMSETYAP"): "Composez votre intercep Eco : un châssis à palpeur de 160–260 cm de portée, équipé de disques, buttoirs, lames de désherbage ou charrue.",
("fr", "ROTOSETYAP"): "Composez votre intercep ROTO : un châssis à palpeur de 160–260 cm de portée, équipé de disques, buttoirs, lames ou charrue.",
("fr", "ON1"): "Tablier de débroussaillage ON1 pour le travail à la débroussailleuse : une protection avant résistante qui arrête l’herbe et les débris projetés.",
("ru", "YC300HER412"): "Набор для борьбы с сорняками: тракторный аппликатор NANO с антикапельным клапаном и дисковый опрыскиватель Micron Herbi-412 с баком 12 л.",
("it", "cikcik"): "Estrattore di gherigli di noce Cikcik: piccolo attrezzo manuale per estrarre i gherigli dai gusci rotti.",
("it", "KHMY6HM"): "Kit fune d’acciaio per lo scuotitore Vibrope Master: 10 m di fune d’acciaio da 8 mm, quattro morsetti, due protezioni per fune e una staffa a U.",
("it", "KHMY6HMSA"): "Kit a doppia fascia per la raccolta per il Vibrope Master: fasce da 3 t × 5 m e 3 t × 2 m con due morsetti e un gancio.",
("it", "KHMY6HX"): "Kit fune d’acciaio completo per Vibrope X e Vibrope Eco: 10 m di fune da 8 mm, quattro morsetti, due protezioni, gancio da gru e fascia in poliestere.",
("it", "KDMSETYAP2"): "Allestite la vostra macchina sul telaio portattrezzi KDM505 a un cilindro: testate falcianti, spazzole per sarmenti o testate a spazzola.",
("it", "YC300HER412"): "Set per diserbo: applicatore NANO antigoccia per trattore più irroratrice a disco CDA Micron Herbi-412 con serbatoio da 12 L.",
("it", "KE100"): "KE100 set griglia diraspatrice per pigiatrici per uva Grifo serie P: griglia in acciaio inox e cassetta in plastica alimentare.",
("it", "T.DB.101"): "Testina per decespugliatore a carica rapida con attacco Stihl 40/2: la UFO 4 Jet Fix accoglie filo pretagliato in quattro uscite.",
("tr", "KHMY6HS"): "Vibrope ağaç silkeleme makinesi için tam çelik halat takımı: 10 m 8 mm halat, klipsler, koruyucular, bağlantı parçası, vinç kancası ve polyester sapan.",
}
def _balanced(t): return t.count("(") == t.count(")") and t.count("«") == t.count("»")
def product_desc(s, l, sku):
    s = re.sub(r"\s+", " ", s).strip()
    if l == "es": s = re.sub(r"\by (?=h?i(?!e))", "e ", s)   # "punta e inserto"
    if len(s) <= DESC_MAX: return s
    ends = [e for e in _sentence_ends(s) if DESC_MIN <= e <= DESC_MAX and _balanced(s[:e])]
    if ends: return s[:ends[-1]]
    def clause(pat):
        return [m.start() for m in re.finditer(pat, s) if DESC_MIN <= m.start() < DESC_MAX and _balanced(s[:m.start()])]
    cuts = clause(r"\s?[;؛](?=\s)") or clause(r"\s[–—](?=\s)")
    if not cuts:   # a comma only where the rest of the sentence is an extra detail, never inside a list ("discs, ridgers or blades")
        stops = [*_sentence_ends(s), len(s)]
        rest = lambda c: s[c:next(e for e in stops if e > c)]
        cuts = [c for c in clause(r"[,،](?=\s)") if (_EXTRA.match(rest(c)) or not (_LIST.search(rest(c)) or _OPEN.search(s[:c])))
                and c - max([0] + [e for e in stops if e < c]) >= 25]
    if cuts: return s[:cuts[-1]].rstrip() + "."
    ends = [e for e in _sentence_ends(s) if 45 <= e < DESC_MIN and _balanced(s[:e])]   # a short first sentence is better than a cut one
    if ends: return s[:ends[-1]]
    assert (l, sku) in HAND, f"{l} {sku}: no clean stop within {DESC_MAX} characters, add a text to HAND: {s}"
    return HAND[l, sku]

def brand_alt(l): return f"Huskron – {dk.PAGE[l]['inside']}"

def share(img, alt):
    """og:image with its description; the X (Twitter) card reads the same tags."""
    size = '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">' if img == BRAND_IMG else ""
    return f'<meta property="og:image" content="{html.escape(img)}">{size}<meta property="og:image:alt" content="{html.escape(alt)}">'

# Rule (2026-12-29): a description that states a price also states its shipping / VAT condition. When space is short the
# introduction gets shorter; if that is not enough, price and condition leave together. Checked by tools/predeploy_check.py.
SHORT_NOTE = {"en": "Shipping not included.", "es": "Envío no incluido.", "fr": "Hors livraison.", "ar": "الشحن غير مشمول.", "ru": "Без доставки.", "it": "Spedizione esclusa."}
SHORT_INTRO = {   # used only where the full introduction leaves no room
"Nut Dryers": {
  "en": "Tray, cabinet, silo and multi-layer dryers for walnuts, hazelnuts and almonds.",
  "es": "Secadoras de bandejas, de armario, de silo y multinivel para nueces, avellanas y almendras.",
  "fr": "Séchoirs à claies, armoires, silos et multi-étages pour noix, noisettes et amandes.",
  "ar": "مجففات بالصواني والخزائن والصوامع ومتعددة الطوابق للجوز والبندق واللوز.",
  "ru": "Лотковые, шкафные, силосные и многоярусные сушилки для грецкого ореха, фундука и миндаля.",
  "it": "Essiccatoi a vassoi, ad armadio, a silo e multipiano per noci, nocciole e mandorle."},
"Walnut Hullers": {
  "es": "Peladoras de nueces de ralladores, de cuchillas y de doble tambor, desde 40 L hasta modelos continuos para plantas.",
  "it": "Smallatrici per noci a grattugie, a lame e a doppio tamburo, da 40 L ai modelli continui per impianti.",
  "tr": "Rendeli, bıçaklı ve çift tamburlu ceviz soyma makineleri; 40 litreden tesis ölçeğine."},
"Sorting & Grading": {"tr": "Boş ve çürük ceviz ayırma, tamburlu boylama ve temizleme makineleri.",
  "es": "Separadoras de nueces vacías y podridas, calibradoras de tambor y equipos de limpieza."},
"Tree Shakers": {
  "fr": "Secoueurs à câble sur prise de force du tracteur pour la récolte des noix, amandes, pistaches et olives.",
  "tr": "Ceviz, badem, antep fıstığı ve zeytin için kuyruk milinden çalışan halatlı silkeleme makineleri."},
"Camping Stoves & Grills": {"tr": "Çanta tipi mangal, kamp ve çadır için portatif sobalar, ev ve atölye için döküm üstlü kuzine."},
"Inter-row Cultivators": {"tr": "Sıra aralarındaki otu ilaçsız temizleyen, duyargalı çapa makineleri."},
"Nut Crackers": {"tr": "Ceviz kırma el aletleri, elektrikli makineler ve komple kırma hatları."},
"Olive Harvesters": {"tr": "Zeytini titreşimle düşüren silkeleme aparatları ve makinenin ağırlığını omuzdan alan askılar."},
"Poultry Equipment": {"tr": "Kuluçka makineleri, civciv ısıtıcıları, folluk, kapı ve fanlar."},
"Spare Parts & Accessories": {"tr": "Soyma, pres ve ilaçlama makineleri için rende, file ve nozullar."},
"Harvest Spare Parts": {"tr": "Vibrope ve HMX silkeleme makineleri için halat, sapan ve kancalar."},
"Lawn Tools": {"tr": "Çim havalandırma ve bastırma silindirleri, yaprak toplama tırmıkları."},
"Weed Sprayers": {"tr": "NANO ve HERBA ot ilaçlama aparatları, ilaçlama makineleri, nozullar."},
}
def category_desc(full, intro, frm, l, leaf):
    """full: the complete text; then the short shipping note, then the short introduction; last: no price and no note."""
    if l == "tr": return full   # prices and shipping texts change in tools/tl_pass.py; tr_desc() runs there
    i = full.index(intro) + len(intro); models = full[i:].split(". ")[0].strip() + "."
    short = SHORT_INTRO.get(leaf, {}).get(l, intro)
    return first_fit([full, f"{intro} {models} {SHORT_NOTE[l]}", f"{short} {models} {SHORT_NOTE[l]}", intro, short])

_TL = lambda n: f"{n:,}".replace(",", ".") + " TL"
TR_RULE = f"Kargo {_TL(ESIK)} ve üzeri ürünlerde dahil, altındaki her ürün çeşidi için {_TL(KARGO_TL)}."
TR_FROM = re.compile(r"(.+?) (\d+ model), ([\d.,]+ TL)’den başlayan havale fiyatlarıyla\. (KDV .+)")
def tr_desc(d, cheap=False):
    """Turkish descriptions after the TL pass: same facts, shorter words. cheap: the category lists a product under ESIK,
    so "KDV ve kargo dahil" would be wrong whatever its lowest machine price is."""
    if len(d) <= DESC_MAX and not (cheap and "KDV ve kargo dahil" in d): return d
    if GENEL in d: return first_fit([d, d.replace(GENEL, TR_RULE), d.replace(GENEL, TR_RULE).replace("Sepete ekleyin; fiyatlara", "Fiyatlara")])
    price = lambda p, c: f"Havale fiyatı {p}’den, " + (f"KDV dahil; {_TL(ESIK)} altı her ürün çeşidine {_TL(KARGO_TL)} kargo." if cheap or _TL(ESIK) in c else "KDV ve kargo dahil.")
    m = TR_FROM.fullmatch(d)
    if not m:   # homepage
        h = re.fullmatch(r"(.+?) ([\d.,]+ TL)’den başlayan havale fiyatlarıyla\. Online sipariş, (KDV .+?\.) (Anahtar teslim hatlar)\.", d)
        assert h, f"no short form for: {d}"
        lines = f"{h[1]}, {h[4].lower()}."   # a longer amount (kuruş, six digits) drops the turnkey lines, then the price with its condition; the last text never changes length
        return first_fit([d, f"{lines} {price(h[2], h[3])}", f"{h[1]}. {price(h[2], h[3])}", lines])
    intro, n, p, c = m.groups(); clause = intro.split(";")[0].rstrip(".") + "."
    short = next((v["tr"] for k, v in SHORT_INTRO.items() if "tr" in v and cat_intro(k, "tr") == intro), clause)
    return first_fit([f"{intro} {n}. {price(p, c)}", f"{intro} {price(p, c)}", f"{short} {n}. {price(p, c)}", f"{short} {price(p, c)}", intro, short])
