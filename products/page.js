<script>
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
 let CUR='';try{CUR=document.documentElement.lang==='en'&&localStorage.getItem('hk-cur')||''}catch(e){}
 if(CUR!=='USD'&&CUR!=='EUR'){const r=((navigator.language||'').split('-')[1]||'').toUpperCase();CUR=(({es:'EUR',it:'EUR',fr:'EUR',ru:'USD',ar:'USD'})[document.documentElement.lang]||(EU.includes(r)?'EUR':'USD'))}
 const fmt=n=>{const v=CUR==='EUR'?n*RATE_EUR:n;try{return (s=>document.documentElement.lang==='ar'?'\u2066'+s.replace(/\u200f/g,'')+'\u2069':s)(new Intl.NumberFormat((document.documentElement.lang||'en')+(document.documentElement.lang==='ar'?'-u-nu-latn':''),{style:'currency',currency:CUR,maximumFractionDigits:0,minimumFractionDigits:0}).format(Math.round(v)))}catch(e){return (CUR==='EUR'?'€':'$')+Math.round(v).toLocaleString('en-US')}};
 document.querySelectorAll('.pv').forEach(e=>e.textContent=fmt(+e.dataset.usd));
 document.querySelectorAll('.curnote').forEach(n=>n.hidden=CUR!=='EUR');
 const gm=document.getElementById('gm');
 document.querySelectorAll('.thumbs button').forEach(b=>b.addEventListener('click',()=>{
  document.querySelectorAll('.thumbs button').forEach(x=>x.setAttribute('aria-current',x===b));
  const i=gm.querySelector('img'),t=b.querySelector('img');
  if(t){if(i){i.classList.remove('cut');i.src=t.src;i.alt=t.alt}else{const n=t.cloneNode();n.removeAttribute('loading');n.width=800;n.height=600;gm.prepend(n)}}}));
 const ck=document.getElementById('ck');let cs='';try{cs=localStorage.getItem('hk-consent')||''}catch(e){}
 const setC=v=>{try{localStorage.setItem('hk-consent',v)}catch(e){}gtag('consent','update',{analytics_storage:v==='grant'?'granted':'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});ck.hidden=true};
 if(cs)setC(cs);else ck.hidden=false;
 ck.querySelectorAll('[data-ck]').forEach(b=>b.addEventListener('click',()=>setC(b.dataset.ck)));
 const co=document.getElementById('ck-open');if(co)co.addEventListener('click',e=>{e.preventDefault();ck.hidden=false});
 const hkItems=()=>{try{return JSON.parse(localStorage.getItem('hk-cart-items')||'[]')}catch(e){return []}};
 const hkCount=()=>hkItems().reduce((a,i)=>a+(+i.qty||0),0);
 const hkAdd=b=>{const d=b.dataset,it=hkItems(),x=it.find(i=>i.sku===d.sku);if(x)x.qty++;else it.push({sku:d.sku,name:d.name,usd:+d.usd,url:d.url,qty:1,mode:d.mode||'order',desi:d.desi?+d.desi:null});
  try{localStorage.setItem('hk-cart-items',JSON.stringify(it));localStorage.setItem('hk-cart',hkCount())}catch(e){}};
 const cc=document.getElementById('cc');cc.textContent=hkCount();
 document.addEventListener('click',e=>{const b=e.target.closest('.add');if(!b)return;hkAdd(b);cc.textContent=hkCount();const t=b.dataset.l||(b.dataset.l=b.textContent);b.textContent=__ADDED__;setTimeout(()=>b.textContent=t,1400)});
 document.getElementById('lang').addEventListener('change',e=>{location.href=e.target.value});
 const f=document.getElementById('qform'),ok=document.getElementById('qok');
 if(f)f.addEventListener('submit',e=>{e.preventDefault();if(!f.checkValidity()){f.reportValidity();return}if(hkLive)return hkSend(f,'product-quote',ok);ok.hidden=false;ok.textContent=__PREVIEW__});
}
</script>