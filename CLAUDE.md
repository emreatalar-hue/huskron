# huskron.com – çalışma kuralları

Çalışma dili Türkçedir; commit mesajları ve raporlar Türkçe yazılır.

## Yapı
- Statik HTML (`site/`, `./build_all.sh` ile üretilir) + `server.js` (Node, formlar). GitHub `emreatalar-hue/huskron` → Easypanel (`batipro`, otomatik dağıtım). Bellek limiti 1024 MB.
- `main`'e her gönderim otomatik olarak yayına çıkar.

## Site kuralları (Emre'nin kararları)
- Diller: İngilizce (açılış dili), İspanyolca, Fransızca, Arapça, Rusça, İtalyanca, Türkçe. Bir metin değişirse tüm dillerde güncellenir.
- Yalnız adı Kadıoğlu, Kadmec veya Nutmec ile başlayan kadmec.com ürünleri listelenir; başka marka yok.
- Türkçe sayfalarda fiyatlara KDV dahildir. Türkiye içi kargo 1.500 TL ve üzeri ürünlerde dahil, altındakilerde ürün satırı başına 300 TL'dir (Emre'nin kararı, 2026-12-24; Peşinkaça ile aynı; metinler `tools/tl_pass.py` KARGO). Yurt dışına teslimatta nakliye teklifi ayrıca gönderilir.
- Diğer dillerde hiçbir üründe ücretsiz kargo yoktur; her ürün sepete eklenebilir, sipariş sonrası navlun teklifi ayrıca gönderilir.
- Listelenen tüm ürünler stokta ve satışa açık görünür.
- Para birimi: İspanyolca/İtalyanca/Fransızca EUR, Rusça/Arapça USD.
- ES/FR/IT sayfalarında fiyatlar EUR'dur; kur ECB günlük referans kurudur (`data/eur_rate.json`, her gün `.github/workflows/eur-kur.yml` ile güncellenir, tek para yardımcısı `products/money.py`). Fiyatı olmayan ürünlerde sepet yerine "teklif iste" gösterilir (Emre'nin kararı, 2026-12-11).
- Türkiye'den girenler (IP; olmazsa saat dilimi) Türkçe sayfaya yönlenir; dil menüsünden seçilen dil `hk_lang` çerezinde tutulur ve her zaman kazanır. IP listesi `tr-ip.txt` (`tools/tr_ip.py`).
- Türkçe sayfalarda fiyat, kadmec.com merchant XML'indeki TL fiyatıdır ve "Havale fiyatı" diye yazılır (Emre'nin kararı, 2026-12-24). Akış: `server.js` `/api/tl-fiyat` (XML'i yalnız sunucu okuyabilir) → `tools/tl_fiyat.py` → `data/tl_fiyat.json` → `tools/tl_pass.py`. XML'de bulunmayan ürünün son fiyatı kalır.
- Sitede Emre'nin kendi WhatsApp numarası kalır; üretim tesisi 9.000 m² olarak yazılır.
- Huskron bir Batı Teknoloji markasıdır ve Kadıoğlu Makine bayisidir (Emre, 2026-12-24); şirket bilgileri tek yerde: `pages/firma.py`. Metinlerde "kendi fabrikamız" yazılmaz.
- Tasarım: "Dökümhane" (Emre’nin seçimi, 2026-12-24). Metin ve görsel ayarları `i18n/dk.py`, stil `index.html` ve `products/pcss.css`.
- Ürün açıklamaları özgündür; Kadıoğlu metniyle ortaklık `tools/ozgunluk.py` ile ölçülür.
- Temiz, SEO dostu kod; hreflang ve sitemap tutarlı kalır.
- Türkçe yasal sayfalar (ön bilgilendirme, mesafeli satış sözleşmesi, iade ve cayma, KVKK, çerez politikası; `pages/yasal_tr.py`) yalnız TR'dedir (Türkiye'deki tüketiciye satış; Emre'nin kararı, 2026-12-28); "bir metin değişirse tüm dillerde" kuralının istisnasıdır. Ön bilgilendirme ya da sözleşme değişirse `SURUM` güncellenir. TR siparişi sepetteki onay olmadan sunucuda reddedilir (400). Kargo kuralının tek kaynağı `products/kargo_tr.py`.
- MERSİS, KEP ve meslek odası Emre'den bekleniyor (`pages/firma.py`; boşken sitede görünmez). Teslim süresi `firma.TESLIM_GUN` (30 gün).

<!-- EKIP-MODU:BASLANGIC -->
## Ekip modu (Emre'nin kalıcı kuralı)

Bu depodaki her iş aşağıdaki zincirle yapılır. Ana oturum **şef ajandır**; alt ajanlar `.claude/agents/` altındadır.

1. **Şef:** İşin boyutunu belirler. Küçük iş (tek metin, tek düzeltme) → PM atlanır. Büyük iş (birden çok sayfa, yeni bölüm, yeniden tasarım, veri/entegrasyon) → tam zincir. Geri alınması zor kararlar Emre'ye sorulur.
2. **PM (`pm`):** Görevleri, sorumlu uzmanı, ölçülebilir kabul kriterlerini ve paralel çalışabilecek işleri çıkarır.
3. **Uzmanlar:** `gelistirici` (kod, veri, yönlendirme), `icerik-seo` (metin, SEO, çeviri), `tasarim` (düzen, görsel, mobil). Birbirinden bağımsız görevler paralel yürütülür. Uzmanlar yayınlamaz.
4. **Kontrol (`kontrol`), zorunlu:** İşi yapan ajandan ayrı, onun çalışmasını görmemiş taze bir ajan; yalnız talep, kabul kriterleri ve değişiklik verilir. **ONAY** ya da **RET + gerekçe** döner. RET → uzmana geri, düzelt, yeni bir kontrol ajanıyla tekrar. En çok 3 tur; geçmezse Emre'ye bildirilir.
   - **İçerik ve ekran kontrolü (`icerik-ekran`), zorunlu:** ziyaretçiye görünen her değişiklikte `kontrol` ajanından ayrı, taze bir ajan daha çalışır: yazım, doğruluk, tutarlılık ve 320–1920 px görünüm. Yayın için iki ajanın da ONAY'ı gerekir.
5. **Yayın:** Yalnız ONAY alan değişiklik `main`'e gönderilir (her push otomatik yayına çıkar). Gönderimden önce depo kontrolü: `mkdir -p dist && ./build_all.sh && node --check server.js` (build_all.sh sonunda tools/predeploy_check.py çalışır).
6. **Kapanış:** Emre'ye kısa özet: ne değişti, kontrol sonucu, yayında mı.

Her ajan sıfırdan başlar: ona bu dosyadaki site kurallarını ve görevi eksiksiz ama öz ver. Kontrol aşaması hiçbir zaman atlanmaz.

Küçük düzeltme yetkisi (Emre'nin kararı, 2026-12-24): yazım hatası, kırık bağlantı ve görünüm hatası (taşma, üst üste binme, okunmayan yazı) düzeltmeleri, `kontrol` ve `icerik-ekran` ajanlarının ikisi de ONAY verirse Emre'ye sorulmadan yayınlanır ve raporda bildirilir. Şunlar bu yetkinin dışındadır, her zaman Emre'ye sorulur: fiyat, stok mantığı, ödeme, kargo, yasal metin, içerik/ürün/sayfa silme, güvenlik ayarı, üyelik ve erişim kuralları, yeni özellik, tasarım değişikliği. Emin olunamayan her şey sorulur.
<!-- EKIP-MODU:BITIS -->
