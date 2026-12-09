# Overrides for shipping-related page text after the desi rule (2 Dec 2026).
# why: replacement for the "free shipping" bullet on About; ship: Shipping page; price: terms "Prices" paragraph.
S = {
"en": dict(why="CE Declaration of Conformity supplied with every machine",
  desc="Compact machines ship with a calculated freight for your country; large machines are quoted with packing and freight. Card or bank transfer payment.",
  ship=["Compact machines and parts (up to 100 desi, the volumetric weight of the package) are ordered online. Shipping is calculated for your country and shown before you pay.",
        "Large machines and complete lines go on your quote list. Their prices are ex works, excluding shipping; we send a firm offer with packing and freight to your door or port.",
        "When your order leaves our plant, we email you the tracking or shipping details."],
  price="Prices are in US dollars. Euro prices are shown for information only. Prices exclude shipping; shipping is calculated for your country or quoted with your offer."),
"es": dict(why="Declaración CE de conformidad con cada máquina",
  desc="Las máquinas compactas se envían con flete calculado para su país; las grandes se presupuestan con embalaje y flete. Pago con tarjeta o transferencia.",
  ship=["Las máquinas compactas y los repuestos (hasta 100 desi, el peso volumétrico del bulto) se piden online. El envío se calcula para su país y se muestra antes del pago.",
        "Las máquinas grandes y las líneas completas van a su lista de presupuesto. Sus precios son en fábrica, sin envío; le enviamos una oferta firme con embalaje y flete hasta su puerta o puerto.",
        "Cuando su pedido sale de nuestra planta, le enviamos por correo el seguimiento o los datos del envío."],
  price="Los precios están en dólares estadounidenses. Los precios en euros son solo informativos. Los precios no incluyen el envío, que se calcula para su país o se cotiza en su oferta."),
"fr": dict(why="Déclaration CE de conformité fournie avec chaque machine",
  desc="Les machines compactes sont livrées avec un fret calculé pour votre pays ; les grandes machines sont chiffrées avec emballage et fret. Paiement par carte ou virement.",
  ship=["Les machines compactes et les pièces (jusqu’à 100 desi, le poids volumétrique du colis) se commandent en ligne. La livraison est calculée pour votre pays et affichée avant le paiement.",
        "Les grandes machines et les lignes complètes vont dans votre liste de devis. Leurs prix s’entendent départ usine, hors livraison ; nous envoyons une offre ferme avec emballage et fret jusqu’à votre porte ou votre port.",
        "Lorsque votre commande quitte notre usine, nous vous envoyons par e-mail le suivi ou les détails d’expédition."],
  price="Les prix sont en dollars US. Les prix en euros sont donnés à titre indicatif. Les prix s’entendent hors livraison ; celle-ci est calculée pour votre pays ou chiffrée dans votre offre."),
"it": dict(why="Dichiarazione di conformità CE fornita con ogni macchina",
  desc="Le macchine compatte viaggiano con trasporto calcolato per il vostro paese; quelle grandi sono quotate con imballo e trasporto. Pagamento con carta o bonifico.",
  ship=["Le macchine compatte e i ricambi (fino a 100 desi, il peso volumetrico del collo) si ordinano online. La spedizione è calcolata per il vostro paese e mostrata prima del pagamento.",
        "Le macchine grandi e le linee complete vanno nella lista preventivo. I loro prezzi sono franco fabbrica, spedizione esclusa; vi inviamo un’offerta definitiva con imballo e trasporto fino alla vostra sede o al porto.",
        "Quando l’ordine lascia il nostro stabilimento, vi inviamo via e-mail il tracciamento o i dati di spedizione."],
  price="I prezzi sono in dollari USA. I prezzi in euro sono solo indicativi. I prezzi non includono la spedizione, calcolata per il vostro paese o quotata nell’offerta."),
"tr": dict(why="Her makineyle CE uygunluk beyanı",
  desc="Kompakt makineler ülkenize göre hesaplanan kargoyla gönderilir; büyük makineler ambalaj ve nakliye dahil fiyatlanır. Kartla veya havaleyle ödeme.",
  ship=["Kompakt makineler ve yedek parçalar (100 desiye kadar, yani paketin hacimsel ağırlığı) online sipariş edilir. Kargo ücreti ülkenize göre hesaplanır ve ödemeden önce gösterilir.",
        "Büyük makineler ve komple hatlar talep listenize eklenir. Fiyatları fabrika teslim, kargo hariçtir; ambalaj ve kapınıza veya limanınıza nakliye dahil kesin teklif göndeririz.",
        "Siparişiniz fabrikamızdan çıktığında takip veya sevkiyat bilgilerini e-postayla iletiriz."],
  price="Fiyatlar ABD doları cinsindendir. Euro fiyatları yalnızca bilgi amaçlıdır. Fiyatlara kargo dahil değildir; kargo ülkenize göre hesaplanır veya teklifinizde belirtilir."),
"ru": dict(why="Декларация соответствия CE с каждой машиной",
  desc="Компактные машины отправляются с доставкой, рассчитанной для вашей страны; крупные машины оцениваются с упаковкой и фрахтом. Оплата картой или переводом.",
  ship=["Компактные машины и запчасти (до 100 деси, объёмного веса упаковки) заказываются онлайн. Доставка рассчитывается для вашей страны и показывается до оплаты.",
        "Крупные машины и полные линии добавляются в список запроса. Их цены указаны с завода, без доставки; мы пришлём твёрдое предложение с упаковкой и доставкой до двери или порта.",
        "Когда заказ покидает наш завод, мы отправляем вам по почте трек-номер или данные отгрузки."],
  price="Цены указаны в долларах США. Цены в евро приведены только для справки. Цены не включают доставку: она рассчитывается для вашей страны или указывается в предложении."),
"ar": dict(why="إعلان المطابقة CE مرفق مع كل آلة",
  desc="تُشحن الآلات الصغيرة بتكلفة شحن محسوبة لبلدكم، وتُسعَّر الآلات الكبيرة شاملة التغليف والشحن. الدفع بالبطاقة أو بالتحويل البنكي.",
  ship=["تُطلب الآلات الصغيرة وقطع الغيار (حتى 100 ديسي، أي الوزن الحجمي للطرد) عبر الإنترنت، وتُحسب تكلفة الشحن لبلدكم وتظهر قبل الدفع.",
        "تُضاف الآلات الكبيرة والخطوط الكاملة إلى قائمة عروض الأسعار. أسعارها تسليم المصنع ولا تشمل الشحن، ونرسل لكم عرضًا نهائيًا شاملًا التغليف والشحن حتى بابكم أو ميناءكم.",
        "عند خروج طلبكم من مصنعنا نرسل لكم بالبريد الإلكتروني رقم التتبع أو بيانات الشحن."],
  price="الأسعار بالدولار الأمريكي، وأسعار اليورو للعلم فقط. لا تشمل الأسعار الشحن، إذ يُحسب لبلدكم أو يُذكر في عرضكم."),
}
def apply(P, lang):
    x = S[lang]
    t, paras, bl = P["about"]["sections"][1]
    P["about"]["sections"][1] = (t, paras, [x["why"] if ("3" in b and ("000" in b)) else b for b in bl])
    P["shipping"]["desc"] = x["desc"]
    sh = P["shipping"]["sections"]; sh[0] = (sh[0][0], x["ship"], [])
    tm = P["terms"]["sections"]; tm[1] = (tm[1][0], [x["price"]], [])
