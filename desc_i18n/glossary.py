"""Spec label and spec value glossary per language. translate_spec() applies the longest phrases first
and reports leftover English words so nothing ships half translated."""
import re

LABELS = {"ar": {"Drum volume":"سعة الأسطوانة","Hulling system":"نظام التقشير","Power supply":"مصدر الكهرباء","Protection":"الحماية","Speed control":"التحكم في السرعة",
 "Cycle time":"مدة الدورة","Motor power":"قدرة المحرك","Controls":"التحكم","Stand":"الحامل","Drive":"نظام الإدارة","Outer drum volume":"سعة الأسطوانة الخارجية",
 "Function":"الوظيفة","Compatible with":"متوافق مع","Huller":"آلة التقشير","Huller power":"كهرباء آلة التقشير","Shaker":"الهزاز","Shaker drive":"إدارة الهزاز",
 "Shaking stroke":"مسافة الهز","Shaker weight":"وزن الهزاز","Capacity":"الطاقة الإنتاجية","Varieties":"الأصناف","Dimensions (H × W × L)":"الأبعاد (ارتفاع × عرض × طول)","Weight":"الوزن"},
"ru": {"Drum volume":"Объём барабана","Hulling system":"Система очистки","Power supply":"Электропитание","Protection":"Защита","Speed control":"Регулировка скорости",
 "Cycle time":"Время цикла","Motor power":"Мощность двигателя","Controls":"Управление","Stand":"Стойка","Drive":"Привод","Outer drum volume":"Объём внешнего барабана",
 "Function":"Назначение","Compatible with":"Совместимость","Huller":"Машина для очистки","Huller power":"Питание машины для очистки","Shaker":"Трясун","Shaker drive":"Привод трясуна",
 "Shaking stroke":"Ход встряхивания","Shaker weight":"Масса трясуна","Capacity":"Производительность","Varieties":"Сорта","Dimensions (H × W × L)":"Размеры (В × Ш × Д)","Weight":"Масса"},
"it": {"Drum volume":"Volume del tamburo","Hulling system":"Sistema di smallatura","Power supply":"Alimentazione","Protection":"Protezione","Speed control":"Regolazione velocità",
 "Cycle time":"Durata del ciclo","Motor power":"Potenza motore","Controls":"Comandi","Stand":"Supporto","Drive":"Azionamento","Outer drum volume":"Volume del tamburo esterno",
 "Function":"Funzione","Compatible with":"Compatibile con","Huller":"Smallatrice","Huller power":"Alimentazione smallatrice","Shaker":"Scuotitore","Shaker drive":"Azionamento scuotitore",
 "Shaking stroke":"Corsa di scuotimento","Shaker weight":"Peso scuotitore","Capacity":"Capacità","Varieties":"Varietà","Dimensions (H × W × L)":"Dimensioni (A × L × P)","Weight":"Peso"},
"fr": {"Drum volume":"Volume du tambour","Hulling system":"Système d’écalage","Power supply":"Alimentation","Protection":"Protection","Speed control":"Réglage de vitesse",
 "Cycle time":"Durée du cycle","Motor power":"Puissance moteur","Controls":"Commandes","Stand":"Support","Drive":"Entraînement","Outer drum volume":"Volume du tambour extérieur",
 "Function":"Fonction","Compatible with":"Compatible avec","Huller":"Écaleuse","Huller power":"Alimentation de l’écaleuse","Shaker":"Secoueur","Shaker drive":"Entraînement du secoueur",
 "Shaking stroke":"Course de secouage","Shaker weight":"Poids du secoueur","Capacity":"Capacité","Varieties":"Variétés","Dimensions (H × W × L)":"Dimensions (H × l × L)","Weight":"Poids"},

"tr": {"Drum volume":"Kazan hacmi","Hulling system":"Soyma sistemi","Power supply":"Elektrik","Protection":"Koruma","Speed control":"Hız kontrolü",
 "Cycle time":"Çevrim süresi","Motor power":"Motor gücü","Controls":"Kumanda","Stand":"Sehpa","Drive":"Tahrik","Outer drum volume":"Dış kazan hacmi",
 "Function":"İşlev","Compatible with":"Uyumlu makineler","Huller":"Soyma makinesi","Huller power":"Soyma makinesi elektriği","Shaker":"Silkeleme makinesi","Shaker drive":"Silkeleme tahriki",
 "Shaking stroke":"Silkeleme mesafesi","Shaker weight":"Silkeleme makinesi ağırlığı","Capacity":"Kapasite","Varieties":"Çeşitler","Dimensions (H × W × L)":"Ölçüler (Y × G × U)","Weight":"Ağırlık"},
"es": {"Drum volume":"Volumen del tambor","Hulling system":"Sistema de pelado","Power supply":"Alimentación","Protection":"Protección","Speed control":"Control de velocidad",
 "Cycle time":"Tiempo de ciclo","Motor power":"Potencia del motor","Controls":"Mandos","Stand":"Soporte","Drive":"Accionamiento","Outer drum volume":"Volumen del tambor exterior",
 "Function":"Función","Compatible with":"Compatible con","Huller":"Peladora","Huller power":"Alimentación de la peladora","Shaker":"Vibrador","Shaker drive":"Accionamiento del vibrador",
 "Shaking stroke":"Carrera de vibración","Shaker weight":"Peso del vibrador","Capacity":"Capacidad","Varieties":"Variedades","Dimensions (H × W × L)":"Dimensiones (alto × ancho × largo)","Weight":"Peso"},
}
VALUES = {
"ar": [('approx. ', 'حوالي '), ('kg walnuts per batch', 'كغ جوز في الدفعة'), ('kg walnuts', 'كغ جوز'), ('1.2 mm steel graters, ST37 steel', 'مبارد فولاذية 1.2 مم، فولاذ ST37'), ('1.2 mm steel graters with mixer, ST37 steel', 'مبارد فولاذية 1.2 مم مع خلاط، فولاذ ST37'), ('220 V single-phase, 380 V optional', '220 فولت أحادي الطور، 380 فولت اختياري'), ('220 V single-phase', '220 فولت أحادي الطور'), ('380 V three-phase', '380 فولت ثلاثي الطور'), ('Motor overload protection', 'حماية المحرك من الحمل الزائد'), ('Torque control and motor protection', 'التحكم في العزم وحماية المحرك'), ('Motor and torque protection', 'حماية المحرك والعزم'), ('Electronic variable speed drive', 'منظم سرعة إلكتروني'), ('min per batch, depending on the husk', 'دقيقة للدفعة حسب القشرة'), ('min per batch', 'دقيقة للدفعة'), ('Steel blades with mixer', 'شفرات فولاذية مع خلاط'), ('Steel blades', 'شفرات فولاذية'), ('Tractor PTO', 'عمود إدارة الجرار'), ('Fuji electronic drive, variable speed, timer', 'منظم Fuji إلكتروني، سرعة متغيرة، مؤقت'), ('Fuji electronic drive, variable speed', 'منظم Fuji إلكتروني، سرعة متغيرة'), ('Electronic variable speed, timer', 'سرعة متغيرة إلكترونيًا، مؤقت'), ('Sieving stand included', 'حامل بغربال مرفق'), ('Twin horizontal drums, continuous', 'أسطوانتان أفقيتان، تشغيل مستمر'), ('Variable speed', 'سرعة متغيرة'), ('Pre-washing and husk softening', 'غسيل مسبق وتليين القشرة'), ('Rubber and metal scrapers', 'كاشطات مطاطية ومعدنية'), ('Local and imported almonds', 'أصناف لوز محلية ومستوردة'), ('depends on the crop', 'حسب المحصول'), ('Twin drums', 'أسطوانتان'), ('Steel graters', 'مبارد فولاذية'), ('adjustable', 'قابل للضبط'), ('2× speed', 'سرعة مضاعفة'), ('steel blades', 'شفرات فولاذية'), ('Vibrope rope shaker', 'هزاز Vibrope بالحبل'), ('1.2 mm steel graters', 'مبارد فولاذية 1.2 مم'), (' kg/h', ' كغ/ساعة'), (' kg', ' كغ'), (' kW', ' كيلوواط'), (' cm', ' سم'), (' L', ' لتر'), (' mm', ' مم')],
"ru": [('approx. ', 'около '), ('kg walnuts per batch', 'кг ореха за загрузку'), ('kg walnuts', 'кг ореха'), ('1.2 mm steel graters, ST37 steel', 'стальные тёрки 1,2 мм, сталь ST37'), ('1.2 mm steel graters with mixer, ST37 steel', 'стальные тёрки 1,2 мм с мешалкой, сталь ST37'), ('220 V single-phase, 380 V optional', '220 В однофазная, 380 В по заказу'), ('220 V single-phase', '220 В однофазная'), ('380 V three-phase', '380 В трёхфазная'), ('Motor overload protection', 'Защита двигателя от перегрузки'), ('Torque control and motor protection', 'Контроль момента и защита двигателя'), ('Motor and torque protection', 'Защита двигателя и момента'), ('Electronic variable speed drive', 'Электронный регулятор скорости'), ('min per batch, depending on the husk', 'мин за загрузку, в зависимости от кожуры'), ('min per batch', 'мин за загрузку'), ('Steel blades with mixer', 'Стальные ножи с мешалкой'), ('Steel blades', 'Стальные ножи'), ('Tractor PTO', 'ВОМ трактора'), ('Fuji electronic drive, variable speed, timer', 'Электронный привод Fuji, регулировка скорости, таймер'), ('Fuji electronic drive, variable speed', 'Электронный привод Fuji, регулировка скорости'), ('Electronic variable speed, timer', 'Электронная регулировка скорости, таймер'), ('Sieving stand included', 'Стойка с ситом в комплекте'), ('Twin horizontal drums, continuous', 'Два горизонтальных барабана, непрерывная работа'), ('Variable speed', 'Регулировка скорости'), ('Pre-washing and husk softening', 'Предварительная мойка и размягчение кожуры'), ('Rubber and metal scrapers', 'Резиновые и металлические скребки'), ('Local and imported almonds', 'Местные и импортные сорта миндаля'), ('depends on the crop', 'в зависимости от урожая'), ('Twin drums', 'Два барабана'), ('Steel graters', 'Стальные тёрки'), ('adjustable', 'регулируемый'), ('2× speed', '2× скорость'), ('steel blades', 'стальные ножи'), ('Vibrope rope shaker', 'Тросовый трясун Vibrope'), ('1.2 mm steel graters', 'стальные тёрки 1,2 мм'), (' L', '\xa0л'), (' kg/h', '\xa0кг/ч'), (' kg', ' кг'), (' kW', '\xa0кВт'), (' cm', '\xa0см'), (' V', ' В'), (' mm', '\xa0мм')],
"it": [('approx. ', 'ca. '), ('kg walnuts per batch', 'kg di noci per ciclo'), ('kg walnuts', 'kg di noci'), ('1.2 mm steel graters, ST37 steel', 'grattugie in acciaio da 1,2 mm, acciaio ST37'), ('1.2 mm steel graters with mixer, ST37 steel', 'grattugie in acciaio da 1,2 mm con miscelatore, acciaio ST37'), ('220 V single-phase, 380 V optional', '220 V monofase, 380 V opzionale'), ('220 V single-phase', '220 V monofase'), ('380 V three-phase', '380 V trifase'), ('Motor overload protection', 'Protezione del motore da sovraccarico'), ('Torque control and motor protection', 'Controllo di coppia e protezione del motore'), ('Motor and torque protection', 'Protezione di motore e coppia'), ('Electronic variable speed drive', 'Variatore elettronico di velocità'), ('min per batch, depending on the husk', 'min per ciclo, secondo il mallo'), ('min per batch', 'min per ciclo'), ('Steel blades with mixer', 'Lame in acciaio con miscelatore'), ('Steel blades', 'Lame in acciaio'), ('Tractor PTO', 'Presa di forza del trattore'), ('Fuji electronic drive, variable speed, timer', 'Variatore elettronico Fuji, velocità variabile, timer'), ('Fuji electronic drive, variable speed', 'Variatore elettronico Fuji, velocità variabile'), ('Electronic variable speed, timer', 'Velocità variabile elettronica, timer'), ('Sieving stand included', 'Supporto con vaglio incluso'), ('Twin horizontal drums, continuous', 'Doppio tamburo orizzontale, in continuo'), ('Variable speed', 'Velocità variabile'), ('Pre-washing and husk softening', 'Prelavaggio e ammorbidimento del mallo'), ('Rubber and metal scrapers', 'Raschiatori in gomma e metallo'), ('Local and imported almonds', 'Mandorle locali e importate'), ('depends on the crop', 'secondo il raccolto'), ('Twin drums', 'Doppio tamburo'), ('Steel graters', 'Grattugie in acciaio'), ('adjustable', 'regolabile'), ('2× speed', 'velocità 2×'), ('steel blades', 'lame in acciaio'), ('Vibrope rope shaker', 'Scuotitore a fune Vibrope'), ('1.2 mm steel graters', 'grattugie in acciaio da 1,2 mm')],
"fr": [('approx. ', 'env. '), ('kg walnuts per batch', 'kg de noix par cycle'), ('kg walnuts', 'kg de noix'), ('1.2 mm steel graters, ST37 steel', 'râpes en acier de 1,2 mm, acier ST37'), ('1.2 mm steel graters with mixer, ST37 steel', 'râpes en acier de 1,2 mm avec mélangeur, acier ST37'), ('220 V single-phase, 380 V optional', '220 V monophasé, 380 V en option'), ('220 V single-phase', '220 V monophasé'), ('380 V three-phase', '380 V triphasé'), ('Motor overload protection', 'Protection du moteur contre les surcharges'), ('Torque control and motor protection', 'Contrôle du couple et protection du moteur'), ('Motor and torque protection', 'Protection du moteur et du couple'), ('Electronic variable speed drive', 'Variateur électronique de vitesse'), ('min per batch, depending on the husk', 'min par cycle selon le brou'), ('min per batch', 'min par cycle'), ('Steel blades with mixer', 'Lames en acier avec mélangeur'), ('Steel blades', 'Lames en acier'), ('Tractor PTO', 'Prise de force du tracteur'), ('Fuji electronic drive, variable speed, timer', 'Variateur électronique Fuji, vitesse variable, minuterie'), ('Fuji electronic drive, variable speed', 'Variateur électronique Fuji, vitesse variable'), ('Electronic variable speed, timer', 'Vitesse variable électronique, minuterie'), ('Sieving stand included', 'Support avec crible inclus'), ('Twin horizontal drums, continuous', 'Double tambour horizontal, en continu'), ('Variable speed', 'Vitesse variable'), ('Pre-washing and husk softening', 'Prélavage et ramollissement du brou'), ('Rubber and metal scrapers', 'Racleurs en caoutchouc et en métal'), ('Local and imported almonds', 'Amandes locales et importées'), ('depends on the crop', 'selon la récolte'), ('Twin drums', 'Double tambour'), ('Steel graters', 'Râpes en acier'), ('adjustable', 'réglable'), ('2× speed', 'vitesse 2×'), ('steel blades', 'lames en acier'), ('Vibrope rope shaker', 'Secoueur à câble Vibrope'), ('1.2 mm steel graters', 'râpes en acier de 1,2 mm')],
"tr": [
 ("approx. ", "yaklaşık "), ("kg walnuts per batch", "kg ceviz/parti"), ("kg walnuts", "kg ceviz"),
 ("1.2 mm steel graters, ST37 steel", "1,2 mm çelik rende, ST37 çelik"), ("1.2 mm steel graters with mixer, ST37 steel", "karıştırıcılı 1,2 mm çelik rende, ST37 çelik"),
 ("220 V single-phase, 380 V optional", "220 V monofaze, 380 V opsiyonel"), ("220 V single-phase", "220 V monofaze"), ("380 V three-phase", "380 V trifaze"),
 ("Motor overload protection", "Motor aşırı yük koruması"), ("Torque control and motor protection", "Tork kontrolü ve motor koruması"),
 ("Motor and torque protection", "Motor ve tork koruması"), ("Electronic variable speed drive", "Elektronik hız ayarlı sürücü"),
 ("min per batch, depending on the husk", "dk/parti, kabuğa göre değişir"), ("min per batch", "dk/parti"),
 ("Steel blades with mixer", "Karıştırıcılı çelik bıçaklar"), ("Steel blades", "Çelik bıçaklar"), ("Tractor PTO", "Traktör kuyruk mili"),
 ("Fuji electronic drive, variable speed, timer", "Fuji elektronik sürücü, hız ayarı, zamanlayıcı"), ("Fuji electronic drive, variable speed", "Fuji elektronik sürücü, hız ayarı"),
 ("Electronic variable speed, timer", "Elektronik hız ayarı, zamanlayıcı"), ("Sieving stand included", "Eleme sehpası dahil"),
 ("Twin horizontal drums, continuous", "Çift yatay tambur, sürekli çalışma"), ("Variable speed", "Hız ayarlı"),
 ("Pre-washing and husk softening", "Ön yıkama ve kabuk yumuşatma"), ("Rubber and metal scrapers", "Kauçuk ve metal sıyırıcılar"),
 ("Local and imported almonds", "Yerli ve yabancı badem çeşitleri"), ("depends on the crop", "mahsule göre değişir"), ("Twin drums", "Çift tambur"),
 ("Steel graters", "Çelik rende"), ("adjustable", "ayarlı"), ("2× speed", "2 kat hız"), ("steel blades", "çelik bıçaklar"),
 ("Vibrope rope shaker", "Vibrope halatlı silkeleme makinesi"), ("1.2 mm steel graters", "1,2 mm çelik rende"),
],
"es": [
 ("approx. ", "aprox. "), ("kg walnuts per batch", "kg de nueces por carga"), ("kg walnuts", "kg de nueces"),
 ("1.2 mm steel graters, ST37 steel", "ralladores de acero de 1,2 mm, acero ST37"), ("1.2 mm steel graters with mixer, ST37 steel", "ralladores de acero de 1,2 mm con mezclador, acero ST37"),
 ("220 V single-phase, 380 V optional", "220 V monofásica, 380 V opcional"), ("220 V single-phase", "220 V monofásica"), ("380 V three-phase", "380 V trifásica"),
 ("Motor overload protection", "Protección del motor contra sobrecarga"), ("Torque control and motor protection", "Control de par y protección del motor"),
 ("Motor and torque protection", "Protección del motor y del par"), ("Electronic variable speed drive", "Variador electrónico de velocidad"),
 ("min per batch, depending on the husk", "min por carga, según la cáscara"), ("min per batch", "min por carga"),
 ("Steel blades with mixer", "Cuchillas de acero con mezclador"), ("Steel blades", "Cuchillas de acero"), ("Tractor PTO", "Toma de fuerza del tractor"),
 ("Fuji electronic drive, variable speed, timer", "Variador electrónico Fuji, velocidad variable, temporizador"),
 ("Electronic variable speed, timer", "Velocidad variable electrónica, temporizador"), ("Sieving stand included", "Soporte con criba incluido"),
 ("Twin horizontal drums, continuous", "Doble tambor horizontal, continuo"), ("Variable speed", "Velocidad variable"),
 ("Pre-washing and husk softening", "Prelavado y ablandamiento de la cáscara"), ("Rubber and metal scrapers", "Rascadores de goma y de metal"),
 ("Local and imported almonds", "Almendras locales e importadas"), ("depends on the crop", "según la cosecha"), ("Twin drums", "Doble tambor"),
 ("Steel graters", "Ralladores de acero"), ("adjustable", "regulable"), ("steel, 2× speed", "de acero, velocidad 2×"),
 ("Vibrope rope shaker", "Vibrador de cuerda Vibrope"), ("Vibrope Master HM600M", "Vibrope Master HM600M"), ("steel blades", "cuchillas de acero"),
 ("1.2 mm steel graters", "ralladores de acero de 1,2 mm"), ("Fuji electronic drive, variable speed", "Variador electrónico Fuji, velocidad variable"), ("2× speed", "velocidad 2×"), ("(approx. 600–700 kg walnuts)", "(aprox. 600–700 kg de nueces)"),
],
}
SAME = {"timer","protection","capacity","function","variable","motor","control","horizontal","metal","local","tractor","total","normal","radial","diesel","pellet","digital","standard","manual","professional","industrial"}
KEEP = {"Fuji","Vibrope","Master","Magnum","Nutmec","PTO","HM600M","CKS130EKO","CKS130180EKO","Nutmec280ED2","ST37","ED2","kWh"}

THOUSANDS = {"es": ".", "it": ".", "tr": ".", "fr": "\u202f", "ru": "\u00a0", "ar": ","}
def fix_numbers(lang, v):
    v = re.sub(r"(\d),(\d{3})(?!\d)", lambda m: m.group(1) + "\x00" + m.group(2), v)
    if lang != "ar":
        v = re.sub(r"(\d)\.(\d)", r"\1,\2", v)
    return v.replace("\x00", THOUSANDS[lang])

def translate_spec(lang, label, value):
    lab = LABELS[lang].get(label)
    if lab is None: raise KeyError(f"{lang}: label {label!r}")
    v = value
    for en, tr in sorted(VALUES[lang], key=lambda x: -len(x[0])):
        v = v.replace(en, tr)
    # numbers: decimal comma where the language uses it
    v = fix_numbers(lang, v)
    src = {w.lower() for w in re.findall(r"[A-Za-z]{4,}", value)}
    left = [w for w in re.findall(r"[A-Za-z]{4,}", v) if w.lower() in src and w not in KEEP and w.lower() not in SAME and not re.match(r"^[A-Z0-9]+$", w)]
    return lab, v, left
