/* Movimento em linha, igual em todas as páginas: a linha cresce e abre a seção, o título aparece em seguida */
{
const H=document.documentElement,$$=q=>[...document.querySelectorAll(q)];
const S='.work h2,.red h2,.pal .hd h2,.end h2,.fim h2,.qd h2,.cm h2,.rc h2,.cs h2,.pf h2,.qm h2,.pc h2,.vg h2,.cv h2';
$$(S+',.his .tm,.tese article>section+section>:first-child').forEach(h=>{const i=document.createElement('i');i.className='risca';i.setAttribute('aria-hidden','true');h.before(i)});
let L=[...$$('.risca'),...$$(S+',.his h2.pr,.hc h1,.hs h1,.num b,.tese article h2')],q=false;
L.forEach(e=>e.classList.contains('risca')||e.classList.add('sobe'));
const run=()=>{q=false;L=L.filter(e=>{if(e.getBoundingClientRect().top>innerHeight*.88)return true;e.classList.add('in');return false});if(!L.length){removeEventListener('scroll',ask);removeEventListener('resize',ask)}};
const ask=()=>{if(!q){q=true;requestAnimationFrame(run)}};
addEventListener('scroll',ask,{passive:true});addEventListener('resize',ask);
requestAnimationFrame(()=>requestAnimationFrame(run));
/* Menu no celular: tocar fora fecha */
document.addEventListener('click',e=>{const n=document.getElementById('nav');if(n&&n.classList.contains('o')&&!n.contains(e.target))document.getElementById('mb').click()});
H.classList.add('pronto');
}
