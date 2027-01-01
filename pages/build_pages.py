#!/usr/bin/env python3
"""Build the information pages (contact, about, cart, processing plants, shipping, privacy, terms)
in all 7 languages into site/. Run after i18n/build.py site, because it reuses each language's
translated header, footer, plant section and quote form from site/<lang>/index.html."""
import html, importlib, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "pages")); sys.path.insert(0, os.path.join(ROOT, "i18n")); sys.path.insert(0, os.path.join(ROOT, "products"))
import firma   # company behind the brand
import meta as head_meta   # title and description limits, share image
import money   # ES/FR/IT prices in EUR at the daily ECB rate; same RATE_EUR everywhere
import yasal_tr   # Turkish legal documents (only on the Turkish site; Emre's decision, 2026-12-28)
SITE = os.path.join(ROOT, "site")
BASE = "https://huskron.com"
LANGS = ["en", "es", "fr", "ar", "ru", "it", "tr"]
ISO = ['AD', 'AE', 'AF', 'AG', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'AZ', 'BA', 'BB', 'BD', 'BE', 'BF', 'BG', 'BH', 'BI', 'BJ', 'BN', 'BO', 'BR', 'BS', 'BT', 'BW', 'BY', 'BZ', 'CA', 'CD', 'CF', 'CG', 'CH', 'CI', 'CL', 'CM', 'CN', 'CO', 'CR', 'CU', 'CV', 'CY', 'CZ', 'DE', 'DJ', 'DK', 'DM', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ER', 'ES', 'ET', 'FI', 'FJ', 'FR', 'GA', 'GB', 'GD', 'GE', 'GH', 'GM', 'GN', 'GQ', 'GR', 'GT', 'GW', 'GY', 'HK', 'HN', 'HR', 'HT', 'HU', 'ID', 'IE', 'IL', 'IN', 'IQ', 'IR', 'IS', 'IT', 'JM', 'JO', 'JP', 'KE', 'KG', 'KH', 'KM', 'KN', 'KR', 'KW', 'KZ', 'LA', 'LB', 'LC', 'LI', 'LK', 'LR', 'LS', 'LT', 'LU', 'LV', 'LY', 'MA', 'MC', 'MD', 'ME', 'MG', 'MK', 'ML', 'MM', 'MN', 'MR', 'MT', 'MU', 'MV', 'MW', 'MX', 'MY', 'MZ', 'NA', 'NE', 'NG', 'NI', 'NL', 'NO', 'NP', 'NZ', 'OM', 'PA', 'PE', 'PG', 'PH', 'PK', 'PL', 'PS', 'PT', 'PY', 'QA', 'RO', 'RS', 'RU', 'RW', 'SA', 'SB', 'SC', 'SD', 'SE', 'SG', 'SI', 'SK', 'SL', 'SM', 'SN', 'SO', 'SR', 'SS', 'ST', 'SV', 'SY', 'SZ', 'TD', 'TG', 'TH', 'TJ', 'TL', 'TM', 'TN', 'TO', 'TR', 'TT', 'TW', 'TZ', 'UA', 'UG', 'US', 'UY', 'UZ', 'VE', 'VN', 'VU', 'WS', 'XK', 'YE', 'ZA', 'ZM', 'ZW']
SLUGS = ["contact", "about", "processing-plants", "shipping", "cart", "privacy", "terms"]
WA_NUMBER = "905321714864"   # +90 532 171 48 64, international format without + or spaces; must not be empty
E = html.escape

def rich(x):
    """Turkish pages: escaped text where "[text](/path/)" becomes a link (legal documents, terms, shipping)."""
    return re.sub(r"\[([^\]]+)\]\(((?:/|#|https://|mailto:)[^)\s\"]*)\)", r'<a href="\2">\1</a>', E(x))

def pre(l): return "/" if l == "en" else f"/{l}/"
def url(l, slug): return f"{pre(l)}{slug}/"

CSS = r"""
/* information pages + cart (foundry design) */
.crumbs{font:500 16px/1.4 var(--b);color:#DAD5CB}
.crumbs ol{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:2px 8px}
.crumbs li{display:flex;align-items:center;min-height:32px}.crumbs li:not(:last-child)::after{content:"/";margin-inline-start:8px;color:#A39D92}
.crumbs a{text-decoration:none;padding:4px 0}.crumbs a:hover{color:var(--acc);text-decoration:underline}
.hx.info h1{font-size:min(var(--ts,11vw),150px);line-height:.98;margin-top:8px;max-width:11em;text-wrap:balance}
.hx.info .kicker{margin:16px 0 0}.hx.info .lead{max-width:42em;margin-top:22px;font-size:21px;color:#E4DFD5}
.hx.info.pic{min-height:clamp(420px,66svh,640px)}
.hx.info.pic::after{background:linear-gradient(0deg,#0D0C0B 2%,#0D0C0BCC 45%,#0D0C0B80 80%,#0D0C0BB3 100%)}
html:is([lang=tr],[lang=es],[lang=fr],[lang=it],[lang=ru]) .hx.info h1{line-height:1.17}[dir=rtl] .hx.info h1{line-height:1.36}@media(max-width:700px){.crumbs ol{display:block}.crumbs li{display:inline;line-height:2}.crumbs li:not(:last-child)::after{margin-inline-end:8px}.crumbs a{padding:9px 0}}
.pg{padding:clamp(32px,4vw,64px) var(--px) clamp(56px,7vw,104px)}
.doc>section{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:12px clamp(32px,5vw,96px);border-top:2px solid var(--line);padding:clamp(28px,3vw,48px) 0}
.doc h2{font-size:clamp(34px,3.6vw,58px)}.doc p{color:#DAD5CB;max-width:42em}.doc p+p,.doc p+ul,.doc ul+p{margin-top:14px}
.doc ul{list-style:none;padding:0;max-width:42em}.doc li{display:flex;gap:12px;padding:5px 0;color:#DAD5CB}.doc li::before{content:"";flex:none;width:9px;height:9px;margin-top:10px;background:var(--acc)}
.cgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:2px}
.cbox{background:#1E1B18;padding:clamp(24px,2.6vw,40px);display:flex;flex-direction:column;gap:14px}
.cbox h2{font-size:clamp(38px,3.6vw,56px)}.cbox p{color:#CFCAC0}.cbox .big{font:600 22px/1.3 var(--b);color:var(--acc);text-underline-offset:5px;overflow-wrap:anywhere;padding:7px 0}
.cbox .btn{align-self:flex-start;margin-top:auto}.cbox#whatsapp{background:var(--acc);color:#0D0C0B}.cbox#whatsapp p{color:#2B1D03}.cbox#whatsapp .btn{background:#0D0C0B;color:#F4F1EA}
.firm{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:24px clamp(32px,5vw,96px);margin-top:clamp(48px,6vw,88px)}
.firm h2{font-size:clamp(38px,4.4vw,72px)}.firm p{color:#DAD5CB;margin-top:16px;max-width:30em}
.firm dl{border-bottom:2px solid var(--line)}.firm dl div{display:grid;grid-template-columns:minmax(0,.7fr) minmax(0,1.3fr);gap:4px 24px;border-top:2px solid var(--line);padding:16px 0}.firm dt{color:var(--mute)}.firm dd{font-weight:600;overflow-wrap:anywhere}.firm a{color:var(--acc);text-underline-offset:5px;display:inline-block;padding:4px 0}
@media(max-width:900px){.firm,.firm dl div{grid-template-columns:minmax(0,1fr)}}
.ctab{width:100%;border-collapse:collapse}
.ctab th,.ctab td{padding:18px 12px 18px 0;text-align:start;border-bottom:2px solid var(--line);vertical-align:middle}
.ctab thead th{font:600 16px var(--b);color:var(--mute)}
.ctab td a{font:600 20px/1.3 var(--b);text-decoration:none}.ctab td a:hover{color:var(--acc)}.ctab small{color:var(--mute);font-size:15px}
.ctab .num{text-align:end;white-space:nowrap;font:800 32px/1 var(--d);padding-inline-end:0}.ctab thead .num{font:600 16px var(--b)}
.qty{display:inline-flex;align-items:center;border:1px solid #6B665E}
.qty button{width:46px;height:46px;border:0;background:#2A2622;color:var(--ink);font-size:22px;cursor:pointer}.qty button:hover{background:var(--acc);color:#0D0C0B}
.qty span{min-width:42px;text-align:center;font-weight:600}
.rm{border:0;background:none;color:var(--mute);text-decoration:underline;text-underline-offset:4px;cursor:pointer;font-size:16px;min-height:46px;padding:0 10px}.rm:hover{color:var(--acc)}
.ctot{display:flex;justify-content:space-between;gap:24px;align-items:baseline;padding:14px 0;border-bottom:2px solid var(--line);font:800 36px/1.05 var(--d);color:var(--acc)}
.ctot small{font:600 18px/1.35 var(--b);color:var(--ink)}.ctot span{font:600 17px/1.35 var(--b);color:var(--mute);text-align:end}
.ch{font-size:clamp(34px,3.4vw,54px);margin:0 0 6px}
.howto{list-style:none;counter-reset:h;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:2px;margin:0 0 clamp(36px,4vw,64px);padding:0}
@media(max-width:1000px){.howto{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:480px){.howto{grid-template-columns:minmax(0,1fr)}}
.howto li{counter-increment:h;background:#1E1B18;padding:20px 22px;font-size:17px;line-height:1.4}.howto li::before{content:counter(h);display:block;font:900 54px/1 var(--d);color:var(--acc);margin-bottom:6px}
.cart-wrap{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:clamp(28px,4vw,72px);align-items:start}
#ook{font-size:20px;padding:22px 24px;grid-column:1/-1;order:-1}
#cart>.lead{font-size:22px}
#oform{grid-template-columns:minmax(0,1fr);background:#191613;border-top:6px solid var(--acc)}
#oform h2{font-size:clamp(34px,3.2vw,50px)}#oform>p{color:#CFCAC0}
.cta2{padding:0 var(--px) clamp(56px,7vw,104px)}
@media(max-width:1000px){.cgrid,.cart-wrap,.doc>section{grid-template-columns:minmax(0,1fr)}}
@media(max-width:600px){.ctab thead{display:none}.ctab tr{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:8px 12px;padding:16px 0;border-bottom:2px solid var(--line)}.ctab td{border:0;padding:0}.ctab td:first-child{grid-column:1/-1}.ctab .num{align-self:center}.ctot{font-size:32px}.hx.info .lead{font-size:19px}}
"""

# Turkish pages only: links inside the documents and the approval box in the cart
CSS_TR = r"""
.doc a{color:var(--acc);text-underline-offset:4px;overflow-wrap:anywhere}.doc li a{display:inline-block;padding:10px 0}.doc p a{padding:11px 0}
.okbox{flex-direction:row;align-items:flex-start;gap:14px;min-height:44px;font:500 17px/1.45 var(--b);color:#DAD5CB;cursor:pointer}
.okbox input{flex:none;width:28px;height:28px;min-height:0;margin:8px 0 0;padding:0;accent-color:var(--acc);cursor:pointer}
.okbox span{padding:10px 0}.okbox a{color:var(--acc);text-underline-offset:4px;padding:11px 0}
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
 .catch(()=>{ok.hidden=false;ok.textContent=HKM[1]}).finally(()=>{if(b)b.disabled=false;ok.scrollIntoView({block:'nearest'})})};
 const RATE_EUR=0.91,EU=['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE'];
 const LOC=(document.documentElement.lang||'en')+(document.documentElement.lang==='ar'?'-u-nu-latn':'');
 let CUR='';try{CUR=document.documentElement.lang==='en'&&localStorage.getItem('hk-cur')||''}catch(e){}
 if(CUR!=='USD'&&CUR!=='EUR'){const r=((navigator.language||'').split('-')[1]||'').toUpperCase();CUR=(({es:'EUR',it:'EUR',fr:'EUR',ru:'USD',ar:'USD'})[document.documentElement.lang]||(EU.includes(r)?'EUR':'USD'))}
 const fmt=n=>{const v=CUR==='EUR'?n*RATE_EUR:n;try{return (s=>document.documentElement.lang==='ar'?'\u2066'+s.replace(/\u200f/g,'')+'\u2069':s)(new Intl.NumberFormat(LOC,{style:'currency',currency:CUR,maximumFractionDigits:0,minimumFractionDigits:0}).format(Math.round(v)))}catch(e){return (CUR==='EUR'?'€':'$')+Math.round(v)}};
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
   if(!it.length){cart.innerHTML='<p class="lead">'+esc(T.empty)+'</p><p style="margin-top:24px"><a class="btn btn-acc" href="'+esc(T.home)+'">'+esc(T.browse)+'</a></p>';document.getElementById('oform').hidden=true;count();return}
   document.getElementById('oform').hidden=false;
   const row=(i,k,q)=>'<tr><td><a href="'+esc(i.url)+'">'+esc(i.name)+'</a><br><small>'+esc(i.sku)+'</small></td><td><span class="qty"><button type="button" data-d="-1" data-k="'+k+'" aria-label="-">−</button><span>'+i.qty+'</span><button type="button" data-d="1" data-k="'+k+'" aria-label="+">+</button></span> <button type="button" class="rm" data-r="'+k+'">'+esc(T.remove)+'</button></td><td class="num">'+(i.usd>0?fmt(i.usd*i.qty):'—')+'</td></tr>';
   const head='<thead><tr><th>'+esc(T.item)+'</th><th>'+esc(T.qty)+'</th><th class="num">'+esc(T.price)+'</th></tr></thead>';
   let ot=0,qt=0,orows='',qrows='';it.forEach((i,k)=>{if(false){qt+=i.usd*i.qty;qrows+=row(i,k)}else{ot+=i.usd*i.qty;orows+=row(i,k)}});
   const c=(document.querySelector('#oform select[name=country]')||{}).value||'';const sh=shipCost(c,it.filter(i=>true));
   let h='';
   if(orows)h+='<h2 class="ch">'+esc(T.order)+'</h2><table class="ctab">'+head+'<tbody>'+orows+'</tbody></table><p class="ctot"><small>'+esc(T.sub)+'</small>'+fmt(ot)+'</p><p class="ctot cship"><small>'+esc(T.ship_h)+'</small>'+(sh!=null?fmt(sh):'<span>'+esc(T.shipp)+'</span>')+'</p>'+(sh!=null?'<p class="ctot"><small>'+esc(T.total)+'</small>'+fmt(ot+sh)+'</p>':'');
   if(qrows)h+='<h2 class="ch">'+esc(T.quote)+'</h2><table class="ctab">'+head+'<tbody>'+qrows+'</tbody></table>'+(qt?'<p class="ctot"><small>'+esc(T.sub)+'</small>'+fmt(qt)+'</p>':'')+'<p class="curnote">'+esc(T.qnote)+'</p>';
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
  of.addEventListener('submit',e=>{e.preventDefault();if(!of.checkValidity()){of.reportValidity();return}if(hkLive)return hkSend(of,'order',ook,()=>{save([]);draw();ook.scrollIntoView({block:'center'})},T.sent);ook.hidden=false;ook.textContent=T.preview});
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
    C = importlib.import_module("c_" + lang); U = dict(C.UI); U.update(importlib.import_module("cart_ship").X[lang]); importlib.import_module("ship_pages").apply(C.PAGES, lang); firma.apply(C.PAGES, lang)
    if lang == "tr": yasal_tr.apply_terms(C.PAGES)
    T_ = rich if lang == "tr" else E
    if money.is_eur(lang):   # currency paragraphs describe the euro prices (terms "Prices", shipping "Payment")
        t = C.PAGES["terms"]["sections"]; t[1] = (t[1][0], [money.TERMS_PRICE[lang]], t[1][2])
        pay = C.PAGES["shipping"]["sections"][1]
        assert re.search(r"d[óo]l+ar", pay[1][1]), (lang, "shipping currency paragraph not found")
        C.PAGES["shipping"]["sections"][1] = (pay[0], [pay[1][0], money.PAY_NOTE[lang]] + pay[1][2:], pay[2])
    trm = importlib.import_module("tr_" + lang) if lang != "en" else None
    js_s = trm.JS if trm else {"preview": "Preview only: on huskron.com this form will send your request to the sales team."}
    sent = U["cart_sent"]
    head = strip_head(home[:home.index("</head>")])
    head = head.replace("</style>", CSS + (CSS_TR if lang == "tr" else "") + "</style>", 1)
    header = block(home, "<header>", "</header>")
    footer = block(home, '<footer class="band">', "</footer>")
    ck = home[home.index('<div class="ck"'): home.index('<div class="mbar">')]
    mbar = block(home, '<div class="mbar">', "</div>")
    quote = block(home, '<section class="band" id="quote"', "</section>")
    plant = block(home, '<section class="band plant drafting" id="plant"', "</section>")
    loc = trm.META["locale"] if trm else "en_US"
    for slug in SLUGS + (list(yasal_tr.DOCS) if lang == "tr" else []):
        legal = slug in yasal_tr.DOCS   # Turkish only: no other language versions
        P = yasal_tr.DOCS[slug] if legal else C.PAGES[slug]
        title, desc = head_meta.fit_title(P["title"]), P["desc"]
        canon = BASE + url(lang, slug)
        alts = (f'<link rel="alternate" hreflang="tr" href="{canon}">\n' if legal else
                "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{url(l, slug)}">\n' for l in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{BASE}{url("en", slug)}">\n')
        robots = '<meta name="robots" content="noindex, follow">\n' if slug == "cart" else ""
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "ContactPage" if slug == "contact" else ("AboutPage" if slug == "about" else "WebPage"), "name": P["h1"], "url": canon, "inLanguage": lang, "isPartOf": {"@id": BASE + "/#site"}},
            {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": U["home"], "item": BASE + pre(lang)},
                                                           {"@type": "ListItem", "position": 2, "name": P["h1"], "item": canon}]}]}
        if slug == "contact":
            ld["@graph"].append({"@type": "Organization", "@id": BASE + "/#org", "name": "Huskron", "url": BASE + "/", "parentOrganization": firma.LD,
                "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "email": "sales@huskron.com", "availableLanguage": LANGS}})
        meta = (f"<title>{E(title)}</title>\n<meta name=\"description\" content=\"{E(desc)}\">\n{robots}<link rel=\"canonical\" href=\"{canon}\">\n{alts}"
                f'<meta property="og:type" content="website"><meta property="og:site_name" content="Huskron"><meta property="og:title" content="{E(title)}">'
                f'<meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}">{head_meta.share(head_meta.BRAND_IMG, head_meta.brand_alt(lang))}<meta property="og:locale" content="{loc}">\n<meta name="twitter:card" content="summary_large_image">\n'
                f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(",", ":"))}</script>\n')
        h = head.replace("<meta charset=\"utf-8\">", "<meta charset=\"utf-8\">\n" + meta, 1)
        if slug == "cart": h = re.sub(r'<meta name="robots" content="index[^"]*">\n?', "", h)   # one robots tag: noindex
        has_form = slug in ("contact", "processing-plants")
        hd = header if has_form else header.replace('href="#quote"', f'href="{url(lang, "contact")}#quote"')
        mb = mbar if has_form else mbar.replace('href="#quote"', f'href="{url(lang, "contact")}#quote"')
        # language switch and footer language links point to this page in each language
        # (legal documents exist only in Turkish: their language links stay on the home pages)
        if not legal: hd = re.sub(r'<option value="(/(?:[a-z]{2}/)?)"', lambda m: f'<option value="{m.group(1)}{slug}/"', hd)
        ft = footer if legal else re.sub(r'href="(/(?:[a-z]{2}/)?)" hreflang=', lambda m: f'href="{m.group(1)}{slug}/" hreflang=', footer)
        crumbs = f'<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{pre(lang)}">{E(U["home"])}</a></li><li aria-current="page">{E(P["h1"])}</li></ol></nav>'
        photo = {"about": "hall", "processing-plants": "hall2", "contact": "drum", "shipping": "magyard"}.get(slug)
        w = max(len(x) for x in re.split(r"[\s-]", P["h1"])); cap = 11 if len(P["h1"]) <= 20 else (8 if len(P["h1"]) <= 40 else 6)
        ts = f"--ts:max({min(cap, 88 / (w * .47)):.1f}vw,{min(40, int(3.4 * 88 / (w * .5)))}px)"
        top = (f'<section class="hx info{" pic" if photo else ""}" aria-labelledby="h1" style="{ts}">'
               + (f'<img class="cov" src="/images/dk/{photo}.webp" srcset="/images/dk/{photo}-s.webp 760w, /images/dk/{photo}.webp 1203w" sizes="(max-width:700px) 60vw, 100vw" alt="" width="1203" height="903" fetchpriority="high">' if photo else "")
               + f'<div class="in">{crumbs}<p class="kicker">{E(P["kicker"])}</p><h1 id="h1">{E(P["h1"])}</h1>' + (f'<p class="lead">{E(P["lead"])}</p>' if P["lead"] else "") + '</div></section>\n<section class="pg">')
        if slug == "cart": mb = ""   # one action on the cart page: send the order
        body = ""
        if slug == "contact":
            assert re.fullmatch(r"\d{10,15}", WA_NUMBER), "WA_NUMBER must be set (digits only)"
            wa = f'<a class="btn btn-acc" href="https://wa.me/{WA_NUMBER}" rel="noopener">{E(U["wa_btn"])}</a>'
            body = top + (f'<div class="cgrid"><div class="cbox"><h2>{E(U["email_h"])}</h2><a class="big" href="mailto:sales@huskron.com">sales@huskron.com</a><p>{E(U["email_p"])}</p></div>'
                          f'<div class="cbox" id="whatsapp"><h2>{E(U["wa_h"])}</h2><p>{E(U["wa_p"])}</p>{wa}</div>'
                          f'<div class="cbox"><h2>{E(U["langs_h"])}</h2><p>{E(U["langs_p"])}</p></div></div>{firma.block(lang, E)}</section>') + re.sub(r'<h2 id="h-quote" data-alt="([^"]*)">[^<]*</h2>', r'<h2 id="h-quote">\1</h2>', quote)
        elif slug == "cart":
            T = dict(empty=U["cart_empty"], browse=U["cart_browse"], item=U["cart_item"], qty=U["cart_qty"], price=U["cart_price"], total=U["cart_total"],
                     remove=U["cart_remove"], ship=U["cart_ship"], order=U["c_order"], quote=U["c_quote"], qnote=U["c_qnote"], ship_h=U["c_ship"], shipp=U["c_shipp"], sub=U["c_sub"], csel=U["c_csel"], sent=U["cart_sent"], preview=U["cart_preview"], home=pre(lang) + "#shop")
            steps = "".join(f"<li>{E(x)}</li>" for x in U["c_steps"])
            body = top + (f'<ol class="howto" aria-label="{E(U["c_how"])}">{steps}</ol><div class="cart-wrap"><div id="cart" data-t="{E(json.dumps(T, ensure_ascii=False))}"></div><p class="ok" id="ook" role="status" hidden></p>'
                          f'<form id="oform" novalidate hidden>'
                          f'<h2>{E(U["cart_order_h"])}</h2><p>{E(U["cart_order_p"])}</p>'
                          f'<label>{E(U["cart_name"])}<input name="name" autocomplete="name" required></label>'
                          f'<label>{E(U["cart_email"])}<input type="email" name="email" autocomplete="email" required></label>'
                          f'<label>{E(U["cart_phone"])}<input type="tel" name="phone" autocomplete="tel"></label>'
                          f'<label>{E(U["cart_country"])}<select name="country" autocomplete="country" required></select></label>'
                          f'<label>{E(U["cart_addr"])}<textarea name="address" autocomplete="street-address" required></textarea></label>'
                          f'<label>{E(U["cart_note"])}<textarea name="note"></textarea></label>'
                          f'<input type="hidden" name="items" id="oitems">'
                          + (f'<label class="okbox"><input type="checkbox" name="onay" value="evet" required oninvalid="this.setCustomValidity({E(json.dumps(yasal_tr.ONAY_UYARI, ensure_ascii=False))})" onchange="this.setCustomValidity(\'\')">'
                             f'<span>{rich(yasal_tr.ONAY)}</span></label><input type="hidden" name="belge_surum" value="{yasal_tr.SURUM}">' if lang == "tr" else "")
                          + f'<button class="btn btn-acc" type="submit">{E(U["cart_send"])}</button></form></div></section>')
        else:
            secs = ""
            for h2, paras, bullets in P.get("sections", []):
                sid = yasal_tr.ANCHOR.get(h2) if legal else None
                secs += (f'<section id="{sid}">' if sid else "<section>") + f"<h2>{E(h2)}</h2><div>" + "".join(f"<p>{T_(x)}</p>" for x in paras) + ("<ul>" + "".join(f"<li><span>{T_(x)}</span></li>" for x in bullets) + "</ul>" if bullets else "") + "</div></section>"
            body = top + f'<div class="doc">{secs}</div>' + (firma.block(lang, E, False) if slug == "about" else "") + "</section>"
            if slug == "processing-plants":
                body += plant + quote
            elif slug == "about":
                body += f'<div class="cta2"><a class="btn btn-acc" href="{url(lang, "contact")}">{E(C.PAGES["contact"]["h1"])}</a></div>'
        html_open = re.search(r"<html[^>]*>", home).group(0)
        js = money.set_js_rate(JS).replace("__RATES__", open(os.path.join(ROOT, "data/shipping_rates.json")).read().strip() or "{}").replace("__ISO__", json.dumps(ISO)).replace("__SENT__", json.dumps(sent, ensure_ascii=False)).replace("__PREVIEW__", json.dumps(js_s["preview"], ensure_ascii=False))
        out = (h.replace(re.search(r"<html[^>]*>", h).group(0), html_open) + "</head>\n<body>\n" + home[home.index('<a class="skip"'):home.index("</a>", home.index('<a class="skip"')) + 4] + "\n"
               + hd + '\n<main id="main">\n' + body + "\n</main>\n" + ft + "\n" + ck + mb + "\n" + js + "\n</body>\n</html>\n")
        d = os.path.join(SITE, "" if lang == "en" else lang, slug); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(out)

for l in LANGS: build(l)
print("pages built:", len(LANGS) * len(SLUGS))
