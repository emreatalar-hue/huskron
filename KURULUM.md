# huskron.com – sunucu kurulumu (Easypanel)

Site statik HTML'dir (`site/`). `server.js` siteyi yayınlar ve formlardan gelen talepleri e-postayla iletir.

## Easypanel
1. Proje **batipro** → **+ Service → App** → ad: `huskron`
2. Source: GitHub → `emreatalar-hue/huskron`, branch `main`, build: **Dockerfile**. Auto Deploy açık.
3. Port: **3000**
4. Domains: `huskron.com` ve `www.huskron.com`, HTTPS açık. (www adresi otomatik olarak huskron.com'a yönlenir.)
5. DNS: `@` ve `www` için A kaydı → sunucu IP'si.

## Ortam değişkenleri (Environment)
| Değişken | Örnek |
|---|---|
| `SMTP_HOST` | mail.huskron.com |
| `SMTP_PORT` | 587 (465 ise ayrıca `SMTP_SECURE=true`) |
| `SMTP_USER` | sales@huskron.com |
| `SMTP_PASS` | e-posta şifresi |
| `MAIL_TO` | sales@huskron.com |
| `MAIL_FROM` | boş bırakılırsa SMTP_USER kullanılır |

SMTP girilmezse site çalışır ama formlar "gönderilemedi, sales@huskron.com adresine yazın" uyarısı verir.

## Kontrol
- `https://huskron.com/healthz` → `ok`
- Bir teklif formu doldurun; talep `MAIL_TO` adresine düşmeli, "Yanıtla" müşteriye gider.

## Güncelleme
İçerik `./build_all.sh` ile `site/` klasörüne üretilir. `main` dalına her gönderimde Easypanel siteyi yeniden yayınlar.

- WhatsApp numarası: `pages/build_pages.py` → `WA_NUMBER`
- Kargo tarifesi: `data/shipping_rates.json` (taşıyıcı listesi gelince doldurulacak)
- Paket ölçüleri / desi: `data/pack/pack.json` → `products/shipping.py`
