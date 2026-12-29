/* Home da Cooltivo: capa, tríade, serviços, cases e formulário */
{
const $=(q,r=document)=>r.querySelector(q),$$=(q,r=document)=>[...r.querySelectorAll(q)];
const calm=matchMedia('(prefers-reduced-motion:reduce)');
/* Vídeos: tocam só quando estão na tela */
const seen=new WeakSet();
const io=new IntersectionObserver(es=>es.forEach(e=>{const v=e.target;if(e.isIntersecting&&!calm.matches)v.play().catch(()=>{});else v.pause()}),{threshold:.15});
const watch=()=>$$('video[data-auto]').forEach(v=>{if(!seen.has(v)){seen.add(v);v.muted=true;io.observe(v)}});
watch();
/* Celular: se o vídeo da capa não começar sozinho, tenta de novo no primeiro toque ou rolagem */
{const v=$('#capa'),go=()=>{if(v.paused&&!calm.matches&&scrollY<innerHeight)v.play().catch(()=>{})};['touchstart','scroll','click'].forEach(t=>addEventListener(t,go,{once:true,passive:true}))}
/* Capa e tríade acompanham a rolagem */
const nav=$('#nav'),st=$('#stage'),op=$('#topo'),tr=$('#trs'),barra=$('#barra');let cur=0,busy=false;
const cl=x=>Math.max(0,Math.min(1,x));
const set=i=>{if(i===cur)return;const prev=cur;cur=i;$$('#tr video').forEach((x,k)=>x.classList.toggle('old',k===prev));['#th button','#cx>div','#tr video'].forEach(q=>$$(q).forEach((x,k)=>x.classList.toggle('on',k===i)))};
const tick=()=>{busy=false;const y=scrollY,h=op.offsetHeight-innerHeight;nav.classList.toggle('s',y>h+innerHeight*.1);st.style.setProperty('--p',cl(y/h*1.15).toFixed(3));set(Math.min(2,Math.floor(cl((y-tr.offsetTop)/(tr.offsetHeight-innerHeight))*3)))};
const ask=()=>{if(!busy){busy=true;requestAnimationFrame(tick)}};
addEventListener('scroll',ask,{passive:true});addEventListener('resize',ask);tick();
$$('#th button').forEach((b,i)=>b.onclick=()=>scrollTo({top:tr.offsetTop+(tr.offsetHeight-innerHeight)*(i+.5)/3}));
/* A barra fixa sai de cena quando o formulário aparece */
new IntersectionObserver(([e])=>barra.classList.toggle('sai',e.isIntersecting||e.boundingClientRect.top<0),{threshold:.12}).observe($('#contato'));
/* Menu no celular */
const mb=$('#mb'),menu=o=>{nav.classList.toggle('o',o);mb.setAttribute('aria-expanded',o);mb.setAttribute('aria-label',o?'Fechar menu':'Abrir menu')};
mb.onclick=()=>menu(!nav.classList.contains('o'));$$('#menu a').forEach(a=>a.addEventListener('click',()=>menu(false)));
addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('o')){menu(false);mb.focus()}});
/* Serviços em palco: troca a cada 4,5 s enquanto está na tela. Para com o mouse ou o foco no texto, ao escolher um serviço ou com movimento reduzido */
{const P=$('#entregas'),bg=$$('.bg',P),sl=$$('.sl',P),tb=$$('.tabs button',P),DUR=4500;let c=0,vis=false,hov=false,stop=calm.matches,done=0,last=0,raf=0;
const vids=()=>bg.forEach((b,k)=>{const v=$('video',b);if(k===c&&vis&&!calm.matches)v.play().catch(()=>{});else v.pause()});
const go=n=>{bg.forEach((b,k)=>{b.classList.toggle('old',k===c&&n!==c);b.classList.toggle('on',k===n)});c=n;done=0;sl.forEach((s,k)=>s.classList.toggle('on',k===n));tb.forEach((b,k)=>{b.setAttribute('aria-current',k===n);b.style.setProperty('--k',stop&&k===n?1:0)});vids()};
const loop=t=>{if(!vis){raf=0;return}if(!stop&&!hov){done+=Math.min(64,t-last);if(done>=DUR)go((c+1)%sl.length);else tb[c].style.setProperty('--k',done/DUR)}last=t;raf=requestAnimationFrame(loop)};
new IntersectionObserver(([e])=>{vis=e.isIntersecting;vids();if(vis&&!raf){last=performance.now();raf=requestAnimationFrame(loop)}},{threshold:.35}).observe(P);
[$('.tx',P),$('.tabs',P)].forEach(el=>{el.addEventListener('mouseenter',()=>hov=true);el.addEventListener('mouseleave',()=>hov=false);el.addEventListener('focusin',()=>hov=true);el.addEventListener('focusout',()=>hov=false)});
const pick=i=>{stop=true;go(i);tb[i].style.setProperty('--k',1)};tb.forEach((b,i)=>b.onclick=()=>pick(i));
/* Arrastar o dedo para o lado troca o serviço */
let x0=0,y0=0;P.addEventListener('touchstart',e=>{x0=e.touches[0].clientX;y0=e.touches[0].clientY},{passive:true});
P.addEventListener('touchend',e=>{const t=e.changedTouches[0],dx=t.clientX-x0;if(Math.abs(dx)>45&&Math.abs(dx)>Math.abs(t.clientY-y0)*1.4)pick((c+(dx<0?1:-1)+sl.length)%sl.length)},{passive:true});go(0)}
/* Cases: no computador o detalhe aparece ao lado; no celular, abre embaixo do nome */
const wide=matchMedia('(min-width:901px)'),li=$$('#idx li'),view=$('#view');
const open=l=>{li.forEach(x=>{const o=x===l;x.classList.toggle('on',o);$('button',x).setAttribute('aria-expanded',o)});const was=$('video',view);view.innerHTML=wide.matches?$('.view',l).innerHTML:'';if(was&&wide.matches){$('.fr',view).style.background=`url("${was.poster}") center/cover`;view.classList.remove('troca');void view.offsetWidth;view.classList.add('troca')}watch()};
li.forEach(l=>{const b=$('button',l),on=()=>wide.matches&&!l.classList.contains('on')&&open(l);b.onclick=()=>open(l);b.onmouseenter=on;b.onfocus=on});
wide.addEventListener('change',()=>open($('#idx .on')));open(li[0]);
/* Método */
$('#play').onclick=e=>{const v=$('#met');v.controls=true;v.play().catch(()=>{});e.currentTarget.hidden=true;v.focus()};
/* Nossa história: troca a cada 2 s, só quando está na tela. Para com o mouse em cima, ao escolher uma foto ou com movimento reduzido */
{const c=$('#car'),im=[...c.querySelectorAll('img')],bt=[...c.querySelectorAll('button')];let k=0,vis=false,hov=false,stop=matchMedia('(prefers-reduced-motion:reduce)').matches;
const go=n=>{im.forEach((e,i)=>e.classList.toggle('old',i===k&&n!==k));k=n;c.classList.toggle('anda',!stop);im.forEach((e,i)=>{e.classList.toggle('on',i===n);e.setAttribute('aria-hidden',i!==n)});bt.forEach((e,i)=>e.setAttribute('aria-current',i===n))};go(0);
new IntersectionObserver(([e])=>{vis=e.isIntersecting;if(vis)im.forEach(x=>x.loading='eager')},{threshold:.25}).observe(c);
c.addEventListener('mouseenter',()=>hov=true);c.addEventListener('mouseleave',()=>hov=false);
bt.forEach((b,i)=>b.onclick=()=>{stop=true;go(i)});
setInterval(()=>{const n=(k+1)%im.length;if(vis&&!hov&&!stop&&!document.hidden&&im[n].complete&&im[n].naturalWidth)go(n)},2000)}
/* Formulário: envia por e-mail (FormSubmit). Se falhar, oferece o WhatsApp com as respostas prontas */
const f=$('#leadForm'),ids=['f-nome','f-empresa','f-email','f-int'],val=i=>$('#'+i).value.trim();
const okay=i=>{const v=val(i);return !!v&&(i!=='f-email'||/^\S+@\S+\.\S+$/.test(v))};
const mark=i=>{const g=okay(i),x=$('#'+i);x.classList.toggle('bad',!g);x.setAttribute('aria-invalid',!g);$('#'+i+'-e').hidden=g;return g};
ids.forEach(i=>$('#'+i).addEventListener('change',()=>mark(i)));
/* Limpa o erro enquanto a pessoa digita: se sumisse só ao sair do campo, o botão mudaria de lugar no meio do clique */
ids.forEach(i=>$('#'+i).addEventListener('input',()=>{if($('#'+i).classList.contains('bad')&&okay(i))mark(i)}));
f.addEventListener('submit',async e=>{e.preventDefault();
  const bad=ids.filter(i=>!mark(i));if(bad.length){$('#'+bad[0]).focus();return}
  const L=[['Nome','f-nome'],['Empresa','f-empresa'],['E-mail','f-email'],['Faturamento anual','f-fat'],['O que está na mesa','f-int']].map(([k,i])=>[k,val(i)]).filter(x=>x[1]);
  const wa='https://wa.me/5554991000102?text='+encodeURIComponent('Olá, Cooltivo! Vim pelo site.\n\n'+L.map(x=>'*'+x[0]+':* '+x[1]).join('\n'));
  const b=$('.fsend',f),t=$('span',b),er=$('#fErr');b.disabled=true;t.textContent='Enviando';er.hidden=true;
  let sent=false;
  if(window.PREVIA)sent=true;else try{const c=new AbortController(),to=setTimeout(()=>c.abort(),15000);
    const r=await fetch('https://formsubmit.co/ajax/kaue@cooltivo.com.br',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},signal:c.signal,body:JSON.stringify({_subject:'Diagnóstico de marca · site · '+val('f-empresa'),_template:'box',_captcha:'false',_replyto:val('f-email'),...Object.fromEntries(L),Origem:'Formulário da home (cooltivo.com.br)'})});
    clearTimeout(to);const j=await r.json().catch(()=>({}));sent=r.ok&&String(j.success)==='true'}catch(_){}
  const link=(txt,c)=>{const a=document.createElement('a');a.href=wa;a.target='_blank';a.rel='noopener';a.textContent=txt;if(c)a.className=c;return a};
  if(sent){const d=document.createElement('div');d.className='fdone';d.tabIndex=-1;d.setAttribute('role','status');const h=document.createElement('h3'),p=document.createElement('p');
    h.textContent='Recebemos, '+val('f-nome').split(' ')[0]+'.';p.textContent='Em até 1 dia útil a gente entra em contato para marcar a sua conversa de diagnóstico.'+(window.PREVIA?' (Esta é uma prévia: nada foi enviado.)':'');
    d.append(h,p,link('Adiantar pelo WhatsApp','btn'));f.replaceChildren(d);d.focus({preventScroll:true});d.scrollIntoView({block:'center'})}
  else{b.disabled=false;t.textContent='Pedir diagnóstico de marca';er.replaceChildren('Não conseguimos enviar agora. Suas respostas continuam aqui: tente de novo ou ',link('mande pelo WhatsApp'),'.');er.hidden=false}
});
}
