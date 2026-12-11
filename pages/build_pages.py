#!/usr/bin/env python3
"""Build the information pages (contact, about, cart, processing plants, shipping, privacy, terms)
in all 7 languages into site/. Run after i18n/build.py site, because it reuses each language's
translated header, footer, plant section and quote form from site/<lang>/index.html."""
import html, importlib, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "pages")); sys.path.insert(0, os.path.join(ROOT, "i18n")); sys.path.insert(0, os.path.join(ROOT, "products"))
import money   # ES/FR/IT prices in EUR at the daily ECB rate; same RATE_EUR everywhere
SITE = os.path.join(ROOT, "site")
BASE = "https://huskron.com"
LANGS = ["en", "es", "fr", "ar", "ru", "it", "tr"]
ISO = ['AD', 'AE', 'AF', 'AG', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'AZ', 'BA', 'BB', 'BD', 'BE', 'BF', 'BG', 'BH', 'BI', 'BJ', 'BN', 'BO', 'BR', 'BS', 'BT', 'BW', 'BY', 'BZ', 'CA', 'CD', 'CF', 'CG', 'CH', 'CI', 'CL', 'CM', 'CN', 'CO', 'CR', 'CU', 'CV', 'CY', 'CZ', 'DE', 'DJ', 'DK', 'DM', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ER', 'ES', 'ET', 'FI', 'FJ', 'FR', 'GA', 'GB', 'GD', 'GE', 'GH', 'GM', 'GN', 'GQ', 'GR', 'GT', 'GW', 'GY', 'HK', 'HN', 'HR', 'HT', 'HU', 'ID', 'IE', 'IL', 'IN', 'IQ', 'IR', 'IS', 'IT', 'JM', 'JO', 'JP', 'KE', 'KG', 'KH', 'KM', 'KN', 'KR', 'KW', 'KZ', 'LA', 'LB', 'LC', 'LI', 'LK', 'LR', 'LS', 'LT', 'LU', 'LV', 'LY', 'MA', 'MC', 'MD', 'ME', 'MG', 'MK', 'ML', 'MM', 'MN', 'MR', 'MT', 'MU', 'MV', 'MW', 'MX', 'MY', 'MZ', 'NA', 'NE', 'NG', 'NI', 'NL', 'NO', 'NP', 'NZ', 'OM', 'PA', 'PE', 'PG', 'PH', 'PK', 'PL', 'PS', 'PT', 'PY', 'QA', 'RO', 'RS', 'RU', 'RW', 'SA', 'SB', 'SC', 'SD', 'SE', 'SG', 'SI', 'SK', 'SL', 'SM', 'SN', 'SO', 'SR', 'SS', 'ST', 'SV', 'SY', 'SZ', 'TD', 'TG', 'TH', 'TJ', 'TL', 'TM', 'TN', 'TO', 'TR', 'TT', 'TW', 'TZ', 'UA', 'UG', 'US', 'UY', 'UZ', 'VE', 'VN', 'VU', 'WS', 'XK', 'YE', 'ZA', 'ZM', 'ZW']
SLUGS = ["contact", "about", "processing-plants", "shipping", "cart", "privacy", "terms"]
WA_NUMBER = "905321714864"   # +90 532 171 48 64, international format without + or spaces; must not be empty
E = html.escape

def pre(l): return "/" if l == "en" else f"/{l}/"
def url(l, slug): return f"{pre(l)}{slug}/"

CSS = r"""
nav.crumbs{grid-area:auto;border-top:0;margin-top:0}
.crumbs{font-size:14px;color:var(--mute);padding:18px max(5vw,16px) 0;max-width:calc(1240px + 2*max(5vw,16px));margin:0 auto}
.crumbs ol{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:6px}
.crumbs li+li::before{content:"/";margin-inline-end:6px;color:var(--line)}
.crumbs a{display:inline;padding:0;font-size:inherit;font-weight:inherit;border-radius:0;text-decoration:none}.crumbs a:hover{background:none;color:var(--acc-ink);text-decoration:underline}
.ph1 h1{max-width:20em}.ph1 .lead{font-size:19px;color:var(--mute);max-width:40em;margin-top:16px}
.doc{max-width:46em}.doc h2{font-size:clamp(22px,2.4vw,28px);margin:40px 0 12px}.doc p{margin-top:12px;font-size:17px}
.doc ul{margin:12px 0 0;padding-inline-start:20px;font-size:17px}.doc li{margin-top:6px}
.cgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:32px}
.cbox{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:22px;display:flex;flex-direction:column;gap:10px}
.cbox h2{font-size:20px}.cbox p{color:var(--mute)}.cbox .big{font:800 20px Archivo,sans-serif;color:var(--ink);text-decoration:none;word-break:break-all}
.cbox .btn{align-self:flex-start;margin-top:auto}
.ctab{width:100%;border-collapse:collapse;background:var(--panel);border:1px solid var(--line);border-radius:10px;overflow:hidden}
.ctab th,.ctab td{padding:14px 16px;text-align:start;border-top:1px solid var(--line);vertical-align:middle}
.ctab thead th{border-top:0;background:var(--dark);color:#fff;font-size:14px}
.ctab td a{font-weight:700;text-decoration:none}.ctab td a:hover{text-decoration:underline}
.ctab .num{text-align:end;white-space:nowrap;font:800 17px Archivo,sans-serif}
.qty{display:inline-flex;align-items:center;border:1px solid var(--line);border-radius:6px;overflow:hidden}
.qty button{width:40px;height:40px;border:0;background:var(--soft);color:var(--ink);font-size:18px;cursor:pointer}
.qty span{min-width:36px;text-align:center;font-weight:700}
.rm{border:0;background:none;color:var(--mute);text-decoration:underline;cursor:pointer;font-size:14px;min-height:40px}
.ctot{display:flex;justify-content:flex-end;gap:24px;align-items:baseline;margin-top:16px;font:900 28px Archivo,sans-serif}
.ch{font:800 22px Archivo,sans-serif;margin:28px 0 10px}.ch:first-child{margin-top:0}.cship span{font:600 15px Inter,sans-serif;color:var(--mute)}
.howto{list-style:none;counter-reset:h;display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin:20px 0 28px;padding:0}.howto li{counter-increment:h;border:1px solid var(--line,#d9dde2);padding:14px 16px 14px 52px;position:relative;font-size:15px}.howto li::before{content:counter(h);position:absolute;left:14px;top:12px;width:26px;height:26px;border-radius:50%;background:var(--acc,#f2a900);font:800 14px/26px Archivo,sans-serif;text-align:center}
.ctot small{font:600 15px Inter,sans-serif;color:var(--mute)}
.cart-wrap{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,.75fr);gap:clamp(24px,4vw,48px);align-items:start;margin-top:28px}
.cart-wrap form{grid-template-columns:minmax(0,1fr)}
.cart-wrap form h2{font-size:22px}.cart-wrap form>p{color:var(--mute);font-size:15px}
@media(max-width:1000px){.cgrid{grid-template-columns:minmax(0,1fr)}.cart-wrap{grid-template-columns:minmax(0,1fr)}}
@media(max-width:600px){.ctab thead{display:none}.ctab tr{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:6px 12px;padding:14px;border-top:1px solid var(--line)}.ctab td{border:0;padding:0}.ctab td:first-child{grid-column:1/-1}}
"""

JS = r"""<script>
{
const HKM={en:['Thank you. Your request has been sent; we reply by email within one working day.','Sorry, the message could not be sent. Please write to sales@huskron.com.'],
es:['Gracias. Su solicitud se ha enviado; le respondemos por correo en un día laborable.','Lo sentimos, no se pudo enviar. Escriba a sales@huskron.com.'],
fr:['Merci. Votre demande a été envoyée ; nous répondons par e-mail sous un jour ouvré.','Désolé, l’envoi a échoué. Écrivez-nous à sales@huskron.com.'],
ar:['شكرًا لكم. تم إرسال طلبكم وسنرد بالبريد الإلكتروني خلال يوم عمل واحد.','عذرًا، تعذّر الإرسال. يُرجى مراسلتنا على sales@huskron.com.'],
ru:['Спасибо. Ваш запрос отправлен; мы ответим по электронной почте в течение рабочего дня.','Не удалось отправить. Напишите нам на sales@huskron.com.'],
it:['Grazie. La richiesta è stata inviata; rispondiamo via e-mail entro un giorno lavorativo.','Spiacenti, invio non riuscito. Scriveteci a sales@huskron.com.'],
tr:['Teşekkürler. Talebiniz gönderildi; bir iş günü içinde e-postayla dönüş yapıyoruz.','Gönderilemedi. Lütfen sales@huskron.com adresine yazın.']}[document.documentElement.lang]||[];
const hkLive=/^https?:$/.test(location.protocol)&&!/claude|anthropic|artifact/.test(location.hostname);
const hkSend=(fm,kind,ok,done,sent)=>{const b=fm.querySelector('[type=submit]');if(b)b.disabled=true;
 const d=Object.fromEntries(new FormData(fm));d._kind=kind;d._page=location.href;d._lang=document.documentElement.lang;
 fetch('/api/form',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d)}).then(r=>{if(!r.ok)throw 0;ok.hidden=false;ok.textContent=sent||HKM[0];fm.reset();if(done)done()})
 .catch(()=>{ok.hidden=false;ok.textContent=HKM[1]}).finally(()=>{if(b)b.disabled=false})};
 const RATE_EUR=0.91,EU=['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE'];
 const LOC=(document.documentElement.lang||'en')+(document.documentElement.lang==='ar'?'-u-nu-latn':'');
 let CUR='';try{CUR=localStorage.getItem('hk-cur')||''}catch(e){}
 if(CUR!=='USD'&&CUR!=='EUR'){const r=((navigator.language||'').split('-')[1]||'').toUpperCase();CUR=(({es:'EUR',it:'EUR',fr:'EUR',ru:'USD',ar:'USD'})[document.documentElement.lang]||(EU.includes(r)?'EUR':'USD'))}
 const fmt=n=>{const v=CUR==='EUR'?n*RATE_EUR:n;try{return new Intl.NumberFormat(LOC,{style:'currency',currency:CUR,maximumFractionDigits:0,minimumFractionDigits:0}).format(Math.round(v))}catch(e){return (CUR==='EUR'?'€':'$')+Math.round(v)}};
 const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const ck=document.getElementById('ck');let cs='';try{cs=localStorage.getItem('hk-consent')||''}catch(e){}
 const setC=v=>{try{localStorage.setItem('hk-consent',v)}catch(e){}gtag('consent','update',{analytics_storage:v==='grant'?'granted':'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});ck.hidden=true};
 if(cs)setC(cs);else ck.hidden=false;
 ck.querySelectorAll('[data-ck]').forEach(b=>b.addEventListener('click',()=>setC(b.dataset.ck)));
 const co=document.getElementById('ck-open');if(co)co.addEventListener('click',e=>{e.preventDefault();ck.hidden=false});
 const items=()=>{try{return JSON.parse(localStorage.getItem('hk-cart-items')||'[]')}catch(e){return []}};
 const save=it=>{try{localStorage.setItem('hk-cart-items',JSON.stringify(it));localStorage.setItem('hk-cart',it.reduce((a,i)=>a+i.qty,0))}catch(e){}};
 const cc=document.getElementById('cc');const count=()=>{cc.textContent=items().reduce((a,i)=>a+(+i.qty||0),0)};count();
 document.getElementById('lang').addEventListener('change',e=>{location.href=e.target.value});
 const live=/huskron\.com$/.test(location.hostname);
 const f=document.getElementById('qform'),ok=document.getElementById('qok');
 if(f)f.addEventListener('submit',e=>{e.preventDefault();if(!f.checkValidity()){f.reportValidity();return}if(hkLive)return hkSend(f,'contact',ok);ok.hidden=false;ok.textContent=__PREVIEW__});
 const cart=document.getElementById('cart');
 if(cart){
  const T=JSON.parse(cart.dataset.t);
  const draw=()=>{const it=items();
   if(!it.length){cart.innerHTML='<p class="lead">'+esc(T.empty)+'</p><p style="margin-top:20px"><a class="btn btn-acc" href="'+esc(T.home)+'">'+esc(T.browse)+'</a></p>';document.getElementById('oform').hidden=true;count();return}
   document.getElementById('oform').hidden=false;
   const row=(i,k,q)=>'<tr><td><a href="'+esc(i.url)+'">'+esc(i.name)+'</a><br><small>'+esc(i.sku)+'</small></td><td><span class="qty"><button type="button" data-d="-1" data-k="'+k+'" aria-label="-">−</button><span>'+i.qty+'</span><button type="button" data-d="1" data-k="'+k+'" aria-label="+">+</button></span> <button type="button" class="rm" data-r="'+k+'">'+esc(T.remove)+'</button></td><td class="num">'+(i.usd>0?fmt(i.usd*i.qty):'—')+'</td></tr>';
   const head='<thead><tr><th>'+esc(T.item)+'</th><th>'+esc(T.qty)+'</th><th class="num">'+esc(T.price)+'</th></tr></thead>';
   let ot=0,qt=0,orows='',qrows='';it.forEach((i,k)=>{if(false){qt+=i.usd*i.qty;qrows+=row(i,k)}else{ot+=i.usd*i.qty;orows+=row(i,k)}});
   const c=(document.querySelector('#oform select[name=country]')||{}).value||'';const sh=shipCost(c,it.filter(i=>true));
   let h='';
   if(orows)h+='<h2 class="ch">'+esc(T.order)+'</h2><table class="ctab">'+head+'<tbody>'+orows+'</tbody></table><p class="ctot"><small>'+esc(T.sub)+'</small>'+fmt(ot)+'</p><p class="ctot cship"><small>'+esc(T.ship_h)+'</small>'+(sh!=null?fmt(sh):'<span>'+esc(T.shipp)+'</span>')+'</p>'+(sh!=null?'<p class="ctot"><small>'+esc(T.total)+'</small>'+fmt(ot+sh)+'</p>':'');
   if(qrows)h+='<h2 class="ch">'+esc(T.quote)+'</h2><table class="ctab">'+head+'<tbody>'+qrows+'</tbody></table>'+(qt?'<p class="ctot"><small>'+esc(T.sub)+'</small>'+fmt(qt)+'</p>':'')+'<p class="shipnote">'+esc(T.qnote)+'</p>';
   cart.innerHTML=h;
   const ln=i=>i.qty+' × '+i.sku+' ('+i.name+') '+(i.usd>0?fmt(i.usd*i.qty):'');
   document.getElementById('oitems').value=(orows?'['+T.order+']\n'+it.filter(i=>true).map(ln).join('\n')+'\n= '+fmt(ot)+(sh!=null?' + '+T.ship_h+' '+fmt(sh):'')+'\n':'')+(qrows?'['+T.quote+']\n'+it.filter(i=>false).map(ln).join('\n'):'');count()};
  const RATES=__RATES__;
  // carrier table pending: RATES = {zones:{ISO:'zone'}, zone:{kg/desi bands}}; null means "calculated with confirmation"
  const shipCost=(c,o)=>{if(!o.length)return 0;if(!c||!RATES.zones||!RATES.zones[c])return null;const z=RATES.rates[RATES.zones[c]];const d=o.reduce((a,i)=>a+(+i.desi||0)*i.qty,0);const b=z.find(x=>d<=x.max);return b?b.usd:null};
  const sel=document.querySelector('#oform select[name=country]');
  if(sel){let dn=null;try{dn=new Intl.DisplayNames([document.documentElement.lang],{type:'region'})}catch(e){}
   const opts=__ISO__.map(k=>[k,dn?dn.of(k):k]).sort((a,b)=>a[1].localeCompare(b[1],document.documentElement.lang));
   sel.innerHTML='<option value="">'+esc(T.csel)+'</option>'+opts.map(o=>'<option value="'+o[0]+'">'+esc(o[1])+'</option>').join('');
   const g=((navigator.language||'').split('-')[1]||'').toUpperCase();if(__ISO__.includes(g))sel.value=g;sel.addEventListener('change',()=>draw())}
  cart.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const it=items();
   if(b.dataset.r!==undefined){it.splice(+b.dataset.r,1)}else if(b.dataset.k!==undefined){const x=it[+b.dataset.k];x.qty=Math.max(1,x.qty+(+b.dataset.d))}save(it);draw()});
  draw();
  const of=document.getElementById('oform'),ook=document.getElementById('ook');
  of.addEventListener('submit',e=>{e.preventDefault();if(!of.checkValidity()){of.reportValidity();return}if(hkLive)return hkSend(of,'order',ook,()=>{save([]);draw()},T.sent);ook.hidden=false;ook.textContent=T.preview});
 }
}
</script>"""

def strip_head(h):
    for pat in [r"<title>.*?</title>\n?", r'<meta name="description"[^>]*>\n?', r'<link rel="canonical"[^>]*>\n?', r'<link rel="alternate"[^>]*>\n?',
                r'<meta property="og:[^>]*>', r'<meta name="twitter:[^>]*>\n?', r'<script type="application/ld\+json">.*?</script>\n?']:
        h = re.sub(pat, "", h, flags=re.S)
    return h

def block(s, start, end_tag):
    i = s.index(start); j = s.index(end_tag, i) + len(end_tag); return s[i:j]

def build(lang):
    home = open(os.path.join(SITE, "" if lang == "en" else lang, "index.html"), encoding="utf-8").read()
    C = importlib.import_module("c_" + lang); U = dict(C.UI); U.update(importlib.import_module("cart_ship").X[lang]); importlib.import_module("ship_pages").apply(C.PAGES, lang)
    if money.is_eur(lang):   # currency paragraphs describe the euro prices (terms "Prices", shipping "Payment")
        t = C.PAGES["terms"]["sections"]; t[1] = (t[1][0], [money.TERMS_PRICE[lang]], t[1][2])
        pay = C.PAGES["shipping"]["sections"][1]
        assert re.search(r"d[óo]l+ar", pay[1][1]), (lang, "shipping currency paragraph not found")
        C.PAGES["shipping"]["sections"][1] = (pay[0], [pay[1][0], money.PAY_NOTE[lang]] + pay[1][2:], pay[2])
    trm = importlib.import_module("tr_" + lang) if lang != "en" else None
    js_s = trm.JS if trm else {"preview": "Preview only: on huskron.com this form will send your request to the sales team."}
    sent = U["cart_sent"]
    head = strip_head(home[:home.index("</head>")])
    head = head.replace("</style>", CSS + "</style>", 1)
    header = block(home, "<header>", "</header>")
    footer = block(home, '<footer class="band">', "</footer>")
    ck = home[home.index('<div class="ck"'): home.index('<div class="mbar">')]
    mbar = block(home, '<div class="mbar">', "</div>")
    quote = block(home, '<section class="band" id="quote"', "</section>")
    plant = block(home, '<section class="band plant drafting" id="plant"', "</section>")
    loc = trm.META["locale"] if trm else "en_US"
    for slug in SLUGS:
        P = C.PAGES[slug]
        canon = BASE + url(lang, slug)
        alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{url(l, slug)}">\n' for l in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{BASE}{url("en", slug)}">\n'
        robots = '<meta name="robots" content="noindex, follow">\n' if slug == "cart" else ""
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "ContactPage" if slug == "contact" else ("AboutPage" if slug == "about" else "WebPage"), "name": P["h1"], "url": canon, "inLanguage": lang, "isPartOf": {"@id": BASE + "/#site"}},
            {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": U["home"], "item": BASE + pre(lang)},
                                                           {"@type": "ListItem", "position": 2, "name": P["h1"], "item": canon}]}]}
        if slug == "contact":
            ld["@graph"].append({"@type": "Organization", "@id": BASE + "/#org", "name": "Huskron", "url": BASE + "/",
                "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "email": "sales@huskron.com", "availableLanguage": LANGS}})
        meta = (f"<title>{E(P['title'])}</title>\n<meta name=\"description\" content=\"{E(P['desc'])}\">\n{robots}<link rel=\"canonical\" href=\"{canon}\">\n{alts}"
                f'<meta property="og:type" content="website"><meta property="og:site_name" content="Huskron"><meta property="og:title" content="{E(P["title"])}">'
                f'<meta property="og:description" content="{E(P["desc"])}"><meta property="og:url" content="{canon}"><meta property="og:locale" content="{loc}">\n'
                f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(",", ":"))}</script>\n')
        h = head.replace("<meta charset=\"utf-8\">", "<meta charset=\"utf-8\">\n" + meta, 1)
        if slug == "cart": h = re.sub(r'<meta name="robots" content="index[^"]*">\n?', "", h)   # one robots tag: noindex
        has_form = slug in ("contact", "processing-plants")
        hd = header if has_form else header.replace('href="#quote"', f'href="{url(lang, "contact")}#quote"')
        mb = mbar if has_form else mbar.replace('href="#quote"', f'href="{url(lang, "contact")}#quote"')
        # language switch and footer language links point to this page in each language
        hd = re.sub(r'<option value="(/(?:[a-z]{2}/)?)"', lambda m: f'<option value="{m.group(1)}{slug}/"', hd)
        ft = re.sub(r'href="(/(?:[a-z]{2}/)?)" hreflang=', lambda m: f'href="{m.group(1)}{slug}/" hreflang=', footer)
        crumbs = f'<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{pre(lang)}">{E(U["home"])}</a></li><li aria-current="page">{E(P["h1"])}</li></ol></nav>'
        top = (f'<section class="band ph1" style="padding-top:24px;padding-bottom:0" aria-labelledby="h1"><div class="wrap"><p class="kicker">{E(P["kicker"])}</p>'
               f'<h1 id="h1">{E(P["h1"])}</h1>' + (f'<p class="lead">{E(P["lead"])}</p>' if P["lead"] else ""))
        body = ""
        if slug == "contact":
            assert re.fullmatch(r"\d{10,15}", WA_NUMBER), "WA_NUMBER must be set (digits only)"
            wa = f'<a class="btn btn-acc" href="https://wa.me/{WA_NUMBER}" rel="noopener">{E(U["wa_btn"])}</a>'
            body = top + (f'<div class="cgrid"><div class="cbox"><h2>{E(U["email_h"])}</h2><a class="big" href="mailto:sales@huskron.com">sales@huskron.com</a><p>{E(U["email_p"])}</p></div>'
                          f'<div class="cbox" id="whatsapp"><h2>{E(U["wa_h"])}</h2><p>{E(U["wa_p"])}</p>{wa}</div>'
                          f'<div class="cbox"><h2>{E(U["langs_h"])}</h2><p>{E(U["langs_p"])}</p></div></div></div></section>') + quote
        elif slug == "cart":
            T = dict(empty=U["cart_empty"], browse=U["cart_browse"], item=U["cart_item"], qty=U["cart_qty"], price=U["cart_price"], total=U["cart_total"],
                     remove=U["cart_remove"], ship=U["cart_ship"], order=U["c_order"], quote=U["c_quote"], qnote=U["c_qnote"], ship_h=U["c_ship"], shipp=U["c_shipp"], sub=U["c_sub"], csel=U["c_csel"], sent=U["cart_sent"], preview=U["cart_preview"], home=pre(lang) + "#shop")
            steps = "".join(f"<li>{E(x)}</li>" for x in U["c_steps"])
            body = top + (f'<ol class="howto" aria-label="{E(U["c_how"])}">{steps}</ol><div class="cart-wrap"><div id="cart" data-t="{E(json.dumps(T, ensure_ascii=False))}"></div>'
                          f'<form id="oform" novalidate hidden>'
                          f'<h2>{E(U["cart_order_h"])}</h2><p>{E(U["cart_order_p"])}</p>'
                          f'<label>{E(U["cart_name"])}<input name="name" autocomplete="name" required></label>'
                          f'<label>{E(U["cart_email"])}<input type="email" name="email" autocomplete="email" required></label>'
                          f'<label>{E(U["cart_phone"])}<input type="tel" name="phone" autocomplete="tel"></label>'
                          f'<label>{E(U["cart_country"])}<select name="country" autocomplete="country" required></select></label>'
                          f'<label>{E(U["cart_addr"])}<textarea name="address" autocomplete="street-address" required></textarea></label>'
                          f'<label>{E(U["cart_note"])}<textarea name="note"></textarea></label>'
                          f'<input type="hidden" name="items" id="oitems">'
                          f'<button class="btn btn-acc" type="submit">{E(U["cart_send"])}</button><p class="ok" id="ook" role="status" hidden></p></form></div></div></section>')
        else:
            secs = ""
            for h2, paras, bullets in P.get("sections", []):
                secs += f"<h2>{E(h2)}</h2>" + "".join(f"<p>{E(x)}</p>" for x in paras) + ("<ul>" + "".join(f"<li>{E(x)}</li>" for x in bullets) + "</ul>" if bullets else "")
            body = top + f'<div class="doc">{secs}</div></div></section>'
            if slug == "processing-plants":
                body += plant + quote
            elif slug == "about":
                body += f'<section class="band" style="padding-top:24px"><div class="wrap"><a class="btn btn-acc" href="{url(lang, "contact")}">{E(C.PAGES["contact"]["h1"])}</a></div></section>'
        if slug in ("shipping", "privacy", "terms", "cart"):
            body = body.replace("padding-top:24px;padding-bottom:0", "padding-top:24px", 1)
        html_open = re.search(r"<html[^>]*>", home).group(0)
        js = money.set_js_rate(JS).replace("__RATES__", open(os.path.join(ROOT, "data/shipping_rates.json")).read().strip() or "{}").replace("__ISO__", json.dumps(ISO)).replace("__SENT__", json.dumps(sent, ensure_ascii=False)).replace("__PREVIEW__", json.dumps(js_s["preview"], ensure_ascii=False))
        out = (h.replace(re.search(r"<html[^>]*>", h).group(0), html_open) + "</head>\n<body>\n" + home[home.index('<a class="skip"'):home.index("</a>", home.index('<a class="skip"')) + 4] + "\n"
               + hd + "\n" + crumbs + '\n<main id="main">\n' + body + "\n</main>\n" + ft + "\n" + ck + mb + "\n" + js + "\n</body>\n</html>\n")
        d = os.path.join(SITE, "" if lang == "en" else lang, slug); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(out)

for l in LANGS: build(l)
print("pages built:", len(LANGS) * len(SLUGS))
