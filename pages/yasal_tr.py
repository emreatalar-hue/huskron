"""Turkish legal documents for sales to consumers in Türkiye (Emre's decision, 2026-12-28). Only on the Turkish site:
the other languages have no such pages. Built by pages/build_pages.py into site/tr/<slug>/ with the information-page template.

Each document: title, desc, kicker, h1, lead, sections = [(heading, [paragraphs], [bullets])]. In paragraphs and bullets
"[text](/path/)" becomes a link (pages/build_pages.py rich()). Company details come from pages/firma.py, the shipping rule from
products/kargo_tr.py; empty MERSİS / KEP / chamber values are left out. SURUM is the version the buyer approves in the cart;
change it whenever the pre-information form or the distance sales contract changes."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "products"))
import firma
from kargo_tr import ESIK, KARGO_TL, tl

SURUM = "2026-12-28"
SURUM_TR = "28 Aralık 2026"
G = firma.TESLIM_GUN
URL = {"on": "/tr/on-bilgilendirme/", "mss": "/tr/mesafeli-satis-sozlesmesi/", "iade": "/tr/iade-ve-cayma/", "kvkk": "/tr/kvkk/", "cerez": "/tr/cerez-politikasi/"}
SATIS = "sales@huskron.com"

def satici():
    """Seller details as bullet lines (6563 m.3, MSY m.5)."""
    rows = [f"Unvan: {firma.UNVAN}", f"Adres: {firma.ADRES}, Türkiye", f"Telefon: {firma.TEL}",
            f"E-posta: {SATIS} (siparişler, cayma ve iade) · {firma.EPOSTA}", "Vergi dairesi / no: Bornova / " + firma.VERGI_NO]
    if firma.MERSIS: rows.append("MERSİS no: " + firma.MERSIS)
    if firma.KEP: rows.append("KEP adresi: " + firma.KEP)
    if firma.ODA: rows.append("Kayıtlı olduğu meslek odası: " + firma.ODA)
    rows.append("Marka: Huskron (Batı Teknoloji markası, Kadıoğlu Makine bayisi)")
    return rows

KARGO = (f"Türkiye içindeki teslimatlarda fiyatı {tl(ESIK)} ve üzerinde olan ürünlerin kargo ücreti fiyata dahildir. "
         f"Fiyatı {tl(ESIK)}’nin altında olan her ürün çeşidi için {tl(KARGO_TL)} kargo ücreti eklenir; aynı üründen birden çok adet "
         "alındığında bu ücret artmaz.")
TOPLAM = ("Sepet sayfasında, siparişi göndermeden önce ürün bedellerini, Türkiye içi kargo ücretini ve KDV dahil genel toplamı görürsünüz. "
          "Ödeyeceğiniz tutar bu genel toplamdır; ödeme yöntemine göre ek ücret alınmaz.")
ODEME = ("Ödeme banka havalesi/EFT ile ya da size e-postayla gönderdiğimiz güvenli kartla ödeme bağlantısıyla yapılır. "
         "Siparişinizi ve stok durumunu e-postayla onayladıktan sonra ödeme bilgilerini iletiriz; onayımızdan önce sizden hiçbir ödeme istenmez.")
TESLIM = (f"Ürün, sipariş formuna yazdığınız Türkiye’deki teslimat adresine kargo veya nakliye firmasıyla gönderilir. Teslim süresi, "
          f"siparişinizin bize ulaştığı tarihten itibaren en geç {G} gündür. Ödeme alınmadan sevkiyat yapılmaz.")
IFA = ("Ürünün stokta kalmadığı ya da başka bir nedenle teslim edilemeyeceği anlaşılırsa bunu en geç üç gün içinde size e-postayla "
       "bildiririz ve ödediğiniz tutarın tamamını bildirim tarihinden itibaren en geç 14 gün içinde iade ederiz.")
CAYMA = ("Tüketici olarak satın aldığınız ürünlerde, ürünü teslim aldığınız günden itibaren 14 gün içinde hiçbir gerekçe göstermeden ve "
         "cezai şart ödemeden sözleşmeden cayabilirsiniz. Ürün size değil de belirttiğiniz başka bir kişiye teslim edildiyse süre onun teslim aldığı gün başlar. "
         "Bir siparişteki ürünler ayrı ayrı gelirse süre son ürünün, birden çok parça hâlinde gelen üründe son parçanın teslim alındığı gün başlar. "
         "Ürün teslim edilmeden önce de cayma hakkınızı kullanabilirsiniz.")
NASIL_ = (f"Cayma kararınızı süre dolmadan {SATIS} adresine e-postayla ya da {firma.ADRES} adresine yazılı olarak bildirmeniz yeterlidir. "
          "İsterseniz {} kullanabilirsiniz; formu kullanmak zorunlu değildir.")
NASIL = NASIL_.format(f"[iade ve cayma sayfasındaki cayma bildirim formunu]({URL['iade']}#form)")
GERI = ("Ürünü, cayma bildiriminizden itibaren 10 gün içinde, mümkünse ambalajı, aksesuarları ve faturasıyla birlikte geri gönderirsiniz. "
        "İade kargo ücreti sizden alınmaz: hangi kargo veya nakliye firmasıyla göndereceğinizi, cayma bildiriminize verdiğimiz yanıtta yazarız.")
PARA = ("Cayma bildiriminiz bize ulaştıktan sonra en geç 14 gün içinde, ödediğiniz ürün bedelini ve ürünün size gönderilmesi için ödediğiniz kargo "
        "ücretini, ödemede kullandığınız yönteme uygun şekilde ve hiçbir kesinti yapmadan iade ederiz. Siparişin yalnız bir kısmından caydıysanız "
        "iade ettiğiniz ürünlerin bedeli ve bu ürünler için ödenen kargo ücreti geri ödenir.")
KULLANIM = ("Cayma süresinde ürünü işleyişine, teknik özelliklerine ve kullanım talimatına uygun kullanmanızdan kaynaklanan değişiklik ve "
            "bozulmalardan sorumlu değilsiniz.")
ISTISNA = ["Sizin istekleriniz veya kişisel ihtiyaçlarınız doğrultusunda özel olarak üretilen, ölçüye göre hazırlanan ya da üzerinde değişiklik yapılan ürünler (örneğin size özel tasarlanan işleme hatları)",
           "Mesafeli Sözleşmeler Yönetmeliği’nin 15. maddesinde sayılan diğer durumlar"]
GARANTI = ("Makineler, makineyle birlikte verilen belgelerde belirtilen üretici garantisi kapsamındadır. Rende, bıçak, kayış ve kauçuk parçalar "
           "gibi aşınan parçalar garanti dışıdır. Bu, 6502 sayılı Kanun’dan doğan haklarınızı sınırlamaz: ayıplı bir ürün teslim edilirse "
           "sözleşmeden dönme, ayıp oranında bedel indirimi, ücretsiz onarım veya ayıpsız bir ürünle değişim haklarından birini seçebilirsiniz.")
HAKEM = ("Şikâyetleriniz için önce bize yazabilirsiniz. Uyuşmazlıklarda, Ticaret Bakanlığının her yıl ilan ettiği parasal sınırlar içinde "
         "yerleşim yerinizin ya da ürünü satın aldığınız yerin Tüketici Hakem Heyetine, bu sınırların üzerindeki uyuşmazlıklarda tüketici "
         "mahkemesine başvurabilirsiniz. Tüketici Hakem Heyeti başvurusu e-Devlet’teki Tüketici Bilgi Sistemi (TÜBİS) üzerinden de yapılabilir.")
KAYIT = (f"Sepetteki onay kutusunu işaretleyip siparişi gönderdiğinizde onay zamanı ve onayladığınız belge sürümü ({SURUM_TR}) sipariş "
         "kaydına yazılır. Siparişi kabul ettiğimiz e-postada sipariş özetini ve bu belgelerin bağlantılarını size iletiriz.")
YURTDISI = ("Bu belgeler Türkiye’deki adreslere yapılan satışlar içindir. Yurt dışına teslimatta nakliye ve ödeme koşullarını teklifimizde ayrıca bildiririz.")

DOCS = {
"on-bilgilendirme": dict(
  title="Ön Bilgilendirme Formu | Huskron", desc="Huskron’dan Türkiye’ye yapılan siparişler için ön bilgilendirme formu: satıcı, fiyat, kargo, ödeme, teslimat ve cayma hakkı.",
  kicker="Yasal", h1="Ön bilgilendirme formu", lead=f"Siparişinizi göndermeden önce okumanız gereken bilgiler. Mesafeli Sözleşmeler Yönetmeliği’nin 5. maddesi uyarınca hazırlanmıştır. Sürüm: {SURUM_TR}.",
  sections=[
   ("Satıcı", [], satici()),
   ("Ürün ve temel nitelikleri", ["Siparişinizdeki ürünlerin adı, model kodu ve temel nitelikleri ürün sayfalarında yazar. Ürünlerin adı, adedi ve fiyatları sepet sayfasında, siparişi göndermeden önce bir kez daha gösterilir. Sepet sayfasında gördüğünüz bu bilgiler formun bir parçasıdır."], []),
   ("Fiyat ve genel toplam", ["Fiyatlar Türk lirası cinsindendir ve KDV dahildir.", KARGO, TOPLAM], []),
   ("Ödeme", [ODEME], []),
   ("Teslimat", [TESLIM, IFA], []),
   ("Cayma hakkı", [CAYMA, NASIL, GERI, PARA, KULLANIM], []),
   ("Cayma hakkının kullanılamadığı durumlar", [], ISTISNA),
   ("Garanti ve ayıplı ürün", [GARANTI], []),
   ("Şikâyet ve uyuşmazlık", [HAKEM], []),
   ("Sözleşmenin kurulması", ["Sepetten gönderdiğiniz sipariş, ürünleri satın alma teklifinizdir. Sözleşme, siparişinizi e-postayla kabul ettiğimizde kurulur ve Türkçe yapılır.", KAYIT,
                              f"Sözleşmenin tam metni: [mesafeli satış sözleşmesi]({URL['mss']}). Kişisel verileriniz: [KVKK aydınlatma metni]({URL['kvkk']})."], []),
   ("Yurt dışına teslimat", [YURTDISI], []),
  ]),
"mesafeli-satis-sozlesmesi": dict(
  title="Mesafeli Satış Sözleşmesi | Huskron", desc="huskron.com üzerinden Türkiye’ye verilen siparişlerde alıcı ile Batı Teknoloji arasındaki mesafeli satış sözleşmesi.",
  kicker="Yasal", h1="Mesafeli satış sözleşmesi", lead=f"6502 sayılı Tüketicinin Korunması Hakkında Kanun ve Mesafeli Sözleşmeler Yönetmeliği uyarınca. Sürüm: {SURUM_TR}.",
  sections=[
   ("1. Taraflar", ["Alıcı, sepet sayfasındaki sipariş formunu doldurup gönderen kişidir; adı, e-posta adresi, telefonu ve teslimat adresi sipariş formunda yazdığı gibidir.", "Satıcının bilgileri:"], satici()),
   ("2. Sözleşmenin konusu", ["Bu sözleşme, alıcının huskron.com’daki Türkçe sepet sayfasından sipariş ettiği ürünlerin satışı ve teslimiyle ilgili tarafların hak ve yükümlülüklerini düzenler."], []),
   ("3. Ürün, fiyat ve genel toplam", ["Ürünlerin adı, model kodu, adedi ve KDV dahil fiyatları sipariş anında sepet sayfasında gösterildiği gibidir.", KARGO, TOPLAM], []),
   ("4. Ödeme", [ODEME], []),
   ("5. Teslimat", [TESLIM, IFA, "Alıcı, ürünü teslim alırken ambalajı kontrol etmeli; görünür bir hasar varsa bunu teslim belgesine yazdırmalı ve bize bildirmelidir. Bu, alıcının ayıplı ürünle ilgili kanuni haklarını ortadan kaldırmaz."], []),
   ("6. Cayma hakkı", [CAYMA, NASIL, GERI, PARA, KULLANIM, f"Ayrıntılar ve bildirim formu: [iade ve cayma]({URL['iade']})."], []),
   ("7. Cayma hakkının kullanılamadığı durumlar", [], ISTISNA),
   ("8. Garanti ve ayıplı ürün", [GARANTI], []),
   ("9. Kişisel veriler", [f"Alıcının kişisel verileri [KVKK aydınlatma metninde]({URL['kvkk']}) anlatıldığı şekilde, siparişin yerine getirilmesi ve yasal yükümlülükler için işlenir."], []),
   ("10. Uyuşmazlıklar", [HAKEM], []),
   ("11. Yürürlük", ["Alıcı, siparişi göndermeden önce [ön bilgilendirme formunu](" + URL["on"] + ") ve bu sözleşmeyi okuduğunu sepetteki onay kutusuyla onaylar. Sözleşme, satıcının siparişi e-postayla kabul etmesiyle kurulur.", KAYIT], []),
  ]),
"iade-ve-cayma": dict(
  title="İade ve Cayma Hakkı | Huskron", desc="Huskron’dan Türkiye’ye verilen siparişlerde 14 günlük cayma hakkı, iade gönderimi, geri ödeme ve cayma bildirim formu.",
  kicker="Yasal", h1="İade ve cayma", lead="Ürünü teslim aldığınız günden itibaren 14 gün içinde gerekçe göstermeden cayabilirsiniz. İade kargo ücreti sizden alınmaz.",
  sections=[
   ("Cayma süresi", [CAYMA], []),
   ("Nasıl bildirilir", [NASIL_.format("bu sayfanın sonundaki [cayma bildirim formunu](#form)")], []),
   ("Ürünün geri gönderilmesi", [GERI, KULLANIM], []),
   ("Geri ödeme", [PARA], []),
   ("Cayma hakkının kullanılamadığı durumlar", [], ISTISNA),
   ("Hasarlı veya ayıplı ürün", ["Ürünü teslim alırken ambalajı kontrol edin; görünür bir hasar varsa teslim belgesine yazdırın ve bize fotoğraflarıyla bildirin.", GARANTI], []),
   ("Cayma bildirim formu", [f"Formu doldurup {SATIS} adresine e-postayla gönderebilir ya da yazdırıp aşağıdaki adrese postalayabilirsiniz.",
                            f"Kime: {firma.UNVAN}, {firma.ADRES}, Türkiye · {SATIS}",
                            "Bu formla, aşağıdaki ürünlerin satışına ilişkin sözleşmeden cayma hakkımı kullandığımı bildiririm."],
    ["Sipariş tarihi:", "Teslim tarihi:", "Ürün(ler) ve model kodu:", "Alıcının adı soyadı:", "Alıcının adresi:", "Geri ödemenin yapılacağı IBAN (havaleyle ödediyseniz):", "İmza (yalnız kâğıtla bildirimde):", "Tarih:"]),
  ]),
"kvkk": dict(
  title="KVKK Aydınlatma Metni | Huskron", desc="Huskron’un sahibi Batı Teknoloji’nin, 6698 sayılı Kanun uyarınca huskron.com’da işlediği kişisel veriler hakkında aydınlatma metni.",
  kicker="Yasal", h1="KVKK aydınlatma metni", lead=f"6698 sayılı Kişisel Verilerin Korunması Kanunu’nun 10. maddesi uyarınca hazırlanmıştır. Sürüm: {SURUM_TR}.",
  sections=[
   ("Veri sorumlusu", [f"huskron.com’da kişisel verilerinizin veri sorumlusu, Huskron markasının sahibi {firma.UNVAN}’dir."], satici()),
   ("Hangi verileri işliyoruz", [], [
     "Sipariş formu: ad soyad, e-posta, telefon, ülke, teslimat adresi, notunuz, sepetinizdeki ürünler ve tutarlar, ön bilgilendirme formu ile sözleşmeyi onayladığınız zaman",
     "Teklif ve iletişim formları: ad soyad, firma, e-posta, telefon, ülke, ilgilendiğiniz ürün ve mahsul, mesajınız",
     "E-posta, WhatsApp ve telefonla bize ilettikleriniz",
     "Satış gerçekleşirse fatura ve ödeme kayıtları",
     "İşlem güvenliği: form gönderdiğinizde IP adresiniz ve formu gönderdiğiniz sayfa. IP adresi talebinizle birlikte bize gelen e-postaya yazılır ve formların kötüye kullanılmasını önlemek için en çok bir saat sunucu belleğinde tutulur.",
     "Sayfa dili: sizi Türkçe sayfaya yönlendirmek için IP adresinizin Türkiye’ye ait olup olmadığı, dış bir hizmete sorulmadan kendi sunucumuzda kontrol edilir"]),
   ("Hangi amaçlarla", [], [
     "Sipariş, teklif ve sorularınızı yanıtlamak, siparişi onaylamak, ödemeyi almak ve ürünü teslim etmek",
     "Cayma, iade, garanti ve şikâyet süreçlerini yürütmek",
     "Fatura düzenlemek, muhasebe ve vergi yükümlülüklerini yerine getirmek",
     "Formların kötüye kullanılmasını önlemek ve sitenin güvenliğini sağlamak"]),
   ("Hukuki sebepler", ["Verilerinizi Kanun’un 5. maddesinin 2. fıkrasındaki şu sebeplere dayanarak işleriz:"], [
     "Bir sözleşmenin kurulması veya ifasıyla doğrudan ilgili olması (c bendi): sipariş, teklif, teslimat, cayma ve garanti",
     "Hukuki yükümlülüğümüzü yerine getirmek (ç bendi): fatura, muhasebe kayıtları, tüketici mevzuatındaki kayıt yükümlülükleri",
     "Bir hakkın tesisi, kullanılması veya korunması (e bendi): uyuşmazlık hâlinde sipariş ve yazışma kayıtları",
     "Temel hak ve özgürlüklerinize zarar vermemek kaydıyla meşru menfaatimiz (f bendi): işlem güvenliği ve formların kötüye kullanılmasının önlenmesi"]),
   ("Nasıl topluyoruz", ["Verilerinizi sitedeki formlar aracılığıyla elektronik ortamda, ayrıca e-posta, WhatsApp ve telefon görüşmeleri yoluyla, doğrudan sizden alırız. Tarayıcınızda tutulan kayıtlar [çerez politikasında]({}) anlatılır.".format(URL["cerez"])], []),
   ("Kimlere aktarıyoruz", ["Verilerinizi satmayız. Yalnız amaç için gerekli olduğu kadarını şu taraflarla paylaşırız:"], [
     "Formların bize ulaşmasını sağlayan e-posta hizmeti sağlayıcısı ve sitenin barındırıldığı sunucu hizmeti sağlayıcısı",
     "Ürünü teslim eden kargo veya nakliye firması: ad soyad, telefon ve teslimat adresi",
     "Kartla ödemede ödemeyi işleyen banka veya ödeme kuruluşu; havalede bankalar",
     "Kanunen yetkili kamu kurum ve kuruluşları ile yargı mercileri, talep ettiklerinde"]),
   ("Yurt dışına aktarım", ["Ana sayfadaki videoların önizleme görselleri ve oynattığınız videolar YouTube’dan (Google) yüklenir; bu sırada IP adresiniz ve tarayıcı bilgileriniz yurt dışındaki Google sunucularına ulaşır. Videolar yalnız oynat düğmesine bastığınızda, YouTube’un gizlilik geliştirilmiş modunda (youtube-nocookie.com) açılır.",
                             "Bize WhatsApp’tan yazarsanız mesajlarınız WhatsApp’ın (Meta) altyapısından geçer."], []),
   ("Saklama süresi", ["Teklif ve iletişim talepleri en çok üç yıl saklanır. Sipariş, fatura ve sözleşme kayıtları vergi ve ticaret mevzuatının öngördüğü süre boyunca saklanır. Süre dolunca veriler silinir, yok edilir veya anonim hâle getirilir."], []),
   ("Haklarınız", ["Kanun’un 11. maddesi uyarınca bize başvurarak şunları isteyebilirsiniz:"], [
     "Kişisel verilerinizin işlenip işlenmediğini öğrenmek ve işlenmişse bilgi istemek",
     "İşlenme amacını ve amacına uygun kullanılıp kullanılmadığını öğrenmek",
     "Yurt içinde veya yurt dışında aktarıldığı üçüncü kişileri bilmek",
     "Eksik veya yanlış işlenmişse düzeltilmesini istemek",
     "Kanun’daki şartlar çerçevesinde silinmesini veya yok edilmesini istemek",
     "Düzeltme, silme ve yok etme işlemlerinin verilerin aktarıldığı üçüncü kişilere bildirilmesini istemek",
     "Yalnız otomatik sistemlerle analiz edilmesi sonucunda aleyhinize bir sonuç çıkmasına itiraz etmek",
     "Kanuna aykırı işleme nedeniyle zarara uğradıysanız zararın giderilmesini talep etmek"]),
   ("Nasıl başvurulur", [f"Başvurunuzu yazılı olarak {firma.ADRES}, Türkiye adresine"
                         + (f", KEP ile {firma.KEP} adresine" if firma.KEP else "")
                         + f" ya da daha önce bize bildirdiğiniz ve kayıtlarımızda bulunan e-posta adresinizden {SATIS} adresine gönderebilirsiniz. Başvuruda adınızı soyadınızı, yazılı başvuruda imzanızı, T.C. kimlik numaranızı (yabancıysanız uyruğunuzu ve pasaport numaranızı), adresinizi ve talebinizi belirtin.",
                         "Başvurunuzu en geç 30 gün içinde ücretsiz yanıtlarız; işlem ayrıca bir maliyet gerektirirse Kişisel Verileri Koruma Kurulunun belirlediği tarifedeki ücret alınabilir. Yanıtımızı yeterli bulmazsanız Kişisel Verileri Koruma Kuruluna şikâyette bulunabilirsiniz."], []),
  ]),
"cerez-politikasi": dict(
  title="Çerez Politikası | Huskron", desc="huskron.com’un tarayıcınızda tuttuğu çerez ve kayıtlar, ne işe yaradıkları, ne kadar kaldıkları ve nasıl silineceği.",
  kicker="Yasal", h1="Çerez politikası", lead="Bu sayfa, huskron.com’un tarayıcınızda hangi kayıtları tuttuğunu ve bunları nasıl yönetebileceğinizi anlatır.",
  sections=[
   ("Tarayıcınızda tuttuğumuz kayıtlar", ["Aşağıdaki kayıtların hepsi sitenin çalışması için gereklidir ve sizin tarayıcınızda tutulur. Yalnız hk_lang çerezi, sizi seçtiğiniz dildeki sayfaya yönlendirebilmek için sunucumuza da gönderilir; diğerleri tarayıcınızdan çıkmaz. Sepetinizin içeriği yalnız sipariş formunu gönderdiğinizde bize ulaşır."], [
     "hk_lang (çerez, 1 yıl): dil menüsünden veya alt bilgideki dil bağlantılarından seçtiğiniz dil. Yalnız bir dil seçtiğinizde oluşur.",
     "hk-cart-items ve hk-cart (tarayıcı deposu): sepetinizdeki ürünler ve adetleri. Sipariş gönderildiğinde sepet boşaltılır; ürünleri istediğiniz zaman sepetten kaldırabilirsiniz.",
     "hk-consent (tarayıcı deposu): çerez bildirimindeki Kabul et / Reddet seçiminiz, bildirimin her sayfada yeniden çıkmaması için.",
     "hk-cur (tarayıcı deposu): yalnız İngilizce sayfalarda seçtiğiniz para birimi."]),
   ("İstatistik çerezleri", ["Sitede şu anda istatistik veya reklam çerezi yerleştiren bir araç çalışmıyor. Çerez bildirimindeki “Kabul et” seçeneği yalnız tercihinizi kaydeder. İleride bir istatistik aracı eklenirse yalnız onay verdiğinizde çalışır ve bu sayfa önceden güncellenir."], []),
   ("YouTube videoları", ["Ana sayfadaki videoların önizleme görselleri YouTube’dan yüklenir. Bir videoyu oynattığınızda video YouTube’un gizlilik geliştirilmiş modunda (youtube-nocookie.com) açılır; oynatma sırasında YouTube kendi kayıtlarını kullanabilir. Bunlar Google’ın gizlilik politikasına tabidir."], []),
   ("Tercihinizi değiştirmek", ["Çerez seçiminizi her sayfanın altındaki “Çerez ayarları” bağlantısından istediğiniz zaman değiştirebilirsiniz. Tüm kayıtları tarayıcınızın ayarlarından site verilerini silerek kaldırabilirsiniz; bu durumda sepetiniz ve dil seçiminiz de silinir."], []),
   ("Kişisel verileriniz", [f"Formlarla gönderdiğiniz bilgilerin nasıl işlendiği [KVKK aydınlatma metninde]({URL['kvkk']}) anlatılır."], []),
  ]),
}
ANCHOR = {"Cayma bildirim formu": "form"}   # section ids inside the legal documents
# cart (Turkish page only): approval box before the order is sent
ONAY = f"[Ön bilgilendirme formunu]({URL['on']}) ve [mesafeli satış sözleşmesini]({URL['mss']}) okudum, onaylıyorum."
ONAY_UYARI = "Siparişi göndermek için ön bilgilendirme formunu ve mesafeli satış sözleşmesini onaylayın."
# footer links on every Turkish page (tools/tl_pass.py)
ALT = [("Ön bilgilendirme", URL["on"]), ("Mesafeli satış sözleşmesi", URL["mss"]), ("İade ve cayma", URL["iade"]), ("KVKK", URL["kvkk"]), ("Çerez politikası", URL["cerez"])]

def apply_terms(P):
    """Turkish terms of sale and shipping page: Turkish consumer rules instead of the EU withdrawal text; the total is shown before
    the order (no "told at order confirmation" sentence); links to the legal documents."""
    t = P["terms"]["sections"]
    i = next(k for k, s in enumerate(t) if s[0].startswith("AB’deki"))
    t[i] = ("Cayma hakkı", ["Türkiye’de tüketici olarak satın aldığınız ürünlerde, ürünü teslim aldığınız günden itibaren 14 gün içinde gerekçe göstermeden cayabilirsiniz. İade kargo ücreti sizden alınmaz; geri ödemeyi cayma bildiriminiz bize ulaştıktan sonra en geç 14 gün içinde yaparız.",
                            f"Bildirim yolu, istisnalar ve cayma formu: [iade ve cayma]({URL['iade']})."], [])
    pr = t[1]; sent = " Kartla ödemede tutar sipariş onayında bildirilir."
    assert len(pr[1]) == 1 and pr[1][0].endswith(sent), pr
    t[1] = (pr[0], [pr[1][0][:-len(sent)], TOPLAM], pr[2])
    od = next(k for k, s in enumerate(t) if s[0] == "Teslimat")
    t[od] = (t[od][0], t[od][1] + [f"Türkiye içi siparişlerde teslim süresi, siparişinizin bize ulaştığı tarihten itibaren en geç {G} gündür."], t[od][2])
    t.insert(len(t) - 1, ("Sözleşme belgeleri", ["Türkiye’ye verilen siparişlerde aşağıdaki belgeler geçerlidir; siparişi göndermeden önce sepette onaylarsınız."],
                          [f"[{a}]({u})" for a, u in ALT]))
    s = P["shipping"]["sections"]
    k = next(k for k, x in enumerate(s) if x[0] == "Ödeme"); old = "Kartla ödemek isterseniz tutarı sipariş onayında bildiririz."
    assert any(old in p for p in s[k][1]), s[k]
    s[k] = (s[k][0], [p.replace(old, "Sepette gördüğünüz genel toplam, ödeme yönteminden bağımsız olarak ödeyeceğiniz tutardır.") for p in s[k][1]], s[k][2])
    s[0] = (s[0][0], s[0][1] + [f"Türkiye içi siparişlerde teslim süresi, siparişinizin bize ulaştığı tarihten itibaren en geç {G} gündür. Cayma ve iade koşulları: [iade ve cayma]({URL['iade']})."], s[0][2])
    pv = P["privacy"]["sections"]
    pv.append(("Ayrıntılı bilgilendirme", [f"Türkiye’deki ziyaretçi ve müşterilerimiz için: [KVKK aydınlatma metni]({URL['kvkk']}) ve [çerez politikası]({URL['cerez']})."], []))
