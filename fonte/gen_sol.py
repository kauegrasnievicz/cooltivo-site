"""Soluções, segmentos, contato, eventos, materiais, privacidade e o menu Soluções."""
from gen_common import *
import conv, gen_detail, gen_lp
from data_sol import SOL, SOLD, SEG, SEGD, CATS, STEPS, REGION, START, CASESEG

def surl(slug): return H+'solucoes/'+slug+'/'
def gurl(slug): return H+'segmentos/'+slug+'/'
HUB=H+'solucoes/'
CONTATO=H+'contato/'; PRIV=H+'privacidade/'; EVENTOS=H+'eventos/'; MATERIAIS=H+'materiais/'
CASESD={c['slug']:c for c in gen_detail.CASES}
CATD={c[0]:c for c in CATS}

# ---------- menu Soluções (mega menu) ----------
MENU_CSS='''
/* ===== menu Soluções ===== */
.nav-dd{position:static}
@media (min-width:901px){header nav ul{align-items:center}}
.nav-dd-b{background:none;border:0;color:rgba(255,255,255,.78);font:inherit;font-size:14px;font-weight:400;display:inline-flex;align-items:center;gap:6px;padding:0;min-height:44px;cursor:pointer;transition:color .2s}
.nav-dd-b::after{content:"";width:6px;height:6px;border-right:1.5px solid currentColor;border-bottom:1.5px solid currentColor;transform:rotate(45deg) translateY(-2px);transition:transform .2s}
.nav-dd-b:hover,.nav-dd-b[aria-expanded="true"],.nav-dd-b.cur{color:var(--white)}
.nav-dd-b[aria-expanded="true"]::after{transform:rotate(-135deg) translateY(-1px)}
.mm{position:absolute;left:0;right:0;top:100%;background:var(--dark-3);border-top:1px solid var(--rule-d);border-bottom:1px solid var(--rule-d);box-shadow:0 24px 48px rgba(0,0,0,.35);opacity:0;visibility:hidden;transform:translateY(-4px);transition:opacity .2s,transform .2s,visibility .2s;z-index:120}
.nav-dd.open .mm{opacity:1;visibility:visible;transform:none}
.mm-in{max-width:var(--maxw);margin:0 auto;padding:36px var(--gut-r) 32px var(--gut);display:grid;grid-template-columns:2fr 7fr 2.4fr;gap:40px}
.mm .mono.mm-k{display:block;color:rgba(255,255,255,.5);margin-bottom:16px;font-size:11px}
.mm ul{list-style:none;display:grid;gap:2px}
header nav .mm a{display:block;padding:5px 0;font-size:14px;color:rgba(255,255,255,.78);border:0}
header nav .mm a:hover{color:var(--green)}
.mm-j a{display:flex!important;align-items:center;gap:10px}
.mm-j i{width:8px;height:8px;border-radius:50%;background:var(--c);flex:none}
.mm-sol{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px 32px}
.mm-sol .mm-g>a.mm-gh{color:var(--white);font-weight:600;font-size:14px;padding:0 0 6px;margin-bottom:4px;border-bottom:1px solid var(--rule-d)!important}
.mm-sol .mm-g>a.mm-gh:hover{color:var(--green)}
.mm-all{grid-column:1/-1;display:flex;justify-content:space-between;align-items:center;border-top:1px solid var(--rule-d);padding-top:18px;margin-top:4px;font-size:14px;color:rgba(255,255,255,.6)}
header nav .mm .mm-all a{display:inline-flex;color:var(--green);padding:0}
@media (min-width:901px){
  .nav-dd:hover .mm,.nav-dd:focus-within .mm{opacity:1;visibility:visible;transform:none}
}
@media (max-width:900px){
  .nav-dd-b{width:100%;justify-content:space-between;padding:18px 0;font-size:20px;color:var(--white);border-bottom:1px solid var(--rule-d)}
  .mm{position:static;opacity:1;visibility:visible;transform:none;box-shadow:none;border:0;display:none;background:transparent}
  .nav-dd.open .mm{display:block}
  .mm-in{grid-template-columns:1fr;gap:22px;padding:18px 0 10px}
  .mm-sol{grid-template-columns:1fr;gap:4px}
  .mm-sol .mm-g ul{display:none}
  .mm-sol .mm-g>a.mm-gh{border:0!important;padding:5px 0;margin:0;font-weight:400;color:rgba(255,255,255,.78)}
  header nav .mm a,.mm-sol .mm-g>a.mm-gh{font-size:16px!important;padding:7px 0;border:0}
  .mm-all{flex-direction:column;align-items:flex-start;gap:8px}
}
'''
MENU_JS='''<script id="mm-js">(function(){var d=document.querySelector('.nav-dd');if(!d)return;var b=d.querySelector('.nav-dd-b');
function s(o){d.classList.toggle('open',o);b.setAttribute('aria-expanded',o)}
b.addEventListener('click',function(e){e.stopPropagation();s(!d.classList.contains('open'))});
document.addEventListener('click',function(e){if(!d.contains(e.target))s(false)});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&d.classList.contains('open')){s(false);b.focus()}});
if(matchMedia('(min-width:901px)').matches){d.addEventListener('mouseleave',function(){s(false)})}})();</script>'''

def mega(cur=False):
    js=''.join(f'<li><a href="{url(k)}" style="--c:{J[k][2]}"><i></i>{J[k][0]}</a></li>' for k in ORDER)
    groups=''
    for cid,cn,_,_ in CATS:
        items=''.join(f'<li><a href="{surl(s["slug"])}">{s["name"]}</a></li>' for s in SOL if s['cat']==cid)
        groups+=f'<div class="mm-g"><a class="mm-gh" href="{HUB}#{cid}">{cn}</a><ul>{items}</ul></div>'
    segs=''.join(f'<li><a href="{gurl(s["slug"])}">{s["name"]}</a></li>' for s in SEG)
    return (f'<li class="nav-dd"><button type="button" class="nav-dd-b{" cur" if cur else ""}" aria-expanded="false" aria-controls="mm">Soluções</button>'
            f'<div class="mm" id="mm"><div class="mm-in">'
            f'<div class="mm-j"><span class="mono mm-k">Por jornada</span><ul>{js}</ul></div>'
            f'<div><span class="mono mm-k">Por solução</span><div class="mm-sol">{groups}</div></div>'
            f'<div><span class="mono mm-k">Por segmento</span><ul>{segs}</ul></div>'
            f'<div class="mm-all"><span>Não sabe por onde começar? Fale com um especialista.</span><a href="{HUB}">Ver todas as soluções <span aria-hidden="true">&rarr;</span></a></div>'
            f'</div></div></li>')

def add_mega(body, cur=False):
    if 'class="nav-dd"' in body or '<header>' not in body: return body
    i=body.index('<header>'); j=body.index('</header>')
    hb=body[i:j]
    nhb=re.sub(r'<li><a href="[^"]*#jornadas"[^>]*>Jornadas</a></li>',lambda m:mega(cur),hb,count=1)
    if nhb==hb: return body
    body=body[:i]+nhb+body[j:]
    return body+'\n'+MENU_JS

# ---------- rodapé ----------
def footer_top():
    L=lambda u,t:f'<li><a href="{u}">{t}</a></li>'
    jo=''.join(L(url(k),J[k][0]) for k in ORDER)
    so=''.join(L(surl(s),SOLD[s]['name']) for s in ['soc-24x7','pentest','iso-27001','lgpd-e-dpo','vciso','firewall-gerenciado'])+L(HUB,'Todas as soluções')
    sg=''.join(L(gurl(s['slug']),s['name']) for s in SEG)
    em=(L(url('quem'),'Quem somos')+L(url('quem')+'#faca-parte','Trabalhe conosco')+L(url('cases'),'Cases')+L(url('blog'),'Blog')
        +L(EVENTOS,'Eventos')+L(MATERIAIS,'Materiais gratuitos')+L(url('tech'),'Parceiros')+L(CONTATO,'Contato'))
    return f'''<div class="f-top">
      <div class="f-brand"><img src="media/logos/introduce-word-white.svg" alt="Introduce"><p>Segurança é a base de tudo.</p></div>
      <div class="f-col"><span class="mono">Jornadas</span><ul>{jo}</ul></div>
      <div class="f-col" id="f-solucoes"><span class="mono">Soluções</span><ul>{so}</ul></div>
      <div class="f-col"><span class="mono">Segmentos</span><ul>{sg}</ul></div>
      <div class="f-col"><span class="mono">Empresa</span><ul>{em}</ul></div>
      <div class="f-col"><span class="mono">Contato</span><ul>
        <li>introduce@introduce.com.br</li><li>54 3041 5254</li><li><a href="#conversao" data-conv="" data-cv-title="Falar com um especialista">WhatsApp comercial<br>54 99632-8229</a></li><li>Av. Therezinha Pauletti San Vitto, 208, sala 809<br>Caxias do Sul · RS</li><li><a href="#conversao" data-conv="CSIRT - Incidente em andamento" data-cv-title="Acionar o CSIRT agora" style="color:var(--green)">Incidente agora &rarr;</a></li></ul></div>
    </div>'''

def fix_footer(body):
    if '<footer>' not in body or 'id="f-seg"' in body: return body
    i=body.index('<div class="f-top">',body.index('<footer>'))
    j=body.index('<div class="grupo">',i)
    body=body[:i]+footer_top().replace('<span class="mono">Segmentos</span>','<span class="mono" id="f-seg">Segmentos</span>')+'\n    '+body[j:]
    body=body.replace('<span>Privacidade · Cookies · Termos</span>',f'<span><a href="{PRIV}">Privacidade e cookies</a> · <a href="{CONTATO}">Contato</a></span>')
    return body

FOOT_CSS='\n.f-top .f-brand{grid-column:1/3}\n.f-top .f-col{grid-column:span 2}\n@media (max-width:1100px) and (min-width:901px){.f-top{grid-template-columns:repeat(6,minmax(0,1fr))}.f-top .f-brand{grid-column:1/-1}}\n@media (max-width:900px){.f-top{grid-template-columns:1fr 1fr!important}.f-top .f-brand{grid-column:1/-1!important}.f-top .f-col{grid-column:auto!important}}\n'

# ---------- páginas de solução ----------
S_CSS='''
/* ===== soluções e segmentos ===== */
.lph .crumb2{display:flex;gap:8px;flex-wrap:wrap;margin-top:26px;font-size:13px;color:rgba(255,255,255,.6)}
.lph .crumb2 a{display:inline-flex;align-items:center;gap:8px;border:1px solid var(--rule-d);padding:6px 12px;transition:border-color .2s,color .2s}
.lph .crumb2 a:hover{border-color:var(--green);color:var(--white)}
.lph .crumb2 i{width:8px;height:8px;border-radius:50%;background:var(--c)}
.rel{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.rel a{border:1px solid var(--rule);background:var(--white);padding:10px 16px;font-size:14px;transition:border-color .2s}
.rel a:hover{border-color:var(--ink)}
.sg{list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.sg li[hidden]{display:none}
.sc{display:flex;flex-direction:column;gap:10px;height:100%;background:var(--white);padding:24px;border-top:3px solid var(--c,var(--green));transition:transform .25s,box-shadow .25s}
.sc:hover{transform:translateY(-2px);box-shadow:0 10px 30px rgba(0,0,0,.08)}
.sc .mono{color:var(--ink-3);font-size:11px}
.sc h3{font-size:1.2rem;font-weight:600;letter-spacing:-.01em}
.sc p{color:var(--ink-2);font-size:15px;line-height:1.55}
.sc .lnk{margin-top:auto;color:var(--ink);font-size:14px}
.scat{padding:40px 0;border-top:1px solid var(--rule)}
.scat:first-of-type{border-top:0;padding-top:0}
.scat-h{display:flex;justify-content:space-between;align-items:baseline;gap:24px;margin-bottom:20px;flex-wrap:wrap}
.scat-h h2{font-size:clamp(1.5rem,2.4vw,2rem)}
.scat-h p{color:var(--ink-2);font-size:15px}
.segs{list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.segs a{display:flex;flex-direction:column;gap:10px;height:100%;background:var(--dark);color:var(--white);padding:26px 24px;border-left:3px solid var(--c);transition:background .2s}
.segs a:hover{background:#3a3a3a}
.segs h3{font-size:1.25rem;font-weight:600}
.segs p{color:rgba(255,255,255,.7);font-size:15px;line-height:1.5}
.segs .lg{display:flex;gap:16px;align-items:center;flex-wrap:wrap;margin-top:auto;padding-top:10px}
.segs .lg img{height:22px;width:auto;max-width:90px;object-fit:contain;filter:brightness(0) invert(1);opacity:.7}
.jrow{list-style:none;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px}
.jrow a{display:flex;flex-direction:column;gap:8px;height:100%;padding:20px;border:1px solid var(--rule);background:var(--white);border-top:3px solid var(--c)}
.jrow b{font-weight:600}
.jrow span{font-size:14px;color:var(--ink-2);line-height:1.45}
.lgs{list-style:none;display:flex;flex-wrap:wrap;gap:16px 40px;align-items:center}
.lgs img{max-height:36px;max-width:130px;width:auto;object-fit:contain;filter:grayscale(1);opacity:.8}
.ct{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px}
.ct-l{grid-column:1/6}
.ct-l dl{border-top:2px solid var(--ink)}
.ct-l dl div{padding:18px 0;border-bottom:1px solid var(--rule)}
.ct-l dt{font-family:var(--mono);font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-3)}
.ct-l dd{margin-top:6px;font-size:18px}
.ct-l dd a{border-bottom:1px solid var(--rule)}
.ct-l dd a:hover{border-color:var(--ink)}
.ct .dg-f{grid-column:7/13}
.prose{max-width:760px}
.prose h2{font-size:1.4rem;font-weight:600;margin:40px 0 12px;letter-spacing:-.01em}
.prose p,.prose li{color:var(--ink-2);font-size:16.5px;line-height:1.7}
.prose ul{padding-left:20px;margin:10px 0}
.prose li{margin:6px 0}
.prose a{border-bottom:1px solid var(--rule)}
.ev{list-style:none;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
@media (max-width:900px){
  .sg,.segs{grid-template-columns:1fr 1fr}
  .jrow{grid-template-columns:1fr 1fr}
  .ct{grid-template-columns:1fr}.ct>*{grid-column:1/-1!important}
  .ct .dg-f{margin-top:24px}
  .ev{grid-template-columns:1fr}
}
@media (max-width:560px){.sg,.segs,.jrow{grid-template-columns:1fr}}
'''

def jchip(k):
    return f'<a href="{url(k)}" style="--c:{J[k][2]}"><i></i>Jornada {J[k][1]} · {J[k][0]}</a>'

def short(t,n=120):
    t=re.sub('<[^>]+>','',t)
    return t if len(t)<=n else t[:n].rsplit(' ',1)[0]+'…'

def sol_card(s, extra=''):
    col=J[s['j']][2]
    segs=' '.join(g['slug'] for g in SEG if s['slug'] in g['sols'])
    return f'<li data-f="{segs} {s["cat"]}"><a class="sc" href="{surl(s["slug"])}" style="--c:{col}"><span class="mono">{CATD[s["cat"]][1]}</span><h3>{s["name"]}</h3><p>{short(s["lede"])}</p><span class="lnk">Conhecer <span aria-hidden="true">&rarr;</span></span></a></li>'

def faq_html(qas): return ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in qas)

def cases_block(slugs, title='Quem já resolveu <b>com a Introduce.</b>'):
    cs=[CASESD[x] for x in slugs if x in CASESD]
    if not cs: return ''
    return f'''<section class="sec" style="background:var(--white)">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Cases</span><h2>{title}</h2></div>
    <ul class="idx rv">{''.join(gen_detail.case_card(c) for c in cs)}</ul>
  </div>
</section>'''

def sol_faq(s): return s['faq']+[START,REGION]

def sol_page(s):
    css=BASE_CSS+gen_lp.LP_CSS+S_CSS
    CA=conv.attrs(s['ck']); label=conv.CV[s['ck']][0]
    pains=''.join(f'<li>{p}</li>' for p in s['pains'])
    col=J[s['j']][2]
    ent=''.join(f'<li style="--c:{col}"><h3>{a}</h3><p>{b}</p></li>' for a,b in s['ent'])
    tags=''.join(f'<span class="t">{t}</span>' for t in s['tech'])
    steps=''.join(f'<li><span class="mono">0{i+1}</span><h3>{a}</h3><p>{b}</p></li>' for i,(a,b) in enumerate(STEPS[s['cat']]))
    rel=''.join(f'<a href="{surl(x["slug"])}">{x["name"]}</a>' for x in SOL if x['cat']==s['cat'] and x is not s)
    segs=[g for g in SEG if s['slug'] in g['sols']]
    segl=''.join(f'<a href="{gurl(g["slug"])}">{g["t"]}</a>' for g in segs)
    cat=CATD[s['cat']]
    return f'''{HEAD.format(title=s['name']+' · Introduce',desc=s['desc'])}<style>{css}</style>

{header('sol', H+'#diagnostico')}

<nav class="crumb mono" aria-label="Você está em"><div class="wrap"><a href="{H}">Início</a><span>/</span><a href="{HUB}">Soluções</a><span>/</span><b>{s['name']}</b></div></nav>

<section class="lph">
  <div class="wrap">
    <div class="lph-t">
      <span class="mono eb">{s['eb']}</span>
      <h1>{s['h1']}</h1>
      <p>{s['lede']}</p>
      <div class="acts"><a {CA} class="btn btn-g">{label} <span aria-hidden="true">&rarr;</span></a></div>
      <div class="crumb2">{jchip(s['j'])}</div>
    </div>
    <figure class="lph-m"><img src="media/{s['img'][0]}" alt="{s['img'][1]}"><figcaption class="mono">{cat[1]}</figcaption></figure>
  </div>
</section>

<section class="sec">
  <div class="wrap lpp">
    <div class="lpp-h rv"><span class="mono">O desafio</span><h2 style="margin-top:14px">Se alguma dessas cenas é familiar, <b>vale a conversa.</b></h2></div>
    <ul class="rv">{pains}</ul>
  </div>
</section>

<section class="sec" style="background:var(--paper-2)">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">O que entregamos</span><h2>{s['name']} <b>na Introduce.</b></h2></div>
    <ul class="lpe rv" style="grid-template-columns:repeat(2,minmax(0,1fr))">{ent}</ul>
    <div class="lpe-x rv"><span class="mono">Tecnologias e referências</span>{tags}<a class="lnk" href="{url('tech')}" style="margin-left:8px">Ver parceiros <span aria-hidden="true">&rarr;</span></a></div>
  </div>
</section>

{cases_block(s['cases'])}

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Como funciona</span><h2>Do primeiro contato <b>à operação.</b></h2></div>
    <ol class="lps rv">{steps}</ol>
    <p class="rv" style="margin-top:32px"><a {CA} class="btn btn-k">{label} <span aria-hidden="true">&rarr;</span></a></p>
  </div>
</section>

<section class="sec" style="background:var(--paper-2)">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Perguntas frequentes</span><h2>Antes de <b>conversar.</b></h2></div>
    <div class="lpq rv">{faq_html(sol_faq(s))}</div>
    <div class="rv" style="margin-top:48px"><span class="mono" style="color:var(--ink-3)">Outras soluções de {cat[1].lower()}</span><div class="rel">{rel}</div></div>
    {f'<div class="rv" style="margin-top:28px"><span class="mono" style="color:var(--ink-3)">Por segmento</span><div class="rel">{segl}</div></div>' if segl else ''}
  </div>
</section>

{conv.section(s['ck'],'Fale com um especialista','Conte o que precisa resolver.<br><b>A gente indica o caminho.</b>','Preencha os dados e o WhatsApp abre com a sua solicitação. Quem responde é um especialista da Introduce.')}

{FOOTER}

<script>
{JS_COMMON}
</script>
'''

SEGF_JS='''
(function(){var cs=document.querySelectorAll('.chip'),it=document.querySelectorAll('.sg li[data-f]');if(!cs.length)return;
function go(f){cs.forEach(function(x){x.setAttribute('aria-pressed',x.dataset.k===f)});it.forEach(function(l){l.hidden=!(f==='all'||(' '+l.dataset.f+' ').indexOf(' '+f+' ')>-1)});
document.querySelectorAll('.scat').forEach(function(sc){sc.hidden=!sc.querySelector('li[data-f]:not([hidden])')})}
cs.forEach(function(c){c.addEventListener('click',function(){go(c.dataset.k)})});
var q=new URLSearchParams(location.search).get('seg');if(q&&document.querySelector('.chip[data-k="'+q+'"]'))go(q);})();
'''

def hub_page():
    css=BASE_CSS+gen_lp.LP_CSS+S_CSS
    chips='<button class="chip" data-k="all" aria-pressed="true">Todos os segmentos</button>'+''.join(f'<button class="chip" data-k="{g["slug"]}" aria-pressed="false" style="--c:{g["col"]}"><i></i>{g["name"]}</button>' for g in SEG)
    cats=''
    for cid,cn,cp,jk in CATS:
        cards=''.join(sol_card(s) for s in SOL if s['cat']==cid)
        cats+=f'<div class="scat rv" id="{cid}"><div class="scat-h"><h2>{cn}</h2><p>{cp}</p></div><ul class="sg">{cards}</ul></div>'
    jr=''.join(f'<li><a href="{url(k)}" style="--c:{J[k][2]}"><span class="mono">Jornada {J[k][1]}</span><b>{J[k][0]}</b><span>{J[k][6]}</span></a></li>' for k in ORDER)
    return f'''{HEAD.format(title='Soluções · Introduce',desc='Soluções de cibersegurança da Introduce.')}<style>{css}</style>

{header('sol', H+'#diagnostico')}

<nav class="crumb mono" aria-label="Você está em"><div class="wrap"><a href="{H}">Início</a><span>/</span><b>Soluções</b></div></nav>

<section class="lh">
  <div class="wrap">
    <span class="mono eb">Soluções</span>
    <h1>Todas as soluções, <b>pelo caminho que fizer mais sentido.</b></h1>
    <p class="lede">Escolha pela solução que você já sabe que precisa, pela jornada que mais se parece com o seu momento ou pelo seu segmento.</p>
  </div>
</section>

<section class="sec" style="padding-top:clamp(48px,6vw,80px)">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Por solução</span><h2>O que você <b>precisa resolver?</b></h2></div>
    <div class="chips rv" role="group" aria-label="Filtrar soluções por segmento">{chips}</div>
    {cats}
  </div>
</section>

<section class="sec" style="background:var(--paper-2)">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Por jornada</span><h2>Soluções combinadas <b>pelo momento da empresa.</b></h2></div>
    <ul class="jrow rv">{jr}</ul>
  </div>
</section>

{segs_section()}

{conv.section('gen','Fale com um especialista','Não sabe por onde começar?<br><b>A gente indica o caminho.</b>','Preencha os dados e o WhatsApp abre com a sua solicitação. Quem responde é um especialista da Introduce.',with_select=True)}

{FOOTER}

<script>
{JS_COMMON}
{SEGF_JS}
</script>
'''

def segs_section(dark=True, exclude=None):
    lis=''
    for g in SEG:
        if g['slug']==exclude: continue
        lg=''.join(f'<img src="media/logos/clientes/{l}.png" alt="" loading="lazy">' for l in g['logos'][:3])
        lis+=f'<li><a href="{gurl(g["slug"])}" style="--c:{g["col"]}"><span class="mono" style="color:rgba(255,255,255,.55)">Segmento</span><h3>{g["t"]}</h3><p>{g["pains"][0]}</p><div class="lg">{lg}</div></a></li>'
    return f'''<section class="sec dark">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Por segmento</span><h2>Cibersegurança <b>para o seu setor.</b></h2></div>
    <ul class="segs rv">{lis}</ul>
  </div>
</section>'''

def seg_page(g):
    css=BASE_CSS+gen_lp.LP_CSS+S_CSS
    pains=''.join(f'<li>{p}</li>' for p in g['pains'])
    sols=''.join(sol_card(SOLD[x]) for x in g['sols'])
    lgs=''.join(f'<li><img src="media/logos/clientes/{l}.png" alt="{l}" loading="lazy"></li>' for l in g['logos'])
    names={'hed':'Hospital Ernesto Dornelles','tramontina':'Tramontina','terra-e-agua':'Terra & Água','caderode':'Caderode','familia-salton':'Família Salton','ventisol':'Ventisol','san-martin':'San Martin','urbano-alimentos':'Urbano Alimentos','roseflor':'Roseflor','kepler-weber':'Kepler Weber','bianchini':'Bianchini','unyterra':'Unyterra','grupo-savar':'Grupo Savar','alfa-transportes':'Alfa Transportes','tesc':'TESC','ituran':'Ituran','redebrasil':'Grupo Redebrasil','clube-do-valor':'Clube do Valor','lojas-edmil':'Lojas Edmil','asun':'Asun','le-card':'Le Card','ucs':'Universidade de Caxias do Sul','dufrio':'Dufrio','ludfor':'Ludfor','3s-corp':'Grupo 3S Corp','delivery-much':'Delivery Much'}
    lgs=''.join(f'<li><img src="media/logos/clientes/{l}.png" alt="{names.get(l,l)}" loading="lazy"></li>' for l in g['logos'])
    return f'''{HEAD.format(title=g['t']+' · Introduce',desc=g['desc'])}<style>{css}</style>

{header('sol', H+'#diagnostico')}

<nav class="crumb mono" aria-label="Você está em"><div class="wrap"><a href="{H}">Início</a><span>/</span><a href="{HUB}">Soluções</a><span>/</span><b>{g['name']}</b></div></nav>

<section class="lph" style="border-bottom:3px solid {g['col']}">
  <div class="wrap">
    <div class="lph-t" style="grid-column:1/-1">
      <span class="mono eb">Segmento · {g['name']}</span>
      <h1 style="max-width:24ch">{g['h1']}</h1>
      <p>{g['lede']}</p>
      <div class="acts"><a href="#diagnostico" class="btn btn-g">Falar com um especialista <span aria-hidden="true">&rarr;</span></a></div>
    </div>
  </div>
</section>

<section class="lpl" aria-label="Clientes do segmento">
  <div class="wrap"><span class="mono">Clientes do setor</span><ul>{lgs}</ul></div>
</section>

<section class="sec">
  <div class="wrap lpp">
    <div class="lpp-h rv"><span class="mono">Desafios do setor</span><h2 style="margin-top:14px">O que tira o sono <b>de quem lidera {g['name'].lower()}.</b></h2></div>
    <ul class="rv">{pains}</ul>
  </div>
</section>

<section class="sec" style="background:var(--paper-2)">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Soluções recomendadas</span><h2>Por onde as empresas <b>do setor começam.</b></h2></div>
    <ul class="sg rv">{sols}</ul>
    <p class="rv" style="margin-top:28px"><a class="lnk" href="{HUB}?seg={g['slug']}">Ver todas as soluções para {g['name'].lower()} <span aria-hidden="true">&rarr;</span></a></p>
  </div>
</section>

{cases_block(g['cases'],'Cases <b>do setor.</b>')}

{segs_section(exclude=g['slug'])}

{conv.section('gen','Fale com um especialista','Conte o que precisa resolver.<br><b>A gente indica o caminho.</b>','Preencha os dados e o WhatsApp abre com a sua solicitação. Quem responde é um especialista da Introduce que conhece o seu setor.',with_select=True)}

{FOOTER}

<script>
{JS_COMMON}
</script>
'''

def simple(title, desc, eb, h1, lede, body, cur=''):
    css=BASE_CSS+gen_lp.LP_CSS+S_CSS
    return f'''{HEAD.format(title=title,desc=desc)}<style>{css}</style>

{header(cur, H+'#diagnostico')}

<nav class="crumb mono" aria-label="Você está em"><div class="wrap"><a href="{H}">Início</a><span>/</span><b>{eb}</b></div></nav>

<section class="lh">
  <div class="wrap">
    <span class="mono eb">{eb}</span>
    <h1>{h1}</h1>
    <p class="lede">{lede}</p>
  </div>
</section>

{body}

{FOOTER}

<script>
{JS_COMMON}
</script>
'''

def contato_page():
    body=f'''<section class="sec" id="diagnostico">
  <div class="wrap ct">
    <div class="ct-l rv">
      <dl>
        <div><dt>WhatsApp comercial</dt><dd><a href="#conversao" data-conv="" data-cv-title="Falar com um especialista">54 99632-8229</a></dd></div>
        <div><dt>Telefone</dt><dd><a href="tel:+555430415254">54 3041 5254</a></dd></div>
        <div><dt>E-mail</dt><dd><a href="mailto:introduce@introduce.com.br">introduce@introduce.com.br</a></dd></div>
        <div><dt>Endereço</dt><dd>Av. Therezinha Pauletti San Vitto, 208, sala 809<br>Caxias do Sul · RS · <a href="https://www.google.com/maps/search/?api=1&query=Av.+Therezinha+Pauletti+San+Vitto+208+Caxias+do+Sul" target="_blank" rel="noopener">Ver no mapa</a></dd></div>
        <div><dt>Incidente em andamento</dt><dd><a href="#conversao" data-conv="CSIRT - Incidente em andamento" data-cv-title="Acionar o CSIRT agora">Acionar o CSIRT agora &rarr;</a></dd></div>
        <div><dt>Trabalhe conosco</dt><dd><a href="{url('quem')}#faca-parte">Ver vagas e valores</a></dd></div>
      </dl>
    </div>
    {conv.form('gen','f',with_select=True)}
  </div>
</section>'''
    return simple('Contato · Introduce','Fale com a Introduce.','Contato','Fale com <b>um especialista.</b>',
                  'Preencha os dados e o WhatsApp abre com a sua solicitação. Se preferir, use um dos canais abaixo.',body)

def eventos_page():
    evs=[p for p in gen_detail.ALLPOSTS if p['cat']=='eventos']
    cards=''.join(f'<li><a class="pc" href="{gen_detail.post_url(p["slug"])}">{gen_detail.visual(p["cover"])}<div class="meta"><b>Evento</b><span>{gen_detail.fdate(p["date"])}</span></div><h3>{p["title"]}</h3><p>{p["excerpt"]}</p><span class="src">Ler a cobertura &rarr;</span></a></li>' for p in evs)
    body=f'''<section class="sec">
  <div class="wrap">
    <div class="lpa rv" style="margin-bottom:64px">
      <div class="lpa-p" style="flex-direction:column"><span class="mono">Comunidade · Guardiões Digitais</span><h3>Mais de 1.500 especialistas trocando o que funciona na linha de frente.</h3><p>Os Encontros Guardiões Digitais reúnem líderes de tecnologia e segurança do Sul do Brasil para debater cibersegurança, governança e IA.</p>
        <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:18px"><a class="btn btn-k" href="https://conteudo.introduce.com.br/guardiao-digital-inscricao" target="_blank" rel="noopener">Quero participar do próximo encontro <span aria-hidden="true">&#8599;</span></a><a class="lnk" href="https://guardioesdigitais.com.br/" target="_blank" rel="noopener">Conhecer a comunidade <span aria-hidden="true">&#8599;</span></a></div></div>
      <figure class="lpa-f"><img src="media/time-palco.jpg" alt="Palestra em um Encontro Guardiões Digitais"><figcaption class="mono">Encontro Guardiões Digitais</figcaption></figure>
    </div>
    <div class="sec-head rv"><span class="mono">Edições</span><h2>Como foram <b>os últimos encontros.</b></h2></div>
    <ul class="ev rv">{cards}</ul>
  </div>
</section>'''
    return simple('Eventos Guardiões Digitais · Introduce','Encontros Guardiões Digitais.','Eventos','Encontros <b>Guardiões Digitais.</b>',
                  'Eventos da comunidade Guardiões Digitais, iniciativa do Grupo Introduce, sobre cibersegurança, governança e IA.',body)

def materiais_page():
    import gen_material
    cards=''
    for m in gen_material.MATS:
        v=('tile',m['kind']+'<br>gratuito','#9EFF00','#1E1E1E','Material') if m['fields']=='canvas' else ('tile','E-book<br>gratuito','#1E1E1E','#9EFF00','Material')
        cards+=f'<li><a class="pc" href="{gen_detail.post_url(m["slug"])}">{gen_detail.visual(v)}<div class="meta"><b>Material gratuito</b><span>{m["kind"]}</span></div><h3>{m["title"]}</h3><p>{m["excerpt"]}</p><span class="src">Baixar grátis &rarr;</span></a></li>'
    body=f'''<section class="sec">
  <div class="wrap">
    <ul class="ev rv">{cards}</ul>
    <p class="rv" style="margin-top:40px"><a class="lnk" href="{url('blog')}">Ver todos os conteúdos do blog <span aria-hidden="true">&rarr;</span></a></p>
  </div>
</section>'''
    return simple('Materiais gratuitos · Introduce','Materiais gratuitos da Introduce.','Materiais','Materiais gratuitos <b>para estruturar a segurança.</b>',
                  'Ferramentas e guias da Introduce para organizar a segurança da informação na sua empresa.',body)

PRIV_TXT='''<section class="sec">
  <div class="wrap prose">
    <p><b>Última atualização: dezembro de 2026.</b></p>
    <p>Este aviso explica como a Introduce trata os dados pessoais coletados neste site, em conformidade com a Lei Geral de Proteção de Dados Pessoais (Lei nº 13.709/2018, LGPD).</p>
    <h2>Quem é o controlador</h2>
    <p>Introduce, com sede na Av. Therezinha Pauletti San Vitto, 208, sala 809, Caxias do Sul, RS. Contato para assuntos de privacidade: <a href="mailto:introduce@introduce.com.br">introduce@introduce.com.br</a>.</p>
    <h2>Quais dados coletamos</h2>
    <ul>
      <li><b>Dados que você informa nos formulários:</b> nome, e-mail corporativo, WhatsApp, empresa, cargo e o assunto da solicitação.</li>
      <li><b>Origem da visita:</b> parâmetros de campanha (UTM) e a página em que o formulário foi preenchido.</li>
      <li><b>Dados de navegação:</b> informações coletadas por cookies e ferramentas de análise, como páginas visitadas, dispositivo e navegador.</li>
    </ul>
    <h2>Para que usamos</h2>
    <ul>
      <li>Responder à sua solicitação e entrar em contato com você sobre ela.</li>
      <li>Enviar os materiais que você pediu e, quando autorizado, comunicações sobre segurança da informação.</li>
      <li>Entender como o site é usado e melhorar o conteúdo e as campanhas.</li>
    </ul>
    <h2>Com quem compartilhamos</h2>
    <p>Ao enviar um formulário, a sua solicitação é aberta no WhatsApp, serviço da Meta, para que um especialista da Introduce responda. Também usamos fornecedores de hospedagem, análise de audiência e ferramentas de marketing, que tratam os dados conforme as nossas instruções. Não vendemos dados pessoais.</p>
    <h2>Por quanto tempo guardamos</h2>
    <p>Pelo tempo necessário para atender à finalidade da coleta ou para cumprir obrigações legais. Depois disso, os dados são excluídos ou anonimizados.</p>
    <h2>Cookies</h2>
    <p>Usamos cookies necessários para o funcionamento do site e cookies de análise e de marketing para medir o desempenho das páginas e campanhas. Você pode bloquear ou apagar cookies nas configurações do seu navegador.</p>
    <h2>Seus direitos</h2>
    <p>Você pode pedir a confirmação do tratamento, o acesso, a correção, a anonimização, a portabilidade ou a exclusão dos seus dados, além de informações sobre compartilhamento e a revogação do consentimento, conforme o artigo 18 da LGPD. Basta escrever para <a href="mailto:introduce@introduce.com.br">introduce@introduce.com.br</a>.</p>
    <h2>Segurança</h2>
    <p>Adotamos medidas técnicas e administrativas para proteger os dados pessoais contra acessos não autorizados e situações de perda, alteração ou vazamento.</p>
    <h2>Alterações</h2>
    <p>Este aviso pode ser atualizado. A data no topo da página indica a versão em vigor.</p>
  </div>
</section>'''

def privacidade_page():
    return simple('Privacidade e cookies · Introduce','Aviso de privacidade da Introduce.','Privacidade','Privacidade <b>e cookies.</b>',
                  'Como a Introduce trata os dados pessoais coletados neste site.',PRIV_TXT)

# lista de páginas: (arquivo local, slug no repo, html, meta-base)
def pages():
    out=[]
    out.append(('solucoes.html','solucoes',hub_page(),dict(t='Soluções de cibersegurança: SOC, ISO e mais',
        d='Soluções de cibersegurança da Introduce: SOC 24×7, pentest, ISO 27001, LGPD, vCISO, firewall, backup e mais. Filtre pelo seu segmento.',conv='gen',crumb=[('Soluções',HUB)])))
    for s in SOL:
        out.append(('sol-'+s['slug']+'.html','solucoes/'+s['slug'],sol_page(s),dict(t=s['name'],d=s['desc'],conv=s['ck'],sol=s,crumb=[('Soluções',HUB),(s['name'],surl(s['slug']))])))
    for g in SEG:
        out.append(('seg-'+g['slug']+'.html','segmentos/'+g['slug'],seg_page(g),dict(t=g['t'],d=g['desc'],conv='gen',seg=g,crumb=[('Soluções',HUB),(g['name'],gurl(g['slug']))])))
    out.append(('contato.html','contato',contato_page(),dict(t='Contato: fale com um especialista',d='Fale com a Introduce: WhatsApp comercial 54 99632-8229, telefone 54 3041 5254, e-mail e endereço em Caxias do Sul. Incidente agora? Acione o CSIRT.',conv='gen',crumb=[('Contato',CONTATO)])))
    out.append(('eventos.html','eventos',eventos_page(),dict(t='Eventos Guardiões Digitais',d='Encontros Guardiões Digitais: cibersegurança, governança e IA com líderes de tecnologia do Sul do Brasil. Veja as edições e participe do próximo.',conv='aware',crumb=[('Eventos',EVENTOS)])))
    out.append(('materiais.html','materiais',materiais_page(),dict(t='Materiais gratuitos de segurança',d='Canvas de Segurança da Informação e e-book Step by Step: materiais gratuitos da Introduce para estruturar a segurança da sua empresa.',conv='gen',crumb=[('Materiais',MATERIAIS)])))
    out.append(('privacidade.html','privacidade',privacidade_page(),dict(t='Privacidade e cookies',d='Aviso de privacidade da Introduce: quais dados o site coleta, para que usamos, com quem compartilhamos e como exercer seus direitos pela LGPD.',conv='gen',crumb=[('Privacidade',PRIV)])))
    return out
