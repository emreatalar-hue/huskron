"""Category pages: short "how to choose" and questions (visible text = FAQPage data), 7 languages.
Every figure comes from the product data (data/desc, desc_i18n); no price or shipping text here, those change on their own.
tools/predeploy_check.py checks that the model codes named below are still listed in the category."""
# leaf: {lang: (heading, [(point, text) x 3], [(question, answer) x 3])}
GUIDE = {
"Walnut Hullers": {
"en": ("How to choose a walnut huller", [
  ("Batch size", "A 40 L drum takes about 20–25 kg of green walnuts per batch, 80 L about 50–60 kg, 180 L about 100–120 kg and 350 L about 200–250 kg. The horizontal MAGNUM 2 and MAGNUM 3 hull continuously."),
  ("Power supply", "Electric drum models from 40 L to 180 L run on 220 V single-phase power. The Master350 needs 380 V three-phase. The tractor-driven Nutmec180 and Nutmec280 need no electricity."),
  ("Graters, blades and speed", "Grater models line the drum with 1.2 mm steel graters; blade models remove the husk with steel blades. With variable speed you can run slower on thin-shelled varieties and faster on stubborn husks.")], [
  ("How long does one batch take?", "Usually 3 to 15 minutes, depending on the model and the condition of the husk. The CKS80D takes 5–13 minutes per batch and the CKS90160 takes 6–15 minutes."),
  ("Can I hull walnuts without mains electricity?", "Yes. The Nutmec180 and Nutmec280 run from the tractor PTO and hull about 110–130 kg of walnuts per batch in the orchard."),
  ("What is the sieving stand for?", "It screens out loose husk as the walnuts leave the drum. The CKS130180, CKS130180D, CKS90161, CKS90161D and Master350S include a stand.")]),
"es": ("Cómo elegir una peladora de nueces", [
  ("Cantidad por carga", "Un tambor de 40 L admite unos 20–25 kg de nueces verdes por carga; el de 80 L, unos 50–60 kg; el de 180 L, unos 100–120 kg, y el de 350 L, unos 200–250 kg. Las horizontales MAGNUM 2 y MAGNUM 3 pelan en continuo."),
  ("Alimentación", "Los modelos eléctricos de tambor de 40 L a 180 L funcionan con 220 V monofásica. La Master350 necesita 380 V trifásica. Las Nutmec180 y Nutmec280, accionadas por el tractor, no necesitan electricidad."),
  ("Ralladores, cuchillas y velocidad", "Los modelos de ralladores llevan el tambor forrado con ralladores de acero de 1,2 mm; los de cuchillas retiran la cáscara verde con cuchillas de acero. Con velocidad variable puede trabajar más despacio con variedades de cáscara fina y más rápido con cáscaras verdes resistentes.")], [
  ("¿Cuánto tarda una carga?", "Normalmente de 3 a 15 minutos, según el modelo y el estado de la cáscara verde. La CKS80D tarda 5–13 minutos por carga y la CKS90160, 6–15 minutos."),
  ("¿Puedo pelar nueces sin red eléctrica?", "Sí. Las Nutmec180 y Nutmec280 funcionan con la toma de fuerza del tractor y pelan unos 110–130 kg de nueces por carga en la propia huerta."),
  ("¿Para qué sirve el soporte con criba?", "Separa los restos de cáscara verde cuando las nueces salen del tambor. Las CKS130180, CKS130180D, CKS90161, CKS90161D y Master350S incluyen soporte.")]),
"fr": ("Comment choisir une écaleuse à noix", [
  ("Quantité par cycle", "Un tambour de 40 L reçoit environ 20–25 kg de noix vertes par cycle, celui de 80 L environ 50–60 kg, celui de 180 L environ 100–120 kg et celui de 350 L environ 200–250 kg. Les modèles horizontaux MAGNUM 2 et MAGNUM 3 écalent en continu."),
  ("Alimentation", "Les modèles électriques à tambour de 40 L à 180 L fonctionnent en 220 V monophasé. La Master350 demande du 380 V triphasé. Les Nutmec180 et Nutmec280, entraînées par le tracteur, n’ont pas besoin d’électricité."),
  ("Râpes, lames et vitesse", "Sur les modèles à râpes, le tambour est garni de râpes en acier de 1,2 mm ; les modèles à lames retirent le brou avec des lames en acier. Avec la vitesse variable, vous travaillez plus lentement sur les variétés à coque fine et plus vite sur les brous tenaces.")], [
  ("Combien de temps dure un cycle ?", "En général de 3 à 15 minutes, selon le modèle et l’état du brou. La CKS80D demande 5–13 minutes par cycle et la CKS90160 6–15 minutes."),
  ("Peut-on écaler des noix sans réseau électrique ?", "Oui. Les Nutmec180 et Nutmec280 fonctionnent sur la prise de force du tracteur et écalent environ 110–130 kg de noix par cycle, directement au verger."),
  ("À quoi sert le support à crible ?", "Il sépare les débris de brou à la sortie du tambour. Les CKS130180, CKS130180D, CKS90161, CKS90161D et Master350S sont livrées avec un support.")]),
"ar": ("كيف تختارون آلة تقشير الجوز", [
  ("كمية الدفعة", "تستوعب أسطوانة 40 لترًا نحو 20–25 كغ من الجوز الأخضر في الدفعة، وأسطوانة 80 لترًا نحو 50–60 كغ، وأسطوانة 180 لترًا نحو 100–120 كغ، وأسطوانة 350 لترًا نحو 200–250 كغ. أما الطرازان الأفقيان MAGNUM 2 وMAGNUM 3 فيقشران بشكل مستمر."),
  ("مصدر الطاقة", "تعمل الطرازات الكهربائية ذات الأسطوانة من 40 إلى 180 لترًا بكهرباء 220 فولت أحادية الطور. ويحتاج Master350 إلى 380 فولت ثلاثية الطور. أما Nutmec180 وNutmec280 فيعملان بالجرار ولا يحتاجان إلى كهرباء."),
  ("المبارد والشفرات والسرعة", "في طرازات المبارد تُبطَّن الأسطوانة بمبارد فولاذية بسماكة 1.2 مم، وفي طرازات الشفرات تُزال القشرة الخضراء بشفرات فولاذية. ومع السرعة المتغيرة يمكنكم العمل ببطء مع الأصناف رقيقة القشرة وبسرعة أكبر مع القشور العنيدة.")], [
  ("كم تستغرق الدفعة الواحدة؟", "عادةً من 3 إلى 15 دقيقة حسب الطراز وحالة القشرة الخضراء. يستغرق CKS80D نحو 5–13 دقيقة للدفعة، ويستغرق CKS90160 نحو 6–15 دقيقة."),
  ("هل يمكن تقشير الجوز دون كهرباء؟", "نعم. يعمل Nutmec180 وNutmec280 بعمود إدارة الجرار ويقشران نحو 110–130 كغ من الجوز في الدفعة داخل البستان."),
  ("ما فائدة الحامل المزود بغربال؟", "يفصل بقايا القشور الخضراء عند خروج الجوز من الأسطوانة. يأتي الحامل مع CKS130180 وCKS130180D وCKS90161 وCKS90161D وMaster350S.")]),
"ru": ("Как выбрать машину для очистки грецкого ореха", [
  ("Загрузка", "Барабан 40 л принимает около 20–25 кг зелёного ореха за загрузку, 80 л — около 50–60 кг, 180 л — около 100–120 кг, 350 л — около 200–250 кг. Горизонтальные MAGNUM 2 и MAGNUM 3 очищают орех непрерывно."),
  ("Питание", "Электрические барабанные модели от 40 до 180 л работают от однофазной сети 220 В. Для Master350 нужна трёхфазная сеть 380 В. Nutmec180 и Nutmec280 с приводом от трактора не требуют электричества."),
  ("Тёрки, ножи и скорость", "В моделях с тёрками барабан выложен стальными тёрками 1,2 мм, в ножевых моделях кожуру снимают стальные ножи. Регулировка скорости позволяет работать медленнее с тонкоскорлупыми сортами и быстрее с плотной кожурой.")], [
  ("Сколько длится одна загрузка?", "Обычно от 3 до 15 минут в зависимости от модели и состояния кожуры. CKS80D очищает загрузку за 5–13 минут, CKS90160 — за 6–15 минут."),
  ("Можно ли очищать орех без электросети?", "Да. Nutmec180 и Nutmec280 работают от ВОМ трактора и очищают около 110–130 кг ореха за загрузку прямо в саду."),
  ("Для чего нужна стойка с ситом?", "Она отделяет остатки кожуры, когда орех выходит из барабана. Стойкой оснащены CKS130180, CKS130180D, CKS90161, CKS90161D и Master350S.")]),
"it": ("Come scegliere una smallatrice per noci", [
  ("Quantità per ciclo", "Un tamburo da 40 L accoglie circa 20–25 kg di noci verdi per ciclo, uno da 80 L circa 50–60 kg, uno da 180 L circa 100–120 kg e uno da 350 L circa 200–250 kg. I modelli orizzontali MAGNUM 2 e MAGNUM 3 smallano in continuo."),
  ("Alimentazione", "I modelli elettrici a tamburo da 40 L a 180 L funzionano a 220 V monofase. La Master350 richiede 380 V trifase. Le Nutmec180 e Nutmec280, azionate dal trattore, non hanno bisogno di elettricità."),
  ("Grattugie, lame e velocità", "Nei modelli a grattugie il tamburo è rivestito con grattugie in acciaio da 1,2 mm; nei modelli a lame il mallo si toglie con lame in acciaio. Con la velocità variabile potete lavorare più lentamente sulle varietà a guscio sottile e più rapidamente sui malli resistenti.")], [
  ("Quanto dura un ciclo?", "Di solito da 3 a 15 minuti, secondo il modello e lo stato del mallo. La CKS80D impiega 5–13 minuti per ciclo e la CKS90160 6–15 minuti."),
  ("Si possono smallare le noci senza rete elettrica?", "Sì. Le Nutmec180 e Nutmec280 funzionano con la presa di forza del trattore e smallano circa 110–130 kg di noci per ciclo direttamente nel noceto."),
  ("A cosa serve il supporto con vaglio?", "Separa i residui di mallo quando le noci escono dal tamburo. Le CKS130180, CKS130180D, CKS90161, CKS90161D e Master350S comprendono il supporto.")]),
"tr": ("Ceviz soyma makinesi nasıl seçilir?", [
  ("Parti miktarı", "40 litrelik kazan bir seferde yaklaşık 20–25 kg, 80 litrelik yaklaşık 50–60 kg, 180 litrelik yaklaşık 100–120 kg, 350 litrelik yaklaşık 200–250 kg yaş ceviz alır. Yatay MAGNUM 2 ve MAGNUM 3 sürekli çalışır."),
  ("Elektrik", "40 litreden 180 litreye kadar elektrikli kazanlı modeller 220 V monofaze elektrikle çalışır. Master350 için 380 V trifaze gerekir. Traktörle çalışan Nutmec180 ve Nutmec280 elektrik gerektirmez."),
  ("Rende, bıçak ve devir", "Rendeli modellerde kazan 1,2 mm çelik rendeyle kaplıdır; bıçaklı modeller yeşil kabuğu çelik bıçaklarla alır. Devir ayarlı makineyi ince kabuklu çeşitlerde yavaş, inatçı kabuklarda hızlı çalıştırabilirsiniz.")], [
  ("Bir parti ne kadar sürer?", "Modele ve yeşil kabuğun durumuna göre genellikle 3–15 dakika sürer. CKS80D bir partiyi 5–13 dakikada, CKS90160 ise 6–15 dakikada soyar."),
  ("Elektrik olmadan ceviz soyulabilir mi?", "Evet. Nutmec180 ve Nutmec280 traktörün kuyruk milinden çalışır ve bahçede bir seferde yaklaşık 110–130 kg ceviz soyar."),
  ("Eleme sehpası ne işe yarar?", "Ceviz kazandan çıkarken kabuk artıklarını ayırır. CKS130180, CKS130180D, CKS90161, CKS90161D ve Master350S sehpalı gelir.")]),
},
"Nut Dryers": {
"en": ("How to choose a nut dryer", [
  ("Load per batch", "The K500 drying box takes about 200–300 kg, the 1,300 L cabinet dryers about 600–800 kg, the silo dryers about 1.5–3.5 t and the multi-layer MX models about 2–10 t, depending on the crop and its moisture."),
  ("Heat source", "Choose electric, diesel, gas or pellet heating according to the energy available on your site. The pellet models also burn walnut and hazelnut shells."),
  ("Power supply", "The 1,300 L cabinet dryers and the 2600EMF silo dryer run on 220 V single-phase power. Most silo and multi-layer dryers need 380 V three-phase.")], [
  ("How long does it take to dry walnuts?", "In the 1,300 L cabinet dryers, wet walnuts dry in about 30–50 hours."),
  ("Can one dryer handle walnuts, hazelnuts and almonds?", "Yes. The K500 box and the cabinet and silo dryers are made for all three. The weight of one load changes with the crop and its moisture."),
  ("Does the K500 come with a heater?", "No. Use it with a fan heater of at least 2,000 W or a portable diesel heater. The K500M set includes a 5 kW portable diesel heater.")]),
"es": ("Cómo elegir una secadora de frutos secos", [
  ("Cantidad por carga", "La caja secadora K500 admite unos 200–300 kg; las secadoras de armario de 1.300 L, unos 600–800 kg; las de silo, unas 1,5–3,5 t, y las multinivel MX, unas 2–10 t, según el producto y su humedad."),
  ("Fuente de calor", "Elija calefacción eléctrica, de gasóleo, de gas o de pellets según la energía disponible en su finca. Los modelos de pellets también queman cáscara de nuez y de avellana."),
  ("Alimentación", "Las secadoras de armario de 1.300 L y la secadora de silo 2600EMF funcionan con 220 V monofásica. La mayoría de las secadoras de silo y multinivel necesitan 380 V trifásica.")], [
  ("¿Cuánto tardan en secarse las nueces?", "En las secadoras de armario de 1.300 L, las nueces húmedas se secan en unas 30–50 horas."),
  ("¿Sirve la misma secadora para nueces, avellanas y almendras?", "Sí. La caja K500 y las secadoras de armario y de silo están hechas para los tres frutos. El peso de cada carga cambia según el producto y su humedad."),
  ("¿La K500 incluye calefactor?", "No. Se usa con un termoventilador de al menos 2.000 W o con un calefactor portátil de gasóleo. El conjunto K500M incluye un calefactor portátil de gasóleo de 5 kW.")]),
"fr": ("Comment choisir un séchoir à fruits à coque", [
  ("Quantité par charge", "Le caisson de séchage K500 reçoit environ 200–300 kg, les armoires de 1 300 L environ 600–800 kg, les séchoirs à silo environ 1,5–3,5 t et les modèles à étages MX environ 2–10 t, selon le produit et son humidité."),
  ("Source de chaleur", "Choisissez un chauffage électrique, au fioul, au gaz ou aux pellets selon l’énergie disponible sur votre site. Les modèles à pellets brûlent aussi les coques de noix et de noisettes."),
  ("Alimentation", "Les armoires de 1 300 L et le séchoir à silo 2600EMF fonctionnent en 220 V monophasé. La plupart des séchoirs à silo et à étages demandent du 380 V triphasé.")], [
  ("Combien de temps faut-il pour sécher des noix ?", "Dans les armoires de 1 300 L, les noix humides sèchent en 30–50 heures environ."),
  ("Un même séchoir convient-il aux noix, aux noisettes et aux amandes ?", "Oui. Le caisson K500, les armoires et les séchoirs à silo sont conçus pour les trois. Le poids d’une charge varie selon le produit et son humidité."),
  ("Le K500 est-il livré avec un chauffage ?", "Non. Utilisez-le avec un chauffage soufflant d’au moins 2 000 W ou un chauffage portable au fioul. L’ensemble K500M comprend un chauffage portable au fioul de 5 kW.")]),
"ar": ("كيف تختارون مجفف المكسرات", [
  ("كمية الحمولة", "يستوعب صندوق التجفيف K500 نحو 200–300 كغ، ومجففات الخزانة سعة 1,300 لتر نحو 600–800 كغ، ومجففات الصومعة نحو 1.5–3.5 طن، وطرازات MX متعددة الطوابق نحو 2–10 أطنان، حسب المحصول ورطوبته."),
  ("مصدر الحرارة", "اختاروا التسخين بالكهرباء أو الديزل أو الغاز أو البيليت حسب الطاقة المتوفرة لديكم. طرازات البيليت تحرق أيضًا قشور الجوز والبندق."),
  ("الكهرباء", "تعمل مجففات الخزانة سعة 1,300 لتر ومجفف الصومعة 2600EMF بكهرباء 220 فولت أحادية الطور. وتحتاج معظم مجففات الصومعة والمجففات متعددة الطوابق إلى 380 فولت ثلاثية الطور.")], [
  ("كم يستغرق تجفيف الجوز؟", "في مجففات الخزانة سعة 1,300 لتر يجف الجوز الرطب في نحو 30–50 ساعة."),
  ("هل يصلح المجفف نفسه للجوز والبندق واللوز؟", "نعم. صُمم صندوق K500 ومجففات الخزانة والصومعة للأنواع الثلاثة. ويختلف وزن الحمولة حسب المحصول ورطوبته."),
  ("هل يأتي K500 مع سخان؟", "لا. يُستخدم مع مدفأة بمروحة بقدرة 2,000 واط على الأقل أو مع سخان ديزل محمول. أما طقم K500M فيشمل سخان ديزل محمولًا بقدرة 5 كيلوواط.")]),
"ru": ("Как выбрать сушилку для орехов", [
  ("Загрузка", "Четырёхъярусная сушилка K500 принимает около 200–300 кг, шкафные сушилки на 1 300 л — около 600–800 кг, силосные — около 1,5–3,5 т, многоярусные модели MX — около 2–10 т в зависимости от культуры и влажности."),
  ("Источник тепла", "Выбирайте электрический, дизельный, газовый или пеллетный нагрев в зависимости от того, какая энергия доступна на вашей площадке. Пеллетные модели сжигают также скорлупу грецкого ореха и фундука."),
  ("Питание", "Шкафные сушилки на 1 300 л и силосная 2600EMF работают от однофазной сети 220 В. Большинству силосных и многоярусных сушилок нужна трёхфазная сеть 380 В.")], [
  ("Сколько времени сушится грецкий орех?", "В шкафных сушилках на 1 300 л сырой грецкий орех сохнет около 30–50 часов."),
  ("Подойдёт ли одна сушилка для грецкого ореха, фундука и миндаля?", "Да. K500, шкафные и силосные сушилки рассчитаны на все три культуры. Вес одной загрузки зависит от культуры и влажности."),
  ("Входит ли нагреватель в комплект K500?", "Нет. К нему подходит тепловентилятор мощностью не менее 2 000 Вт или переносной дизельный нагреватель. В комплект K500M входит переносной дизельный нагреватель 5 кВт.")]),
"it": ("Come scegliere un essiccatoio per frutta a guscio", [
  ("Quantità per carico", "L’essiccatoio a ripiani K500 accoglie circa 200–300 kg, gli essiccatoi ad armadio da 1.300 L circa 600–800 kg, quelli a silo circa 1,5–3,5 t e i multipiano MX circa 2–10 t, secondo il prodotto e la sua umidità."),
  ("Fonte di calore", "Scegliete il riscaldamento elettrico, a gasolio, a gas o a pellet in base all’energia disponibile nella vostra azienda. I modelli a pellet bruciano anche gusci di noce e di nocciola."),
  ("Alimentazione", "Gli essiccatoi ad armadio da 1.300 L e l’essiccatoio a silo 2600EMF funzionano a 220 V monofase. La maggior parte degli essiccatoi a silo e multipiano richiede 380 V trifase.")], [
  ("Quanto tempo serve per essiccare le noci?", "Negli essiccatoi ad armadio da 1.300 L le noci umide si essiccano in circa 30–50 ore."),
  ("Lo stesso essiccatoio va bene per noci, nocciole e mandorle?", "Sì. Il K500 e gli essiccatoi ad armadio e a silo sono fatti per tutti e tre i prodotti. Il peso di un carico cambia secondo il prodotto e la sua umidità."),
  ("Il K500 comprende il riscaldatore?", "No. Si usa con un termoventilatore da almeno 2.000 W o con un riscaldatore diesel portatile. Il set K500M comprende un riscaldatore diesel portatile da 5 kW.")]),
"tr": ("Kuruyemiş kurutma makinesi nasıl seçilir?", [
  ("Bir yükteki miktar", "K500 kurutma kasası yaklaşık 200–300 kg, 1.300 litrelik kabin tipi makineler yaklaşık 600–800 kg, silo tipi makineler yaklaşık 1,5–3,5 ton, katlı MX modelleri yaklaşık 2–10 ton alır. Miktar ürüne ve neme göre değişir."),
  ("Isı kaynağı", "Elektrikli, motorinli, gazlı ya da peletli ısıtmayı, işletmenizde bulunan enerjiye göre seçin. Peletli modeller ceviz ve fındık kabuğu da yakar."),
  ("Elektrik", "1.300 litrelik kabin tipi makineler ve 2600EMF silo tipi makine 220 V monofaze elektrikle çalışır. Silo tipi ve katlı makinelerin çoğu 380 V trifaze ister.")], [
  ("Ceviz ne kadar sürede kurur?", "1.300 litrelik kabin tipi makinelerde yaş ceviz yaklaşık 30–50 saatte kurur."),
  ("Aynı makine ceviz, fındık ve badem kurutur mu?", "Evet. K500 kasa ile kabin ve silo tipi makineler üçü için de uygundur. Bir yükün ağırlığı ürüne ve neme göre değişir."),
  ("K500 ısıtıcıyla mı gelir?", "Hayır. En az 2.000 W gücünde fanlı bir ısıtıcıyla ya da taşınabilir motorinli ısıtıcıyla kullanılır. K500M setinde 5 kW taşınabilir motorinli ısıtıcı vardır.")]),
},
"Nut Crackers": {
"en": ("How to choose a nut cracker", [
  ("Output", "The manual C1, C3 and C10 suit home use. Among the electric machines, the C25 PRO cracks about 40–70 kg per hour, the CKK45 about 60–80 kg, the CKK300 about 100 kg and the Multicracker50 about 250–450 kg."),
  ("Whole kernels", "Nuts of uniform size crack more cleanly. The CKK200 sorts them by size before cracking and gives 80–95% whole walnut halves; the CKK100 gives about 80%, and up to 95% with graded walnuts."),
  ("Crop", "The CKK100 and CKK300 are made for walnuts; the CKK45, CKK50 and CKK200 for walnuts and hazelnuts. The C25 PRO and Multicracker50 also crack almonds.")], [
  ("Do walnuts have to be sorted by size before cracking?", "Not for the CKK300 and the C25 PRO. The CKK200 sorts the nuts itself. With the CKK100, graded walnuts raise the share of whole halves."),
  ("Which machine also separates the shell?", "The FAN80 cracks hazelnuts and blows the shell away from 30–60% of the kernels. The BFK200 is a complete cracking and shell separation line for almonds."),
  ("Is there a cracker that works without electricity?", "Yes. The C1, C1E, C3, C3A and C10 are hand-operated.")]),
"es": ("Cómo elegir una partidora de frutos secos", [
  ("Producción", "Las manuales C1, C3 y C10 son adecuadas para uso doméstico. Entre las eléctricas, la C25 PRO parte unos 40–70 kg por hora; la CKK45, unos 60–80 kg; la CKK300, unos 100 kg, y la Multicracker50, unos 250–450 kg."),
  ("Granos enteros", "Los frutos de tamaño uniforme se parten mejor. La CKK200 los clasifica por tamaño antes de partir y da un 80–95 % de mitades de nuez enteras; la CKK100 da cerca del 80 %, y hasta el 95 % con nueces calibradas."),
  ("Producto", "Las CKK100 y CKK300 están hechas para nueces; las CKK45, CKK50 y CKK200, para nueces y avellanas. La C25 PRO y la Multicracker50 también parten almendras.")], [
  ("¿Hay que calibrar las nueces antes de partirlas?", "Con la CKK300 y la C25 PRO, no. La CKK200 las clasifica por sí misma. Con la CKK100, las nueces calibradas aumentan el porcentaje de mitades enteras."),
  ("¿Qué máquina separa también la cáscara?", "La FAN80 parte avellanas y separa con aire la cáscara del 30–60 % de los granos. La BFK200 es una línea completa de partido y separación de cáscara para almendras."),
  ("¿Hay alguna partidora que funcione sin electricidad?", "Sí. Las C1, C1E, C3, C3A y C10 son manuales.")]),
"fr": ("Comment choisir un casse-noix", [
  ("Débit", "Les modèles manuels C1, C3 et C10 conviennent à un usage domestique. Parmi les machines électriques, le C25 PRO casse environ 40–70 kg par heure, la CKK45 environ 60–80 kg, la CKK300 environ 100 kg et la Multicracker50 environ 250–450 kg."),
  ("Cerneaux entiers", "Des fruits de taille homogène se cassent plus proprement. La CKK200 les trie par taille avant le cassage et donne 80–95\u00a0% de cerneaux de noix entiers ; la CKK100 en donne environ 80\u00a0%, et jusqu’à 95\u00a0% avec des noix calibrées."),
  ("Produit", "Les CKK100 et CKK300 sont faites pour les noix ; les CKK45, CKK50 et CKK200 pour les noix et les noisettes. Le C25 PRO et la Multicracker50 cassent aussi les amandes.")], [
  ("Faut-il calibrer les noix avant le cassage ?", "Pas avec la CKK300 ni le C25 PRO. La CKK200 les trie elle-même. Avec la CKK100, des noix calibrées augmentent la part de cerneaux entiers."),
  ("Quelle machine sépare aussi les coques ?", "La FAN80 casse les noisettes et sépare par soufflage la coque de 30–60\u00a0% des amandons. La BFK200 est une ligne complète de cassage et de séparation des coques pour les amandes."),
  ("Existe-t-il un casse-noix qui fonctionne sans électricité ?", "Oui. Les C1, C1E, C3, C3A et C10 sont manuels.")]),
"ar": ("كيف تختارون كسارة المكسرات", [
  ("الإنتاجية", "تناسب الطرازات اليدوية C1 وC3 وC10 الاستخدام المنزلي. ومن الآلات الكهربائية يكسر C25 PRO نحو 40–70 كغ في الساعة، وCKK45 نحو 60–80 كغ، وCKK300 نحو 100 كغ، وMulticracker50 نحو 250–450 كغ."),
  ("سلامة اللب", "المكسرات المتجانسة الحجم تُكسر بشكل أنظف. يفرزها CKK200 حسب الحجم قبل الكسر ويعطي 80–95% أنصاف جوز سليمة، ويعطي CKK100 نحو 80% وحتى 95% مع الجوز المدرّج."),
  ("المحصول", "صُمم CKK100 وCKK300 للجوز، وCKK45 وCKK50 وCKK200 للجوز والبندق. ويكسر C25 PRO وMulticracker50 اللوز أيضًا.")], [
  ("هل يجب تدريج الجوز حسب الحجم قبل الكسر؟", "لا يلزم ذلك مع CKK300 وC25 PRO. ويفرز CKK200 الجوز بنفسه. أما مع CKK100 فالجوز المدرّج يرفع نسبة الأنصاف السليمة."),
  ("أي آلة تفصل القشر أيضًا؟", "يكسر FAN80 البندق ويفصل القشر بالهواء عن 30–60% من اللب. أما BFK200 فهو خط كامل لكسر اللوز وفصل قشره."),
  ("هل توجد كسارة تعمل دون كهرباء؟", "نعم. الطرازات C1 وC1E وC3 وC3A وC10 يدوية.")]),
"ru": ("Как выбрать орехокол", [
  ("Производительность", "Ручные C1, C3 и C10 подходят для дома. Из электрических машин C25 PRO колет около 40–70 кг в час, CKK45 — около 60–80 кг, CKK300 — около 100 кг, Multicracker50 — около 250–450 кг."),
  ("Целое ядро", "Орех одного размера колется чище. CKK200 сортирует его по размеру перед колкой и даёт 80–95% целых половинок грецкого ореха; CKK100 — около 80%, а на калиброванном орехе до 95%."),
  ("Культура", "CKK100 и CKK300 предназначены для грецкого ореха, CKK45, CKK50 и CKK200 — для грецкого ореха и фундука. C25 PRO и Multicracker50 колют также миндаль.")], [
  ("Нужно ли калибровать грецкий орех перед колкой?", "Для CKK300 и C25 PRO не нужно. CKK200 сортирует орех сама. На CKK100 калиброванный орех повышает долю целых половинок."),
  ("Какая машина ещё и отделяет скорлупу?", "FAN80 колет фундук и воздухом отделяет скорлупу от 30–60% ядер. BFK200 — полная линия колки миндаля и отделения скорлупы."),
  ("Есть ли орехокол, который работает без электричества?", "Да. C1, C1E, C3, C3A и C10 — ручные.")]),
"it": ("Come scegliere uno schiaccianoci", [
  ("Produzione", "I modelli manuali C1, C3 e C10 sono adatti all’uso domestico. Tra le macchine elettriche, la C25 PRO rompe circa 40–70 kg l’ora, la CKK45 circa 60–80 kg, la CKK300 circa 100 kg e la Multicracker50 circa 250–450 kg."),
  ("Gherigli interi", "I frutti di dimensione uniforme si rompono meglio. La CKK200 li divide per dimensione prima della rottura e dà l’80–95% di mezzi gherigli di noce interi; la CKK100 ne dà circa l’80%, e fino al 95% con noci calibrate."),
  ("Prodotto", "Le CKK100 e CKK300 sono fatte per le noci; le CKK45, CKK50 e CKK200 per noci e nocciole. La C25 PRO e la Multicracker50 rompono anche le mandorle.")], [
  ("Bisogna calibrare le noci prima della rottura?", "Con la CKK300 e la C25 PRO no. La CKK200 le divide da sola. Con la CKK100 le noci calibrate aumentano la percentuale di mezzi gherigli interi."),
  ("Quale macchina separa anche il guscio?", "La FAN80 rompe le nocciole e separa con l’aria il guscio dal 30–60% dei gherigli. La BFK200 è una linea completa di rottura e separazione dei gusci per mandorle."),
  ("C’è uno schiaccianoci che funziona senza elettricità?", "Sì. I modelli C1, C1E, C3, C3A e C10 sono manuali.")]),
"tr": ("Ceviz, badem ve fındık kırma makinesi nasıl seçilir?", [
  ("Kapasite", "Elle çalışan C1, C3 ve C10 ev kullanımına uygundur. Elektrikli makinelerden C25 PRO saatte yaklaşık 40–70 kg, CKK45 yaklaşık 60–80 kg, CKK300 yaklaşık 100 kg, Multicracker50 ise yaklaşık 250–450 kg kırar."),
  ("Bütün iç oranı", "Aynı boydaki ürün daha temiz kırılır. CKK200 kırmadan önce boylarına ayırır ve %80–95 bütün ceviz içi verir; CKK100 yaklaşık %80, boylanmış cevizde %95’e kadar bütün iç verir."),
  ("Ürün", "CKK100 ve CKK300 ceviz içindir; CKK45, CKK50 ve CKK200 ceviz ve fındık kırar. C25 PRO ve Multicracker50 badem de kırar.")], [
  ("Cevizi kırmadan önce boylamak gerekir mi?", "CKK300 ve C25 PRO için gerekmez. CKK200 cevizi kendisi boylar. CKK100’de boylanmış ceviz, bütün iç oranını artırır."),
  ("Hangi makine kabuğu da ayırır?", "FAN80 fındığı kırar ve içlerin %30–60’ını hava ile kabuktan ayırır. BFK200 ise badem için komple kırma ve kabuk ayırma hattıdır."),
  ("Elektriksiz çalışan kırma aleti var mı?", "Evet. C1, C1E, C3, C3A ve C10 elle çalışır.")]),
},
"Almond Hullers": {
"en": ("How to choose an almond huller", [
  ("Capacity", "The BKS130E hulls 400–800 kg per hour, the BKS130T 600–900 kg and the twin-drum BKS3000 2,500–3,500 kg."),
  ("Drive", "The BKS130E runs on 220 V single-phase power. The BKS130T is driven from the tractor PTO and needs no electricity. The BKS3000 has a 5.5 kW motor and needs 380 V three-phase."),
  ("Hulling system", "The BKS130E works with rubber and metal scrapers. In the BKS3000, flexible rubber fingers inside two drums peel the green hull away.")], [
  ("Does the huller also open the hard shell?", "No. These machines remove only the green outer hull. Opening the shell is a separate step for a cracking machine such as the BFK200 almond line."),
  ("Do the machines suit different almond varieties?", "Yes. The BKS130E and the BKS3000 handle local and imported varieties."),
  ("Why is the capacity given as a range?", "Output depends on the crop: how ripe the almonds are and how firmly the hull sits on the shell.")]),
"es": ("Cómo elegir una peladora de almendras", [
  ("Capacidad", "La BKS130E pela 400–800 kg por hora; la BKS130T, 600–900 kg, y la BKS3000 de doble tambor, 2.500–3.500 kg."),
  ("Accionamiento", "La BKS130E funciona con 220 V monofásica. La BKS130T se acciona con la toma de fuerza del tractor y no necesita electricidad. La BKS3000 lleva un motor de 5,5 kW y necesita 380 V trifásica."),
  ("Sistema de pelado", "La BKS130E trabaja con rascadores de goma y de metal. En la BKS3000, unos dedos flexibles de goma dentro de dos tambores retiran la piel verde.")], [
  ("¿La peladora abre también la cáscara dura?", "No. Estas máquinas solo retiran la piel verde exterior. Abrir la cáscara es otro paso, para una máquina de partido como la línea de almendras BFK200."),
  ("¿Sirven para distintas variedades de almendra?", "Sí. La BKS130E y la BKS3000 trabajan con variedades locales e importadas."),
  ("¿Por qué la capacidad se indica como un intervalo?", "La producción depende del producto: de la madurez de las almendras y de lo adherida que esté la piel verde a la cáscara.")]),
"fr": ("Comment choisir une écaleuse à amandes", [
  ("Débit", "La BKS130E écale 400–800 kg par heure, la BKS130T 600–900 kg et la BKS3000 à double tambour 2 500–3 500 kg."),
  ("Entraînement", "La BKS130E fonctionne en 220 V monophasé. La BKS130T est entraînée par la prise de force du tracteur et n’a pas besoin d’électricité. La BKS3000 a un moteur de 5,5 kW et demande du 380 V triphasé."),
  ("Système d’écalage", "La BKS130E travaille avec des racleurs en caoutchouc et en métal. Dans la BKS3000, des doigts souples en caoutchouc placés dans deux tambours retirent le brou vert.")], [
  ("L’écaleuse ouvre-t-elle aussi la coque dure ?", "Non. Ces machines retirent seulement le brou vert extérieur. L’ouverture de la coque est une autre étape, confiée à une machine de cassage comme la ligne pour amandes BFK200."),
  ("Les machines conviennent-elles à différentes variétés d’amandes ?", "Oui. La BKS130E et la BKS3000 traitent les variétés locales et importées."),
  ("Pourquoi le débit est-il indiqué sous forme de fourchette ?", "Le débit dépend de la récolte : de la maturité des amandes et de l’adhérence du brou à la coque.")]),
"ar": ("كيف تختارون آلة تقشير اللوز", [
  ("الطاقة الإنتاجية", "يقشر BKS130E نحو 400–800 كغ في الساعة، وBKS130T نحو 600–900 كغ، وBKS3000 ذو الأسطوانتين نحو 2,500–3,500 كغ."),
  ("مصدر الحركة", "يعمل BKS130E بكهرباء 220 فولت أحادية الطور. ويعمل BKS130T بعمود إدارة الجرار ولا يحتاج إلى كهرباء. أما BKS3000 فمحركه بقدرة 5.5 كيلوواط ويحتاج إلى 380 فولت ثلاثية الطور."),
  ("نظام التقشير", "يعمل BKS130E بكاشطات مطاطية ومعدنية. وفي BKS3000 تزيل أصابع مطاطية مرنة داخل أسطوانتين القشرة الخضراء.")], [
  ("هل تفتح الآلة القشرة الصلبة أيضًا؟", "لا. تزيل هذه الآلات القشرة الخضراء الخارجية فقط. أما فتح القشرة الصلبة فخطوة أخرى لآلة كسر مثل خط اللوز BFK200."),
  ("هل تناسب الآلات أصناف اللوز المختلفة؟", "نعم. يعمل BKS130E وBKS3000 مع الأصناف المحلية والمستوردة."),
  ("لماذا تُذكر الطاقة الإنتاجية كنطاق؟", "لأنها تتوقف على المحصول: درجة نضج اللوز ومدى التصاق القشرة الخضراء بالقشرة الصلبة.")]),
"ru": ("Как выбрать машину для очистки миндаля", [
  ("Производительность", "BKS130E очищает 400–800 кг в час, BKS130T — 600–900 кг, двухбарабанная BKS3000 — 2 500–3 500 кг."),
  ("Привод", "BKS130E работает от однофазной сети 220 В. BKS130T приводится от ВОМ трактора и не требует электричества. У BKS3000 двигатель 5,5 кВт, нужна трёхфазная сеть 380 В."),
  ("Система очистки", "В BKS130E работают резиновые и металлические скребки. В BKS3000 зелёную кожуру снимают гибкие резиновые пальцы внутри двух барабанов.")], [
  ("Вскрывает ли машина твёрдую скорлупу?", "Нет. Эти машины снимают только наружную зелёную кожуру. Колка скорлупы — отдельный этап, например на линии для миндаля BFK200."),
  ("Подходят ли машины для разных сортов миндаля?", "Да. BKS130E и BKS3000 работают с местными и импортными сортами."),
  ("Почему производительность указана диапазоном?", "Она зависит от урожая: от зрелости миндаля и от того, насколько плотно кожура прилегает к скорлупе.")]),
"it": ("Come scegliere una smallatrice per mandorle", [
  ("Capacità", "La BKS130E smalla 400–800 kg l’ora, la BKS130T 600–900 kg e la BKS3000 a doppio tamburo 2.500–3.500 kg."),
  ("Azionamento", "La BKS130E funziona a 220 V monofase. La BKS130T è azionata dalla presa di forza del trattore e non ha bisogno di elettricità. La BKS3000 ha un motore da 5,5 kW e richiede 380 V trifase."),
  ("Sistema di smallatura", "La BKS130E lavora con raschiatori in gomma e metallo. Nella BKS3000 dita flessibili in gomma all’interno di due tamburi tolgono il mallo verde.")], [
  ("La smallatrice apre anche il guscio duro?", "No. Queste macchine tolgono solo il mallo verde esterno. L’apertura del guscio è un’altra fase, per una macchina di rottura come la linea per mandorle BFK200."),
  ("Le macchine sono adatte a diverse varietà di mandorle?", "Sì. La BKS130E e la BKS3000 lavorano varietà locali e importate."),
  ("Perché la capacità è indicata come intervallo?", "La produzione dipende dal raccolto: dalla maturazione delle mandorle e da quanto il mallo aderisce al guscio.")]),
"tr": ("Badem soyma makinesi nasıl seçilir?", [
  ("Kapasite", "BKS130E saatte 400–800 kg, BKS130T 600–900 kg, çift tamburlu BKS3000 ise 2.500–3.500 kg badem soyar."),
  ("Tahrik", "BKS130E 220 V monofaze elektrikle çalışır. BKS130T traktörün kuyruk milinden güç alır, elektrik gerektirmez. BKS3000’de 5,5 kW motor vardır; 380 V trifaze ister."),
  ("Soyma sistemi", "BKS130E kauçuk ve metal sıyırıcılarla çalışır. BKS3000’de iki tamburun içindeki esnek kauçuk parmaklar yeşil kabuğu alır.")], [
  ("Makine bademin sert kabuğunu da kırar mı?", "Hayır. Bu makineler yalnız dıştaki yeşil kabuğu alır. Sert kabuğu kırmak ayrı bir adımdır; bunun için BFK200 badem hattı gibi bir kırma makinesi gerekir."),
  ("Farklı badem çeşitlerine uygun mu?", "Evet. BKS130E ve BKS3000 yerli ve yabancı çeşitlerle çalışır."),
  ("Kapasite neden aralık olarak veriliyor?", "Kapasite ürüne bağlıdır: bademin olgunluğu ve yeşil kabuğun sert kabuğa ne kadar sıkı tutunduğu sonucu değiştirir.")]),
},
"Olive Harvesters": {
"en": ("How to choose an olive harvester", [
  ("Your own engine or a complete machine", "The HMX4 attachment works with the engine of your backpack brush cutter. If you do not have one, choose the HMX4 with the 63 cc engine or with the Kawasaki TJ53E engine."),
  ("Compatibility", "There are separate HMX4 versions for the Stihl FR450, the Oleo-Mac 453BP Ergo and BG520-type brush cutters. Write the brand and model of your brush cutter in the order note."),
  ("Weight", "The complete machines weigh 13.5 kg with the 63 cc engine and 13 kg with the Kawasaki engine. The engine is carried on the back, and the gearbox at the tip of the arm weighs 1.56 kg.")], [
  ("Is the engine included with the attachment?", "No. The attachment versions use the engine of your own brush cutter. The 63 cc and Kawasaki models come with an engine."),
  ("How fast does the HMX4 shake?", "The models with an engine make 3,500 strokes per minute. The arm is 220 cm long."),
  ("Which harness fits my machine?", "Look at the sides of the metal backpack frame: the HMA100 is for straight sides, the HMA100K for curved sides.")]),
"es": ("Cómo elegir una vareadora de aceitunas", [
  ("Motor propio o máquina completa", "El accesorio HMX4 trabaja con el motor de su desbrozadora de mochila. Si no tiene una, elija la HMX4 con motor de 63 cc o con motor Kawasaki TJ53E."),
  ("Compatibilidad", "Hay versiones distintas de la HMX4 para la Stihl FR450, la Oleo-Mac 453BP Ergo y las desbrozadoras tipo BG520. Indique la marca y el modelo de su desbrozadora en la nota del pedido."),
  ("Peso", "Las máquinas completas pesan 13,5 kg con el motor de 63 cc y 13 kg con el motor Kawasaki. El motor se lleva a la espalda y la reductora del extremo del brazo pesa 1,56 kg.")], [
  ("¿El accesorio incluye el motor?", "No. Las versiones de accesorio usan el motor de su propia desbrozadora. Los modelos de 63 cc y Kawasaki llevan motor."),
  ("¿A qué velocidad vibra la HMX4?", "Los modelos con motor dan 3.500 golpes por minuto. El brazo mide 220 cm."),
  ("¿Qué arnés es el adecuado para mi máquina?", "Mire los laterales del bastidor metálico de mochila: el HMA100 es para laterales rectos y el HMA100K, para laterales curvos.")]),
"fr": ("Comment choisir une récolteuse d’olives", [
  ("Votre moteur ou une machine complète", "L’accessoire HMX4 fonctionne avec le moteur de votre débroussailleuse à dos. Si vous n’en avez pas, choisissez la HMX4 à moteur 63 cm³ ou à moteur Kawasaki TJ53E."),
  ("Compatibilité", "Il existe des versions HMX4 distinctes pour la Stihl FR450, l’Oleo-Mac 453BP Ergo et les débroussailleuses type BG520. Indiquez la marque et le modèle de votre débroussailleuse dans la note de commande."),
  ("Poids", "Les machines complètes pèsent 13,5 kg avec le moteur 63 cm³ et 13 kg avec le moteur Kawasaki. Le moteur se porte sur le dos et le boîtier en bout de perche pèse 1,56 kg.")], [
  ("Le moteur est-il fourni avec l’accessoire ?", "Non. Les versions accessoires utilisent le moteur de votre propre débroussailleuse. Les modèles 63 cm³ et Kawasaki sont livrés avec un moteur."),
  ("À quelle vitesse la HMX4 secoue-t-elle ?", "Les modèles à moteur donnent 3 500 coups par minute. La perche mesure 220 cm."),
  ("Quel harnais convient à ma machine ?", "Regardez les côtés du cadre dorsal métallique : le HMA100 convient aux côtés droits, le HMA100K aux côtés courbés.")]),
"ar": ("كيف تختارون آلة حصاد الزيتون", [
  ("محرككم الحالي أم آلة كاملة", "يعمل ملحق HMX4 بمحرك آلة قص الأعشاب الظهرية التي لديكم. وإذا لم تكن لديكم آلة، فاختاروا HMX4 بمحرك 63 سم³ أو بمحرك Kawasaki TJ53E."),
  ("التوافق", "توجد إصدارات منفصلة من HMX4 لآلات Stihl FR450 وOleo-Mac 453BP Ergo وآلات قص الأعشاب من نوع BG520. اكتبوا ماركة آلتكم وطرازها في ملاحظة الطلب."),
  ("الوزن", "تزن الآلة الكاملة 13.5 كغ بمحرك 63 سم³ و13 كغ بمحرك Kawasaki. يُحمل المحرك على الظهر، وتزن علبة التروس في طرف الذراع 1.56 كغ.")], [
  ("هل يأتي المحرك مع الملحق؟", "لا. تستخدم إصدارات الملحق محرك آلتكم. أما طرازا 63 سم³ وKawasaki فيأتيان مع محرك."),
  ("ما سرعة الهز في HMX4؟", "تعطي الطرازات المزودة بمحرك 3,500 هزة في الدقيقة، وطول الذراع 220 سم."),
  ("أي حزام حمل يناسب آلتي؟", "انظروا إلى جانبي إطار الظهر المعدني: HMA100 للجوانب المستقيمة وHMA100K للجوانب المنحنية.")]),
"ru": ("Как выбрать сборщик маслин", [
  ("Свой двигатель или готовая машина", "Насадка HMX4 работает от двигателя вашей ранцевой мотокосы. Если мотокосы нет, выберите HMX4 с двигателем 63 см³ или с двигателем Kawasaki TJ53E."),
  ("Совместимость", "Для Stihl FR450, Oleo-Mac 453BP Ergo и мотокос типа BG520 есть отдельные версии HMX4. Укажите марку и модель мотокосы в примечании к заказу."),
  ("Вес", "Готовая машина весит 13,5 кг с двигателем 63 см³ и 13 кг с двигателем Kawasaki. Двигатель находится за спиной, редуктор на конце штанги весит 1,56 кг.")], [
  ("Входит ли двигатель в комплект насадки?", "Нет. Насадка работает от двигателя вашей мотокосы. Модели 63 см³ и Kawasaki поставляются с двигателем."),
  ("С какой частотой встряхивает HMX4?", "Модели с двигателем делают 3 500 ударов в минуту. Длина штанги 220 см."),
  ("Какой ремень подойдёт к моей машине?", "Посмотрите на боковины металлической ранцевой рамы: HMA100 — для прямых, HMA100K — для изогнутых.")]),
"it": ("Come scegliere un abbacchiatore per olive", [
  ("Il vostro motore o una macchina completa", "L’accessorio HMX4 lavora con il motore del vostro decespugliatore a zaino. Se non ne avete uno, scegliete l’HMX4 con motore da 63 cc o con motore Kawasaki TJ53E."),
  ("Compatibilità", "Esistono versioni HMX4 distinte per Stihl FR450, Oleo-Mac 453BP Ergo e decespugliatori tipo BG520. Indicate marca e modello del decespugliatore nella nota dell’ordine."),
  ("Peso", "Le macchine complete pesano 13,5 kg con il motore da 63 cc e 13 kg con il motore Kawasaki. Il motore si porta sulla schiena e la testa all’estremità dell’asta pesa 1,56 kg.")], [
  ("Il motore è compreso con l’accessorio?", "No. Le versioni accessorio usano il motore del vostro decespugliatore. I modelli da 63 cc e Kawasaki sono forniti con il motore."),
  ("A che velocità scuote l’HMX4?", "I modelli con motore danno 3.500 colpi al minuto. L’asta è lunga 220 cm."),
  ("Quale imbracatura è adatta alla mia macchina?", "Guardate i lati del telaio a zaino in metallo: l’HMA100 è per lati dritti, l’HMA100K per lati curvi.")]),
"tr": ("Zeytin hasat makinesi nasıl seçilir?", [
  ("Kendi motorunuz mu, komple makine mi?", "HMX4 aparatı, elinizdeki sırt tipi tırpanın motoruyla çalışır. Tırpanınız yoksa 63 cc motorlu ya da Kawasaki TJ53E motorlu HMX4’ü seçin."),
  ("Uyumluluk", "Stihl FR450, Oleo-Mac 453BP Ergo ve BG520 tipi tırpanlar için ayrı HMX4 modelleri vardır. Tırpanınızın marka ve modelini sipariş notuna yazın."),
  ("Ağırlık", "Komple makine 63 cc motorla 13,5 kg, Kawasaki motorla 13 kg gelir. Motor sırtta taşınır; kolun ucundaki şanzıman 1,56 kg’dır.")], [
  ("Aparatla birlikte motor geliyor mu?", "Hayır. Aparat modelleri kendi tırpanınızın motorunu kullanır. 63 cc ve Kawasaki modelleri motorludur."),
  ("HMX4 ne kadar hızlı silkeler?", "Motorlu modeller dakikada 3.500 vuruş yapar. Kol 220 cm uzunluğundadır."),
  ("Makineme hangi askı uyar?", "Metal sırt iskeletinin yanlarına bakın: HMA100 düz yanlı, HMA100K kavisli yanlı iskeletler içindir.")]),
},
"Tree Shakers": {
"en": ("How to choose a tree shaker", [
  ("Stroke", "The stroke is the distance the machine pulls and releases the tree: 6 cm on the Vibrope X and Vibrope Eco, 10 cm on the Vibrope, adjustable to 6, 8 or 12 cm on the rope Vibrope Master, and 10, 12 or 14 cm on its sling version and the VEGA."),
  ("Rope or sling", "The Vibrope models connect to the tree with a rope. One version of the Vibrope Master uses a 5 m polyester sling instead, and the VEGA comes with both a steel rope and a sling."),
  ("Crop", "The Vibrope is used on walnut, almond, olive and pistachio trees. The Vibrope Eco and the short-rope Master are intended for olives; the VEGA is a walnut harvester.")], [
  ("How long should the rope be?", "About 4–6 m on young trees and 8–10 m on mature trees. In olive groves a shorter rope works better, so the short-rope Master comes with a 6 m rope."),
  ("Do I need a tractor?", "Yes. All the rope shakers in this category are driven from the tractor PTO."),
  ("How does a rope tree shaker work?", "A rope from the machine is tied to the tree. The machine pulls and releases that point rapidly, which shakes the crop down.")]),
"es": ("Cómo elegir un vibrador de árboles", [
  ("Carrera", "La carrera es la distancia en que la máquina tira del árbol y lo suelta: 6 cm en los Vibrope X y Vibrope Eco, 10 cm en el Vibrope, regulable a 6, 8 o 12 cm en el Vibrope Master de cable, y a 10, 12 o 14 cm en su versión con eslinga y en la VEGA."),
  ("Cable o eslinga", "Los modelos Vibrope se unen al árbol con un cable. Una versión del Vibrope Master usa en su lugar una eslinga de poliéster de 5 m, y la VEGA incluye cable de acero y eslinga."),
  ("Cultivo", "El Vibrope se usa en nogales, almendros, olivos y pistacheros. El Vibrope Eco y el Master de cable corto están pensados para el olivar; la VEGA es una cosechadora de nueces.")], [
  ("¿Qué longitud debe tener el cable?", "Unos 4–6 m en árboles jóvenes y 8–10 m en árboles adultos. En el olivar conviene un cable más corto; por eso el Master de cable corto lleva uno de 6 m."),
  ("¿Necesito un tractor?", "Sí. Todos los vibradores de esta categoría se accionan con la toma de fuerza del tractor."),
  ("¿Cómo funciona un vibrador de cuerda?", "Un cable une la máquina con el árbol. La máquina tira de ese punto y lo suelta con rapidez, y así hace caer el fruto.")]),
"fr": ("Comment choisir un secoueur d’arbres", [
  ("Course", "La course est la distance sur laquelle la machine tire puis relâche l’arbre : 6 cm sur les Vibrope X et Vibrope Eco, 10 cm sur le Vibrope, réglable à 6, 8 ou 12 cm sur le Vibrope Master à câble, et à 10, 12 ou 14 cm sur sa version à élingue et sur la VEGA."),
  ("Câble ou élingue", "Les modèles Vibrope sont reliés à l’arbre par un câble. Une version du Vibrope Master utilise à la place une élingue en polyester de 5 m, et la VEGA est livrée avec un câble acier et une élingue."),
  ("Culture", "Le Vibrope s’utilise sur les noyers, amandiers, oliviers et pistachiers. Le Vibrope Eco et le Master à câble court sont prévus pour les olives ; la VEGA est une récolteuse à noix.")], [
  ("Quelle longueur de câble faut-il ?", "Environ 4–6 m sur les jeunes arbres et 8–10 m sur les arbres adultes. Pour les oliviers, un câble plus court donne de meilleurs résultats ; le Master à câble court est donc livré avec un câble de 6 m."),
  ("Faut-il un tracteur ?", "Oui. Tous les secoueurs de cette catégorie sont entraînés par la prise de force du tracteur."),
  ("Comment fonctionne un secoueur à câble ?", "Un câble relie la machine à l’arbre. La machine tire puis relâche rapidement ce point, ce qui fait tomber les fruits.")]),
"ar": ("كيف تختارون هزاز الأشجار", [
  ("مسافة الهز", "هي المسافة التي تشد بها الآلة الشجرة ثم ترخيها: 6 سم في Vibrope X وVibrope Eco، و10 سم في Vibrope، وقابلة للضبط على 6 أو 8 أو 12 سم في Vibrope Master ذي الحبل، وعلى 10 أو 12 أو 14 سم في إصداره ذي الحمالة وفي VEGA."),
  ("حبل أم حمالة", "ترتبط طرازات Vibrope بالشجرة بحبل. ويستخدم أحد إصدارات Vibrope Master بدلًا منه حمالة بوليستر بطول 5 م، ويأتي VEGA مع حبل فولاذي وحمالة معًا."),
  ("المحصول", "يُستخدم Vibrope لأشجار الجوز واللوز والزيتون والفستق. أما Vibrope Eco وطراز Master ذو الحبل القصير فمخصصان للزيتون، وVEGA آلة لحصاد الجوز.")], [
  ("ما الطول المناسب للحبل؟", "نحو 4–6 م للأشجار الفتية و8–10 م للأشجار الكبيرة. ومع الزيتون يعطي الحبل الأقصر نتيجة أفضل، لذلك يأتي Master ذو الحبل القصير بحبل طوله 6 م."),
  ("هل أحتاج إلى جرار؟", "نعم. جميع هزازات هذه الفئة تعمل بعمود إدارة الجرار."),
  ("كيف يعمل هزاز الأشجار بالحبل؟", "يُربط حبل الآلة بالشجرة، فتشد الآلة نقطة الربط وترخيها بسرعة فيتساقط المحصول.")]),
"ru": ("Как выбрать трясун деревьев", [
  ("Ход", "Ход — это расстояние, на которое машина натягивает и отпускает дерево: 6 см у Vibrope X и Vibrope Eco, 10 см у Vibrope, регулируемый 6, 8 или 12 см у Vibrope Master с тросом и 10, 12 или 14 см у его версии со стропом и у VEGA."),
  ("Трос или строп", "Модели Vibrope соединяются с деревом тросом. В одной из версий Vibrope Master вместо него используется полиэфирный строп 5 м, а VEGA поставляется и со стальным тросом, и со стропом."),
  ("Культура", "Vibrope применяют на грецком орехе, миндале, оливе и фисташке. Vibrope Eco и Master с коротким тросом рассчитаны на маслины, VEGA — машина для уборки грецкого ореха.")], [
  ("Какой длины должен быть трос?", "Около 4–6 м на молодых деревьях и 8–10 м на взрослых. Для маслин лучше более короткий трос, поэтому Master с коротким тросом поставляется с тросом 6 м."),
  ("Нужен ли трактор?", "Да. Все тросовые трясуны этой категории работают от ВОМ трактора."),
  ("Как работает тросовый трясун?", "Трос от машины закрепляют на дереве. Машина быстро натягивает и отпускает эту точку, и урожай осыпается.")]),
"it": ("Come scegliere uno scuotitore", [
  ("Corsa", "La corsa è la distanza con cui la macchina tira e rilascia l’albero: 6 cm sui Vibrope X e Vibrope Eco, 10 cm sul Vibrope, regolabile a 6, 8 o 12 cm sul Vibrope Master a fune e a 10, 12 o 14 cm sulla sua versione a fascia e sul VEGA."),
  ("Fune o fascia", "I modelli Vibrope si collegano all’albero con una fune. Una versione del Vibrope Master usa invece una fascia in poliestere da 5 m, mentre il VEGA è fornito sia con fune d’acciaio sia con fascia."),
  ("Coltura", "Il Vibrope si usa su noci, mandorli, olivi e pistacchi. Il Vibrope Eco e il Master a fune corta sono pensati per le olive; il VEGA è uno scuotitore per noci.")], [
  ("Quanto deve essere lunga la fune?", "Circa 4–6 m sugli alberi giovani e 8–10 m sugli alberi adulti. Per le olive è meglio una fune più corta: il Master a fune corta è fornito con una fune da 6 m."),
  ("Serve un trattore?", "Sì. Tutti gli scuotitori di questa categoria sono azionati dalla presa di forza del trattore."),
  ("Come funziona uno scuotitore a fune?", "Una fune collega la macchina all’albero. La macchina tira e rilascia rapidamente quel punto e fa cadere i frutti.")]),
"tr": ("Ağaç silkeleme makinesi nasıl seçilir?", [
  ("Silkeleme mesafesi", "Makinenin ağacı çekip bıraktığı mesafedir: Vibrope X ve Vibrope Eco’da 6 cm, Vibrope’da 10 cm’dir. Halatlı Vibrope Master’da 6, 8 veya 12 cm’ye, sapanlı Vibrope Master ile VEGA’da 10, 12 veya 14 cm’ye ayarlanır."),
  ("Halat mı, sapan mı?", "Vibrope modelleri ağaca halatla bağlanır. Vibrope Master’ın bir modelinde halat yerine 5 m polyester sapan kullanılır; VEGA hem çelik halat hem sapanla gelir."),
  ("Ürün", "Vibrope ceviz, badem, zeytin ve antep fıstığı ağaçlarında kullanılır. Vibrope Eco ve kısa halatlı Master zeytin içindir; VEGA ceviz hasat makinesidir.")], [
  ("Halat ne kadar uzun olmalı?", "Genç ağaçlarda yaklaşık 4–6 m, yaşlı ağaçlarda 8–10 m kullanılır. Zeytinde kısa halat daha iyi sonuç verir; kısa halatlı Master bu yüzden 6 m halatla gelir."),
  ("Traktör gerekir mi?", "Evet. Bu kategorideki halatlı makinelerin tümü traktörün kuyruk milinden çalışır."),
  ("Halatlı ağaç silkeleme makinesi nasıl çalışır?", "Makineden gelen halat ağaca bağlanır. Makine bu noktayı hızla çekip bırakır ve ürünü düşürür.")]),
},
"Mills & Feed Machines": {
"en": ("How to choose a mill or feed machine", [
  ("What you want to make", "For flour at home, choose the GM100 or GM200 stone mill. The Euromill models grind grain and pulses, the DFC9 grinds feed, the OH-FP150 and Pelletmaster make pellets, and the MT50, MT100 and CTA1500 shell corn."),
  ("Hourly output", "The GM100 makes about 5–6 kg of flour per hour, the GM200 about 9–10 kg and the DM1509 about 40–60 kg. The Euromill models grind 100–120 kg fine or 300–350 kg coarse, and the DFC9 grinds 400–600 kg of feed."),
  ("Power supply", "The flour mills, the Euromill models, the DFC9 and the CTA1500 run on 220 V single-phase power. The OH-FP150 and Pelletmaster need 380 V.")], [
  ("How finely does the Euromill 25 grind?", "It comes with four screens: 2, 4, 6 and 8 mm. You change the screen to go from fine flour to coarse grinding."),
  ("Can the CTA1500 shell damp corn?", "No. It is suitable only for fully dry cobs, which it shells at up to 2,500 kg per hour."),
  ("What size are the pellets from the OH-FP150?", "The standard die has 3.8 mm holes, which sets the pellet diameter. The machine makes up to 150 kg of pellets per hour.")]),
"es": ("Cómo elegir un molino o una máquina de pienso", [
  ("Qué quiere producir", "Para harina en casa, elija el molino de piedra GM100 o GM200. Los Euromill muelen cereales y legumbres, el DFC9 muele pienso, las OH-FP150 y Pelletmaster hacen pellets, y las MT50, MT100 y CTA1500 desgranan maíz."),
  ("Producción por hora", "El GM100 hace unos 5–6 kg de harina por hora; el GM200, unos 9–10 kg, y el DM1509, unos 40–60 kg. Los Euromill muelen 100–120 kg en fino o 300–350 kg en grueso, y el DFC9, 400–600 kg de pienso."),
  ("Alimentación", "Los molinos de harina, los Euromill, el DFC9 y la CTA1500 funcionan con 220 V monofásica. Las OH-FP150 y Pelletmaster necesitan 380 V.")], [
  ("¿Qué finura alcanza el Euromill 25?", "Incluye cuatro cribas: 2, 4, 6 y 8 mm. Cambiando la criba se pasa de harina fina a molienda gruesa."),
  ("¿La CTA1500 desgrana maíz húmedo?", "No. Solo sirve para mazorcas totalmente secas, que desgrana a razón de hasta 2.500 kg por hora."),
  ("¿Qué tamaño tienen los pellets de la OH-FP150?", "La matriz estándar tiene agujeros de 3,8 mm, que determinan el diámetro del pellet. La máquina hace hasta 150 kg de pellets por hora.")]),
"fr": ("Comment choisir un moulin ou une machine d’alimentation", [
  ("Ce que vous voulez produire", "Pour la farine à la maison, choisissez le moulin à meule de pierre GM100 ou GM200. Les Euromill broient céréales et légumineuses, le DFC9 broie les aliments du bétail, les OH-FP150 et Pelletmaster font des granulés, et les MT50, MT100 et CTA1500 égrènent le maïs."),
  ("Débit horaire", "Le GM100 produit environ 5–6 kg de farine par heure, le GM200 environ 9–10 kg et le DM1509 environ 40–60 kg. Les Euromill broient 100–120 kg en fin ou 300–350 kg en grossier, et le DFC9 broie 400–600 kg d’aliments."),
  ("Alimentation", "Les moulins à farine, les Euromill, le DFC9 et la CTA1500 fonctionnent en 220 V monophasé. Les OH-FP150 et Pelletmaster demandent du 380 V.")], [
  ("Quelle finesse obtient-on avec l’Euromill 25 ?", "Il est livré avec quatre grilles : 2, 4, 6 et 8 mm. Il suffit de changer de grille pour passer d’une farine fine à une mouture grossière."),
  ("La CTA1500 égrène-t-elle du maïs humide ?", "Non. Elle convient uniquement aux épis bien secs, qu’elle égrène jusqu’à 2 500 kg par heure."),
  ("Quelle est la taille des granulés de l’OH-FP150 ?", "La filière standard a des trous de 3,8 mm, qui fixent le diamètre des granulés. La machine produit jusqu’à 150 kg de granulés par heure.")]),
"ar": ("كيف تختارون مطحنة أو آلة أعلاف", [
  ("ماذا تريدون أن تنتجوا", "للدقيق في المنزل اختاروا مطحنة الحجر GM100 أو GM200. تطحن طرازات Euromill الحبوب والبقوليات، ويطحن DFC9 الأعلاف، وينتج OH-FP150 وPelletmaster الحبيبات، وتفرّط MT50 وMT100 وCTA1500 الذرة."),
  ("الإنتاج في الساعة", "ينتج GM100 نحو 5–6 كغ من الدقيق في الساعة، وGM200 نحو 9–10 كغ، وDM1509 نحو 40–60 كغ. وتطحن طرازات Euromill نحو 100–120 كغ ناعمًا أو 300–350 كغ خشنًا، ويطحن DFC9 نحو 400–600 كغ من العلف."),
  ("الكهرباء", "تعمل مطاحن الدقيق وطرازات Euromill وDFC9 وCTA1500 بكهرباء 220 فولت أحادية الطور. ويحتاج OH-FP150 وPelletmaster إلى 380 فولت.")], [
  ("ما درجة نعومة الطحن في Euromill 25؟", "يأتي مع أربعة مناخل: 2 و4 و6 و8 مم. ويكفي تغيير المنخل للانتقال من الدقيق الناعم إلى الطحن الخشن."),
  ("هل يفرّط CTA1500 الذرة الرطبة؟", "لا. يصلح فقط للكيزان الجافة تمامًا، ويفرّطها بمعدل يصل إلى 2,500 كغ في الساعة."),
  ("ما حجم حبيبات OH-FP150؟", "ثقوب القالب القياسي 3.8 مم، وهي التي تحدد قطر الحبيبات. وتنتج الآلة حتى 150 كغ من الحبيبات في الساعة.")]),
"ru": ("Как выбрать мельницу или кормовую машину", [
  ("Что вы хотите получить", "Для домашней муки выберите каменную мельницу GM100 или GM200. Модели Euromill мелют зерно и бобовые, DFC9 измельчает корм, OH-FP150 и Pelletmaster делают гранулы, а MT50, MT100 и CTA1500 лущат кукурузу."),
  ("Производительность", "GM100 даёт около 5–6 кг муки в час, GM200 — около 9–10 кг, DM1509 — около 40–60 кг. Модели Euromill мелют 100–120 кг мелко или 300–350 кг крупно, DFC9 — 400–600 кг корма."),
  ("Питание", "Мельницы для муки, модели Euromill, DFC9 и CTA1500 работают от однофазной сети 220 В. Для OH-FP150 и Pelletmaster нужно 380 В.")], [
  ("Насколько мелко мелет Euromill 25?", "В комплекте четыре сита: 2, 4, 6 и 8 мм. Сменив сито, вы переходите от мелкой муки к крупному помолу."),
  ("Можно ли лущить на CTA1500 влажную кукурузу?", "Нет. Машина подходит только для полностью сухих початков и лущит до 2 500 кг в час."),
  ("Какого размера гранулы у OH-FP150?", "Диаметр гранул задают отверстия стандартной матрицы — 3,8 мм. Машина делает до 150 кг гранул в час.")]),
"it": ("Come scegliere un mulino o una macchina per mangimi", [
  ("Che cosa volete produrre", "Per la farina in casa scegliete il mulino a pietra GM100 o GM200. Gli Euromill macinano cereali e legumi, il DFC9 macina mangimi, le OH-FP150 e Pelletmaster fanno pellet e le MT50, MT100 e CTA1500 sgranano il mais."),
  ("Produzione oraria", "Il GM100 produce circa 5–6 kg di farina l’ora, il GM200 circa 9–10 kg e il DM1509 circa 40–60 kg. Gli Euromill macinano 100–120 kg fini o 300–350 kg grossolani, e il DFC9 macina 400–600 kg di mangime."),
  ("Alimentazione", "I mulini per farina, gli Euromill, il DFC9 e la CTA1500 funzionano a 220 V monofase. Le OH-FP150 e Pelletmaster richiedono 380 V.")], [
  ("Quanto macina fine l’Euromill 25?", "È fornito con quattro griglie: 2, 4, 6 e 8 mm. Cambiando la griglia si passa dalla farina fine alla macinatura grossolana."),
  ("La CTA1500 sgrana il mais umido?", "No. È adatta solo a pannocchie ben secche, che sgrana fino a 2.500 kg l’ora."),
  ("Che dimensione hanno i pellet dell’OH-FP150?", "La trafila standard ha fori da 3,8 mm, che determinano il diametro del pellet. La macchina produce fino a 150 kg di pellet l’ora.")]),
"tr": ("Değirmen ve yem makinesi nasıl seçilir?", [
  ("Ne üreteceksiniz?", "Evde un için GM100 veya GM200 taş değirmeni seçin. Euromill modelleri hububat ve bakliyat, DFC9 yem öğütür; OH-FP150 ve Pelletmaster pelet yapar; MT50, MT100 ve CTA1500 mısır taneler."),
  ("Saatlik kapasite", "GM100 saatte yaklaşık 5–6 kg, GM200 yaklaşık 9–10 kg, DM1509 yaklaşık 40–60 kg un yapar. Euromill modelleri 100–120 kg ince ya da 300–350 kg iri, DFC9 ise 400–600 kg yem öğütür."),
  ("Elektrik", "Un değirmenleri ile Euromill, DFC9 ve CTA1500 modelleri 220 V monofaze elektrikle çalışır. OH-FP150 ve Pelletmaster 380 V ister.")], [
  ("Euromill 25 ne kadar ince öğütür?", "Makineyle 2, 4, 6 ve 8 mm’lik dört elek gelir. Elek değiştirerek ince undan iri kırmaya geçersiniz."),
  ("CTA1500 nemli mısırı taneler mi?", "Hayır. Yalnız tamamen kurumuş koçanlar içindir; bunları saatte 2.500 kg’a kadar taneler."),
  ("OH-FP150’nin pelet çapı nedir?", "Standart kalıbın delikleri 3,8 mm’dir; pelet çapını bu belirler. Makine saatte 150 kg’a kadar pelet üretir.")]),
},
"Sorting & Grading": {
"en": ("How to choose a sorting or grading machine", [
  ("The step you need", "For in-shell walnuts, the Boost 1900Z, 3200Z and 5100Z remove empty and rotten nuts, and the drum graders sort by size. After cracking, the Boost 500Z blows the shell away and the CKA300 separates walnut kernels from shell."),
  ("Number of sizes", "The B130 and C200E sort walnuts into three sizes. The C300E sorts them into four, with standard steps at 28, 32 and 36 mm."),
  ("Hourly capacity", "The B130 grades 200–300 kg per hour, the C200E 800–1,000 kg and the C200E XL 1,500–1,800 kg. The Boost 1900Z cleans 500–700 kg and the Boost 5100Z 2,000–3,000 kg.")], [
  ("How are empty and rotten walnuts separated?", "By air and weight difference. Empty and rotten walnuts are lighter than good ones, so the air stream blows them out."),
  ("Is there a grader for hazelnuts?", "Yes. The B130F sorts in-shell hazelnuts into three sizes through 16 mm and 18 mm holes, at 300–400 kg per hour."),
  ("How much shell does the Boost 500Z separate after cracking?", "The separation rate is 70–95% for hazelnuts, 60–90% for almonds and 20–40% for walnuts.")]),
"es": ("Cómo elegir una máquina de limpieza o calibrado", [
  ("El paso que necesita", "Para nueces con cáscara, las Boost 1900Z, 3200Z y 5100Z retiran las vacías y podridas, y las calibradoras de tambor las clasifican por tamaño. Después del partido, la Boost 500Z separa la cáscara con aire y la CKA300 separa el grano de nuez de la cáscara."),
  ("Número de tamaños", "Las B130 y C200E clasifican las nueces en tres tamaños. La C300E las clasifica en cuatro, con pasos estándar de 28, 32 y 36 mm."),
  ("Capacidad por hora", "La B130 calibra 200–300 kg por hora; la C200E, 800–1.000 kg, y la C200E XL, 1.500–1.800 kg. La Boost 1900Z limpia 500–700 kg y la Boost 5100Z, 2.000–3.000 kg.")], [
  ("¿Cómo se separan las nueces vacías y podridas?", "Con aire y por diferencia de peso. Las nueces vacías y podridas pesan menos que las buenas y la corriente de aire las expulsa."),
  ("¿Hay una calibradora para avellanas?", "Sí. La B130F clasifica avellanas con cáscara en tres tamaños con agujeros de 16 mm y 18 mm, a 300–400 kg por hora."),
  ("¿Cuánta cáscara separa la Boost 500Z después del partido?", "La tasa de separación es del 70–95 % en avellanas, del 60–90 % en almendras y del 20–40 % en nueces.")]),
"fr": ("Comment choisir une machine de tri ou de calibrage", [
  ("L’étape à traiter", "Pour les noix en coque, les Boost 1900Z, 3200Z et 5100Z retirent les noix vides et pourries, et les calibreuses à tambour trient par taille. Après le cassage, le Boost 500Z sépare les coques par soufflage et le CKA300 sépare les cerneaux des coques."),
  ("Nombre de calibres", "Les B130 et C200E trient les noix en trois calibres. La C300E les trie en quatre, avec des seuils standard de 28, 32 et 36 mm."),
  ("Débit horaire", "La B130 calibre 200–300 kg par heure, la C200E 800–1 000 kg et la C200E XL 1 500–1 800 kg. Le Boost 1900Z nettoie 500–700 kg et le Boost 5100Z 2 000–3 000 kg.")], [
  ("Comment les noix vides et pourries sont-elles séparées ?", "Par l’air et la différence de poids. Les noix vides et pourries sont plus légères que les bonnes, et le flux d’air les évacue."),
  ("Existe-t-il une calibreuse pour noisettes ?", "Oui. La B130F trie les noisettes en coque en trois calibres à travers des trous de 16 mm et 18 mm, à 300–400 kg par heure."),
  ("Quelle part des coques le Boost 500Z sépare-t-il après le cassage ?", "Le taux de séparation est de 70–95\u00a0% pour les noisettes, de 60–90\u00a0% pour les amandes et de 20–40\u00a0% pour les noix.")]),
"ar": ("كيف تختارون آلة الفرز أو التدريج", [
  ("الخطوة المطلوبة", "للجوز بقشره تزيل Boost 1900Z و3200Z و5100Z الحبات الفارغة والفاسدة، وتفرز آلات التدريج الأسطوانية حسب الحجم. وبعد الكسر يفصل Boost 500Z القشر بالهواء، ويفصل CKA300 لب الجوز عن القشر."),
  ("عدد الأحجام", "يفرز B130 وC200E الجوز إلى ثلاثة أحجام. ويفرزه C300E إلى أربعة أحجام بدرجات قياسية 28 و32 و36 مم."),
  ("الإنتاج في الساعة", "يدرّج B130 نحو 200–300 كغ في الساعة، وC200E نحو 800–1,000 كغ، وC200E XL نحو 1,500–1,800 كغ. وينظف Boost 1900Z نحو 500–700 كغ وBoost 5100Z نحو 2,000–3,000 كغ.")], [
  ("كيف يُفصل الجوز الفارغ والفاسد؟", "بالهواء وفرق الوزن. الجوز الفارغ والفاسد أخف من الجوز الجيد، فيدفعه تيار الهواء إلى الخارج."),
  ("هل توجد آلة تدريج للبندق؟", "نعم. يفرز B130F البندق بقشره إلى ثلاثة أحجام عبر ثقوب 16 مم و18 مم بمعدل 300–400 كغ في الساعة."),
  ("ما نسبة القشر التي يفصلها Boost 500Z بعد الكسر؟", "نسبة الفصل 70–95% للبندق و60–90% للوز و20–40% للجوز.")]),
"ru": ("Как выбрать сортировочную или калибровочную машину", [
  ("Какой этап нужен", "Для ореха в скорлупе: Boost 1900Z, 3200Z и 5100Z удаляют пустые и гнилые орехи, барабанные калибраторы сортируют по размеру. После колки Boost 500Z отдувает скорлупу, а CKA300 отделяет ядро грецкого ореха от скорлупы."),
  ("Число размеров", "B130 и C200E делят грецкий орех на три размера. C300E — на четыре, со стандартными границами 28, 32 и 36 мм."),
  ("Производительность", "B130 калибрует 200–300 кг в час, C200E — 800–1 000 кг, C200E XL — 1 500–1 800 кг. Boost 1900Z очищает 500–700 кг, Boost 5100Z — 2 000–3 000 кг.")], [
  ("Как отделяются пустые и гнилые орехи?", "Воздухом, по разнице в весе. Пустые и гнилые орехи легче хороших, и поток воздуха их выдувает."),
  ("Есть ли калибратор для фундука?", "Да. B130F делит фундук в скорлупе на три размера через отверстия 16 и 18 мм, 300–400 кг в час."),
  ("Какую долю скорлупы отделяет Boost 500Z после колки?", "Степень отделения 70–95% для фундука, 60–90% для миндаля и 20–40% для грецкого ореха.")]),
"it": ("Come scegliere una macchina di selezione o calibratura", [
  ("La fase che vi serve", "Per le noci in guscio, i Boost 1900Z, 3200Z e 5100Z tolgono quelle vuote e marce e le calibratrici a tamburo le dividono per dimensione. Dopo la rottura, il Boost 500Z separa i gusci con l’aria e il CKA300 separa i gherigli di noce dai gusci."),
  ("Numero di calibri", "Le B130 e C200E dividono le noci in tre calibri. La C300E le divide in quattro, con soglie standard di 28, 32 e 36 mm."),
  ("Capacità oraria", "La B130 calibra 200–300 kg l’ora, la C200E 800–1.000 kg e la C200E XL 1.500–1.800 kg. Il Boost 1900Z pulisce 500–700 kg e il Boost 5100Z 2.000–3.000 kg.")], [
  ("Come si separano le noci vuote e marce?", "Con l’aria, per differenza di peso. Le noci vuote e marce sono più leggere di quelle buone e il flusso d’aria le espelle."),
  ("C’è una calibratrice per nocciole?", "Sì. La B130F divide le nocciole in guscio in tre calibri con fori da 16 mm e 18 mm, a 300–400 kg l’ora."),
  ("Quanti gusci separa il Boost 500Z dopo la rottura?", "Il tasso di separazione è del 70–95% per le nocciole, del 60–90% per le mandorle e del 20–40% per le noci.")]),
"tr": ("Ayıklama ve boylama makinesi nasıl seçilir?", [
  ("Hangi adım için?", "Kabuklu cevizde Boost 1900Z, 3200Z ve 5100Z boş ve çürükleri ayırır, tamburlu makineler boylar. Kırmadan sonra Boost 500Z kabuğu hava ile ayırır, CKA300 ceviz içini kabuktan ayırır."),
  ("Boy sayısı", "B130 ve C200E cevizi üç boya ayırır. C300E standart 28, 32 ve 36 mm aralıklarıyla dört boya ayırır."),
  ("Saatlik kapasite", "B130 saatte 200–300 kg, C200E 800–1.000 kg, C200E XL 1.500–1.800 kg boylar. Boost 1900Z 500–700 kg, Boost 5100Z 2.000–3.000 kg ayıklar.")], [
  ("Boş ve çürük ceviz nasıl ayrılır?", "Hava akımı ve ağırlık farkıyla ayrılır. Boş ve çürük ceviz sağlam cevizden hafiftir; hava akımı bunları dışarı üfler."),
  ("Fındık için boylama makinesi var mı?", "Evet. B130F kabuklu fındığı 16 mm ve 18 mm deliklerle üç boya ayırır; kapasitesi saatte 300–400 kg’dır."),
  ("Boost 500Z kırmadan sonra kabuğun ne kadarını ayırır?", "Ayırma oranı fındıkta %70–95, bademde %60–90, cevizde %20–40’tır.")]),
},
}
