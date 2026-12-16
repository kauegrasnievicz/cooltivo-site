import re, html
SITE='/home/claude/introduce-site'
SCR='/home/claude/work/build'
H='https://cooltivo.com.br/introduce-v2/'
VAGAS='https://painel.umentor.com.br/inteligente_novos/?con_cod=int16175&pla=5'
SLUG={'escudo':'escudo-digital','guardioes':'guardioes-digitais','pilares':'pilares-de-seguranca','acao':'seguranca-em-acao','corp':'governanca-corporativa','quem':'quem-somos','cases':'cases','blog':'blog','tech':'tecnologia'}
J={ # name, number, strong, light, ink-on-paper, text-on-strong, short desc
 'escudo':   ('Escudo Digital','01','#A8A8A8','#C8C8C8','#5A5A5A','#1E1E1E','Proteção implantada e sustentada, com NOC 24×7.'),
 'guardioes':('Guardiões Digitais','02','#8400FF','#B57AFF','#6A00CC','#FFFFFF','Cultura de segurança e gestão do risco humano.'),
 'pilares':  ('Pilares de Segurança','03','#00E6B4','#00FFC8','#007A60','#06231C','ISO 27001, LGPD e os planos que sustentam auditoria.'),
 'acao':     ('Segurança em Ação','04','#005BFF','#6FA3FF','#0047C7','#FFFFFF','SOC próprio, CSIRT e resposta rápida a incidentes.'),
 'corp':     ('Governança Corporativa','05','#FF7C00','#FFA54D','#B35400','#1E1E1E','vCISO e GRC para levar a segurança ao conselho.'),
}
ORDER=['escudo','guardioes','pilares','acao','corp']
def url(k): return H+SLUG[k]+'/'

V2=open(SITE+'/v2.html',encoding='utf-8').read()
BASE_CSS=open(SCR+'/base.css',encoding='utf-8').read()
JCSS=open(SCR+'/jextra.css',encoding='utf-8').read()
mi=V2.index('<svg class="mandala-svg"'); mj=V2.index('</svg>',V2.index('class="hub"'))+6
MANDALA=V2[mi:mj]
pi=V2.index('<aside class="esp"'); POPUP=V2[pi:V2.index('</aside>',pi)+8]
ci=V2.index('<ul class="certs'); CERTS=V2[ci:V2.index('</ul>',ci)+5]

# footer with real links
FOOTER=V2[V2.index('<footer>'):V2.index('</footer>')+9]
for k in ORDER:
    FOOTER=FOOTER.replace(f'href="#jornadas" data-front-link="{k}"',f'href="{url(k)}"')
FOOTER=FOOTER.replace('<li><a href="#quem">Quem somos</a></li><li><a href="#historias">Histórias</a></li><li><a href="#perspectivas">Perspectivas</a></li>',f'<li><a href="{url("quem")}">Quem somos</a></li><li><a href="{url("quem")}#faca-parte">Trabalhe conosco</a></li><li><a href="{url("cases")}">Cases</a></li><li><a href="{url("blog")}">Blog</a></li>')
FOOTER=re.sub(r'<li><a href="[^"]*">Histórias</a></li>',f'<li><a href="{url("cases")}">Cases</a></li>',FOOTER)
FOOTER=re.sub(r'<li><a href="[^"]*">Perspectivas</a></li>',f'<li><a href="{url("blog")}">Blog</a></li>',FOOTER)
FOOTER=re.sub(r'<li><a href="[^"]*">Quem somos</a></li>',f'<li><a href="{url("quem")}">Quem somos</a></li>',FOOTER)
if 'Trabalhe conosco' not in FOOTER: FOOTER=FOOTER.replace(f'<li><a href="{url("quem")}">Quem somos</a></li>',f'<li><a href="{url("quem")}">Quem somos</a></li><li><a href="{url("quem")}#faca-parte">Trabalhe conosco</a></li>')
assert 'Trabalhe conosco' in FOOTER and 'Histórias' not in FOOTER

HEAD='''<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Sora:wght@300;400;600;700&display=swap" rel="stylesheet">
'''
NAV_CSS='''
header nav a[aria-current="page"]{color:var(--white)}
header nav .nav-fp{color:var(--green)}
'''
def header(cur='', csirt='#diagnostico'):
    items=[('Jornadas',H+'#jornadas','j'),('Parceiros',url('tech'),'tech'),('Cases',url('cases'),'cases'),('Blog',url('blog'),'blog'),('Quem somos',url('quem'),'quem'),('Trabalhe conosco',url('quem')+'#faca-parte','fp')]
    lis=''.join(f'<li><a href="{u}"'+(' aria-current="page"' if k==cur else '')+(' class="nav-fp"' if k=='fp' else '')+f'>{t}</a></li>' for t,u,k in items)
    return f'''<div class="util mono" id="topo"><div class="wrap"><a href="{csirt}" class="sos">Sob ataque agora? <b>Acione o CSIRT &rarr;</b></a></div></div>
<header>
  <div class="wrap">
    <a href="{H}" class="logo" aria-label="Introduce, início"><img src="media/logos/introduce-word-white.svg" alt="Introduce"></a>
    <nav aria-label="Principal"><ul>{lis}</ul></nav>
    <a href="{csirt if csirt.startswith('#') else H+'#diagnostico'}" class="btn btn-g">Fazer meu diagnóstico</a>
  </div>
</header>'''

JS_COMMON='''
var RM=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
(function(){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.08,rootMargin:'0px 0px -40px'});document.querySelectorAll('.rv').forEach(function(e){io.observe(e)})})();
(function(){document.querySelectorAll('.st-media[data-src]').forEach(function(m){var b=m.querySelector('.st-play');if(!b)return;b.addEventListener('click',function(){document.querySelectorAll('.st-media video').forEach(function(v){v.pause()});var v=document.createElement('video');v.src=m.dataset.src;v.controls=true;v.playsInline=true;v.autoplay=true;v.setAttribute('aria-label',b.getAttribute('aria-label'));m.appendChild(v);m.classList.add('playing');v.focus()})})})();
'''
JS_POPUP='''
(function(){
  var box=document.getElementById('esp'),x=document.getElementById('espX'),anchor=document.getElementById('%s'),done=false;
  if(!box||!anchor)return;
  try{if(sessionStorage.getItem('espFechado'))return}catch(e){}
  function check(){if(done)return;if(anchor.getBoundingClientRect().bottom<window.innerHeight*0.6){done=true;box.hidden=false;requestAnimationFrame(function(){requestAnimationFrame(function(){box.classList.add('show')})});window.removeEventListener('scroll',check)}}
  window.addEventListener('scroll',check,{passive:true});check();
  var hid={};function upd(){box.classList.toggle('away',!!(hid.f||hid.d))}
  new IntersectionObserver(function(es){es.forEach(function(e){hid.f=e.isIntersecting;upd()})},{threshold:.05}).observe(document.querySelector('footer'));
  var dg=document.getElementById('diagnostico');if(dg)new IntersectionObserver(function(es){es.forEach(function(e){hid.d=e.isIntersecting;upd()})},{threshold:.2}).observe(dg);
  x.addEventListener('click',function(){box.classList.remove('show');setTimeout(function(){box.hidden=true},400);try{sessionStorage.setItem('espFechado','1')}catch(e){}});
})();
'''
JS_FORM='''
(function(){var f=document.getElementById('dform');if(!f)return;var ok=document.getElementById('dok'),er=document.getElementById('derr');
  f.addEventListener('submit',function(e){e.preventDefault();var bad=false;['f-nome','f-empresa','f-email'].forEach(function(id){var i=document.getElementById(id),v=i.value.trim();var inv=!v||(id==='f-email'&&!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(v));i.setAttribute('aria-invalid',inv);if(inv)bad=true});er.hidden=!bad;if(bad)return;f.hidden=true;ok.hidden=false;ok.focus()})})();
'''
PLAY='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15l13-7.5z"/></svg>'
MIC='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>'
def e(s): return s  # copy is authored as HTML-safe strings
