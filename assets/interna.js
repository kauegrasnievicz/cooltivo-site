/* Páginas internas da Cooltivo */
{
const $=(q,r=document)=>r.querySelector(q),$$=(q,r=document)=>[...r.querySelectorAll(q)];
const calm=matchMedia('(prefers-reduced-motion:reduce)');
const io=new IntersectionObserver(es=>es.forEach(e=>{const v=e.target;if(e.isIntersecting&&!calm.matches)v.play().catch(()=>{});else v.pause()}),{threshold:.15});
$$('video[data-auto]').forEach(v=>{v.muted=true;io.observe(v)});
const nav=$('#nav'),top=$('#topo'),mb=$('#mb');
const tick=()=>nav.classList.toggle('s',scrollY>top.offsetHeight-90);addEventListener('scroll',tick,{passive:true});addEventListener('resize',tick);tick();
const menu=o=>{nav.classList.toggle('o',o);mb.setAttribute('aria-expanded',o);mb.setAttribute('aria-label',o?'Fechar menu':'Abrir menu')};
mb.onclick=()=>menu(!nav.classList.contains('o'));$$('#menu a').forEach(a=>a.addEventListener('click',()=>menu(false)));
addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('o')){menu(false);mb.focus()}});
/* Vídeo do case completo, com som */
const s=$('.som');if(s)s.onclick=()=>{const v=$('video',s.parentElement);io.unobserve(v);v.src=s.dataset.src;v.muted=false;v.loop=false;v.controls=true;s.parentElement.classList.add('on');s.hidden=true;$('#waFab').classList.add('pre');v.play().catch(()=>{});v.focus()};
/* Filtros (cases e parceiros) */
const g=$('#grade');$$('#fil button').forEach((b,i)=>b.onclick=()=>{$$('#fil button').forEach(x=>x.setAttribute('aria-pressed',x===b));g.classList.toggle('f',i>0);$$(':scope>li',g).forEach(l=>l.hidden=i>0&&!l.dataset.f.split('|').includes(b.textContent))});
}
