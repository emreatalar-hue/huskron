"""Company details (Emre, 2026-12-24): Huskron is a brand of Batı Teknoloji and a dealer of Kadıoğlu Makine.
Source of the details: https://www.batiteknoloji.com/iletisim (read 2026-12-24)."""
UNVAN = "Batı Teknoloji Elektronik Ticaret Limited Şirketi"
ADRES = "Mansuroğlu Mah. 288 Sokak No: 31A, Bayraklı, İzmir"
TEL, TEL_HREF = "+90 850 303 1 456", "+908503031456"
EPOSTA = "destek@batiteknoloji.com"
VERGI_NO = "1500913157"
# Legal notice (6563 m.3): to be supplied by Emre. Empty values are never printed; fill one in and it appears in the company
# block of the contact pages and in the Turkish legal documents (pages/yasal_tr.py). Never guess these.
MERSIS = ""      # MERSİS number, 16 digits
KEP = ""         # registered e-mail (KEP) address
ODA = ""         # chamber of commerce the company is registered with, e.g. "İzmir Ticaret Odası"
ODA_URL = ""     # https:// address of the chamber (optional)
ETBIS_URL = ""   # https:// ETBİS verification address of the site (optional, Turkish pages only)
TESLIM_GUN = 30  # latest delivery inside Türkiye, days after the order reaches us (MSY m.16 maximum; shorten if Emre gives a shorter time)
COUNTRY = {"en": "Turkey", "es": "Turquía", "fr": "Turquie", "ar": "تركيا", "ru": "Турция", "it": "Turchia", "tr": "Türkiye"}
LD = {"@type": "Organization", "name": UNVAN, "alternateName": "Batı Teknoloji", "url": "https://www.batiteknoloji.com/", "taxID": VERGI_NO, "telephone": TEL_HREF, "email": EPOSTA,
      "address": {"@type": "PostalAddress", "streetAddress": "Mansuroğlu Mah. 288 Sokak No: 31A", "addressLocality": "Bayraklı", "addressRegion": "İzmir", "addressCountry": "TR"}}
# heading, sentence, labels: company, address, phone, e-mail, tax office and number, hours + hours text
X = {
"en": ("Company details", "Huskron is a brand of Batı Teknoloji and a dealer of Kadıoğlu Makine.", "Company name", "Address", "Phone", "Email", "Tax office / number", "Office hours", "Monday to Saturday, 09:00–17:00 (Turkey time)"),
"es": ("Datos de la empresa", "Huskron es una marca de Batı Teknoloji y distribuidor de Kadıoğlu Makine.", "Razón social", "Dirección", "Teléfono", "Correo electrónico", "Oficina fiscal / número", "Horario", "De lunes a sábado, 09:00–17:00 (hora de Turquía)"),
"fr": ("Informations sur la société", "Huskron est une marque de Batı Teknoloji et revendeur de Kadıoğlu Makine.", "Raison sociale", "Adresse", "Téléphone", "E-mail", "Centre des impôts / numéro", "Horaires", "Du lundi au samedi, 09:00–17:00 (heure de Turquie)"),
"ar": ("بيانات الشركة", "Huskron علامة تجارية تابعة لشركة Batı Teknoloji وموزّع لشركة Kadıoğlu Makine.", "اسم الشركة", "العنوان", "الهاتف", "البريد الإلكتروني", "مكتب الضرائب / الرقم", "ساعات العمل", "من الاثنين إلى السبت، من 09:00 إلى 17:00 بتوقيت تركيا"),
"ru": ("Данные компании", "Huskron — бренд компании Batı Teknoloji и дилер Kadıoğlu Makine.", "Название компании", "Адрес", "Телефон", "Эл. почта", "Налоговая инспекция / номер", "Часы работы", "С понедельника по субботу, 09:00–17:00 (время Турции)"),
"it": ("Dati aziendali", "Huskron è un marchio di Batı Teknoloji e rivenditore di Kadıoğlu Makine.", "Ragione sociale", "Indirizzo", "Telefono", "E-mail", "Ufficio imposte / numero", "Orari", "Dal lunedì al sabato, 09:00–17:00 (ora della Turchia)"),
"tr": ("Şirket bilgileri", "Huskron, bir Batı Teknoloji markasıdır ve Kadıoğlu Makine bayisidir.", "Unvan", "Adres", "Telefon", "E-posta", "Vergi dairesi / no", "Çalışma saatleri", "Hafta içi ve cumartesi 09:00–17:00"),
}
# about page: lead (after the sentence above), heading and closing line of the first section
ABOUT = {
"en": ("We bring harvest and processing machinery to walnut, almond, hazelnut, pistachio and olive growers worldwide.", "What we offer", "The machines are designed and built in Turkey, in a 9,000 m² production plant."),
"es": ("Llevamos maquinaria de cosecha y procesado a productores de nuez, almendra, avellana, pistacho y aceituna de todo el mundo.", "Qué ofrecemos", "Las máquinas se diseñan y fabrican en Turquía, en una planta de producción de 9.000 m²."),
"fr": ("Nous proposons des machines de récolte et de transformation aux producteurs de noix, d’amandes, de noisettes, de pistaches et d’olives du monde entier.", "Ce que nous proposons", "Les machines sont conçues et fabriquées en Turquie, dans une usine de 9 000 m²."),
"ar": ("نقدّم آلات الحصاد والمعالجة لمزارعي الجوز واللوز والبندق والفستق والزيتون حول العالم.", "ما نقدّمه", "تُصمَّم الآلات وتُصنَّع في تركيا، في مصنع بمساحة 9,000 م²."),
"ru": ("Мы поставляем уборочную и перерабатывающую технику производителям грецкого ореха, миндаля, фундука, фисташки и маслин по всему миру.", "Что мы предлагаем", "Машины проектируются и производятся в Турции, на заводе площадью 9 000 м²."),
"it": ("Portiamo macchine per la raccolta e la lavorazione ai produttori di noci, mandorle, nocciole, pistacchi e olive di tutto il mondo.", "Cosa offriamo", "Le macchine sono progettate e costruite in Turchia, in uno stabilimento di 9.000 m²."),
"tr": ("Ceviz, badem, fındık, antep fıstığı ve zeytin üreticilerine hasat ve işleme makineleri ulaştırıyoruz.", "Neler sunuyoruz", "Makineler Türkiye’de, 9.000 m²’lik bir üretim tesisinde tasarlanır ve üretilir."),
}
# extra legal-notice rows, shown only when the value above is filled in: MERSİS, KEP, chamber
EK = {"en": ("MERSIS number", "Registered e-mail (KEP)", "Chamber of commerce"), "es": ("Número MERSIS", "Correo electrónico registrado (KEP)", "Cámara de comercio"),
      "fr": ("Numéro MERSIS", "E-mail recommandé (KEP)", "Chambre de commerce"), "ar": ("رقم MERSIS", "البريد الإلكتروني المسجَّل (KEP)", "غرفة التجارة"),
      "ru": ("Номер MERSIS", "Зарегистрированная эл. почта (KEP)", "Торговая палата"), "it": ("Numero MERSIS", "E-mail certificata (KEP)", "Camera di commercio"),
      "tr": ("MERSİS no", "KEP adresi", "Kayıtlı olduğu meslek odası")}
def extra_rows(l, E, ltr=lambda s: s):
    """(label, html) rows for the values that are filled in; nothing when they are empty."""
    a, b, c = EK[l]; rows = []
    if MERSIS: rows.append((a, ltr(E(MERSIS))))
    if KEP: rows.append((b, ltr(E(KEP))))
    if ODA: rows.append((c, f'<a href="{E(ODA_URL)}" rel="noopener">{E(ODA)}</a>' if ODA_URL.startswith("https://") else E(ODA)))
    if ETBIS_URL.startswith("https://") and l == "tr": rows.append(("ETBİS", f'<a href="{E(ETBIS_URL)}" rel="noopener">ETBİS kaydını görüntüleyin</a>'))
    return rows
# privacy ("who we are") and terms ("contact"): the company behind the brand
CTRL = {
"en": ("The data controller for this website is {u}, the owner of the Huskron brand. You can reach us at sales@huskron.com.", "The seller is {u}. Questions about these terms: sales@huskron.com."),
"es": ("El responsable del tratamiento de datos de este sitio web es {u}, titular de la marca Huskron. Puede escribirnos a sales@huskron.com.", "El vendedor es {u}. Preguntas sobre estas condiciones: sales@huskron.com."),
"fr": ("Le responsable du traitement des données de ce site est {u}, propriétaire de la marque Huskron. Vous pouvez nous écrire à sales@huskron.com.", "Le vendeur est {u}. Questions sur ces conditions : sales@huskron.com."),
"ar": ("المسؤول عن معالجة البيانات في هذا الموقع هو شركة {u}، مالكة علامة Huskron. يمكنكم مراسلتنا على sales@huskron.com.", "البائع هو شركة {u}. للأسئلة حول هذه الشروط: sales@huskron.com."),
"ru": ("Оператор персональных данных на этом сайте — {u}, владелец бренда Huskron. Пишите нам на sales@huskron.com.", "Продавец — {u}. Вопросы по этим условиям: sales@huskron.com."),
"it": ("Il titolare del trattamento dei dati di questo sito è {u}, proprietaria del marchio Huskron. Potete scriverci a sales@huskron.com.", "Il venditore è {u}. Domande su queste condizioni: sales@huskron.com."),
"tr": ("Bu web sitesinde veri sorumlusu, Huskron markasının sahibi {u}’dir. Bize sales@huskron.com adresinden ulaşabilirsiniz.", "Satıcı {u}’dir. Bu koşullarla ilgili sorularınız için: sales@huskron.com."),
}
def apply(P, l):
    a = P["about"]; lead, h, last = ABOUT[l]; s = a["sections"]
    a["lead"] = X[l][1] + " " + lead
    assert "9" in s[0][1][-1] and "000" in s[0][1][-1], l
    s[0] = (h, list(s[0][1][:-1]) + [last], s[0][2])
    c, t = CTRL[l]; ps = P["privacy"]["sections"]; ts = P["terms"]["sections"]
    assert len(ps[0][1]) == 1 and "sales@huskron.com" in ps[0][1][0] and len(ts[-1][1]) == 1 and "sales@huskron.com" in ts[-1][1][0], l
    ps[0] = (ps[0][0], [c.format(u=UNVAN)], ps[0][2]); ts[-1] = (ts[-1][0], [t.format(u=UNVAN)], ts[-1][2])
def block(l, E, note=True):
    """note=False: without the sentence about the brand (the about page says it in its opening)."""
    x = X[l]; ltr = lambda s: f'<bdi dir="ltr">{s}</bdi>'
    rows = [(x[2], ltr(E(UNVAN))), (x[3], ltr(E(ADRES)) + (", " if l != "ar" else "، ") + E(COUNTRY[l])), (x[4], f'<a href="tel:{TEL_HREF}">{ltr(TEL)}</a>'),
            (x[5], f'<a href="mailto:{EPOSTA}">{ltr(EPOSTA)}</a>'), (x[6], ltr("Bornova / " + VERGI_NO))] + extra_rows(l, E, ltr) + [(x[7], E(x[8]))]
    return (f'<div class="firm" id="company"><div><h2>{E(x[0])}</h2>' + (f"<p>{E(x[1])}</p>" if note else "") + '</div><dl>'
            + "".join(f"<div><dt>{E(a)}</dt><dd>{b}</dd></div>" for a, b in rows) + "</dl></div>")
