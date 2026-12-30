/* Tríade de Valor: acende no triângulo a frente que está na tela e toca o vídeo do método */
{
const $$=q=>[...document.querySelectorAll(q)],t=document.querySelector('.tg'),v=$$('.vx'),p=$$('.pn');let busy=false;
const tick=()=>{busy=false;const m=innerHeight*.5;let i=0;p.forEach(e=>{if(e.getBoundingClientRect().top<m)i=+e.dataset.i});t.classList.toggle('foco',i>0);v.forEach(a=>a.classList.toggle('on',+a.dataset.i===i))};
addEventListener('scroll',()=>{if(!busy){busy=true;requestAnimationFrame(tick)}},{passive:true});addEventListener('resize',tick);tick();
document.getElementById('play').onclick=e=>{const m=document.getElementById('met');m.controls=true;m.play().catch(()=>{});e.currentTarget.hidden=true;m.focus()};
}
