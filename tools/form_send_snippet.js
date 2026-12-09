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
