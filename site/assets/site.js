document.documentElement.classList.add('motion-ready');

const iconArrow = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';

function setupMenu(){
  const button=document.querySelector('.menu-toggle');
  const nav=document.querySelector('.nav-links');
  if(!button||!nav)return;
  const close=()=>{nav.classList.remove('open');document.body.classList.remove('menu-open');button.setAttribute('aria-expanded','false')};
  button.addEventListener('click',()=>{const open=nav.classList.toggle('open');document.body.classList.toggle('menu-open',open);button.setAttribute('aria-expanded',String(open))});
  nav.querySelectorAll('a').forEach(a=>a.addEventListener('click',close));
  document.addEventListener('keydown',e=>{if(e.key==='Escape')close()});
}

function setupReveal(){
  const items=document.querySelectorAll('.reveal');
  if(!items.length)return;
  if(!('IntersectionObserver' in window)||window.matchMedia('(prefers-reduced-motion: reduce)').matches){items.forEach(el=>el.classList.add('in-view'));return}
  const observer=new IntersectionObserver(entries=>entries.forEach(entry=>{if(entry.isIntersecting){entry.target.classList.add('in-view');observer.unobserve(entry.target)}}),{threshold:.08,rootMargin:'0px 0px -30px'});
  items.forEach(el=>observer.observe(el));
}

function setupWhatsApp(){
  const raw=document.body.dataset.whatsappNumber||'';
  const number=raw.replace(/\D/g,'');
  document.querySelectorAll('[data-whatsapp]').forEach(el=>{
    if(!number){el.remove();return}
    const text=encodeURIComponent(el.dataset.whatsappText||'Hello SealQ, I would like a wholesale quote for the PVS02 and valve vacuum bags.');
    el.href=`https://wa.me/${number}?text=${text}`;
    el.target='_blank';el.rel='noopener noreferrer';
  });
}

function setupForms(){
  document.querySelectorAll('form.js-inquiry').forEach(form=>{
    form.addEventListener('submit',async event=>{
      event.preventDefault();
      const status=form.querySelector('.form-status');
      const button=form.querySelector('button[type="submit"]');
      const original=button.innerHTML;
      button.disabled=true;button.textContent=form.dataset.sending||'Sending…';
      status.className='form-status';status.textContent='';
      const data=Object.fromEntries(new FormData(form).entries());
      try{
        const response=await fetch('/api/contact',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});
        const result=await response.json();
        if(!response.ok||!result.ok)throw new Error(result.error||'Request failed');
        status.className='form-status success';status.textContent=form.dataset.success||'Inquiry sent. Our B2B team will reply within 24 hours (Mon–Sat).';
        form.reset();
      }catch(error){
        status.className='form-status error';status.textContent=(form.dataset.error||'Send failed. Please email us directly at jasonyuan866@gmail.com.');
      }finally{
        button.disabled=false;button.innerHTML=original;status.scrollIntoView({behavior:'smooth',block:'nearest'});
      }
    });
  });
}

document.addEventListener('DOMContentLoaded',()=>{setupMenu();setupReveal();setupWhatsApp();setupForms()});
