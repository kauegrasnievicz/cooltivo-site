/* Entrada ao rolar, igual em todas as páginas: títulos sobem de trás da linha, imagens abrem como cortina */
{
const H=document.documentElement,$$=q=>[...document.querySelectorAll(q)];
const T='.hc h1,.hs h1,.work h2,.red h2,.his h2.pr,.end h2,.fim h2,.qd h2,.cm h2,.rc h2,.cs h2,.pf h2,.qm h2,.pc h2,.vg h2,.cv h2,.pal .hd h2,.num b';
const I='.hc>.md,.his .ph,.fc>li,.grd .fr,.ln .fr,.gal img,.qm img,.pc .im,.prox>.md';
let L=[...$$(T).map(e=>[e,'sobe']),...$$(I).map(e=>[e,'abre'])];
if(!matchMedia('(prefers-reduced-motion:reduce)').matches){
  L.forEach(([e,c])=>e.classList.add(c));
  /* Itens lado a lado entram em sequência curta */
  const show=(e,i)=>{e.style.setProperty('--at',Math.min(i,6)*.07+'s');e.classList.add('in')};
  let q=false;
  const run=()=>{q=false;const go=[];L=L.filter(x=>{const [e,c]=x;if(!e.offsetParent&&getComputedStyle(e).position!=='fixed')return true;const r=e.getBoundingClientRect(),y=c==='sobe'?r.top-r.height*1.05:r.top;if(y<innerHeight*.88){go.push([e,y]);return false}return true});
    const row={};go.forEach(([e,y])=>{const k=Math.round(y/20);show(e,row[k]=(row[k]??-1)+1)});
    if(!L.length){removeEventListener('scroll',ask);removeEventListener('resize',ask)}};
  const ask=()=>{if(!q){q=true;requestAnimationFrame(run)}};
  addEventListener('scroll',ask,{passive:true});addEventListener('resize',ask);
  document.addEventListener('focusin',e=>{const p=e.target.closest('.abre,.sobe');if(p)p.classList.add('in')});
  document.addEventListener('click',e=>{if(e.target.closest('#fil'))ask()});
  requestAnimationFrame(()=>requestAnimationFrame(run));
}
H.classList.add('pronto');
}
