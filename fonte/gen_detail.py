import re, math
from gen_common import *
from gen_cases import LIST_CSS, jdots, NUM2K
from data_cases import CASES
from data_posts import POSTS

def case_url(slug): return url('cases')+slug+'/'
def post_url(slug): return url('blog')+slug+'/'
def link(u): return post_url(u[5:]) if u.startswith('post:') else u
MESES=['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro']
def fdate(d):
    if not d: return ''
    y,m,dd=d.split('-'); return f'{int(dd)} de {MESES[int(m)-1]} de {y}'
CATN={'artigos':'Artigo','cases':'Case','eventos':'Evento','imprensa':'Imprensa','video':'Vídeo'}

# ---------- HED: texto novo enviado pelo cliente ----------
def hed_post():
    L=[l.strip() for l in open('/mnt/user-data/attachments/de98d41f-cb9b-5605-adcb-470ced0ea431/40447566-attachment.txt',encoding='utf-8').read().split('\n') if l.strip()]
    title=L[0].replace('Hospital Ernesto Dornelles: m','M',1)
    body=[]
    for l in L[1:]:
        l=l.replace('liderado pelo nosso CISO, Brian','liderado pelo nosso CISO, Brayan')
        if len(l)<60 and not l.endswith('.') and not l.endswith(':'): body.append('H:'+l)
        elif l.startswith('"Hoje atuamos como escoteiros') or l.startswith('"Hoje não falamos'): body.append('Q:'+l.strip('"“”'))
        else: body.append(l)
    def curly(t):
        out='';o=True
        for ch in t:
            if ch=='"': out+=('“' if o else '”'); o=not o
            else: out+=ch
        return out
    body=[curly(b) for b in body]
    return dict(slug='hed-10-milhoes-em-tecnologia',cat='cases',date='',author='Introduce',role='',case='hospital-ernesto-dornelles',
        title=L[0],
        excerpt='Firewall, endpoint, wireless, SOC MDR 24×7×365 e uma jornada de governança que começou na resposta a um incidente, em 2016.',
        cover=('img','v2-hed.jpg','Entrevista do case Hospital Ernesto Dornelles','50% 30%'),body=body,source=None)
ALLPOSTS=[hed_post()]+POSTS
ALLPOSTS.sort(key=lambda p:p['date'] or '9999',reverse=True)

DETAIL_CSS='''
/* ===== página de case ===== */
.crumb{background:var(--dark-3);border-bottom:1px solid var(--rule-d)}
.crumb .wrap{display:flex;gap:10px;align-items:center;min-height:44px;color:rgba(255,255,255,.5);flex-wrap:wrap}
.crumb a:hover{color:var(--white)}
.crumb b{color:var(--green);font-weight:400}
.ch{background:var(--dark-3);color:var(--white);padding-bottom:clamp(120px,14vw,200px)}
.ch .wrap{padding-top:clamp(48px,7vw,96px);display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:end}
.ch-id{grid-column:1/-1;display:flex;align-items:center;gap:18px;flex-wrap:wrap;margin-bottom:12px}
.ch-logo{background:#fff;padding:10px 16px;height:56px;display:inline-flex;align-items:center;border-radius:4px}
.ch-logo img{max-height:36px;max-width:160px;width:auto}
.ch-logo .wm{color:var(--ink);font-weight:700;font-size:18px;letter-spacing:-.02em}
.ch-id .mono{color:rgba(255,255,255,.6)}
.ch h1{grid-column:1/9;font-size:clamp(2.2rem,4.8vw,4.2rem);max-width:18ch}
.ch .lede{grid-column:9/13;font-size:18px;color:rgba(255,255,255,.82)}
.cm{margin-top:calc(-1 * clamp(96px,12vw,170px))}
.cm .frame{position:relative;aspect-ratio:16/9;background:#000;overflow:hidden}
.cm .frame img,.cm .frame video,.cm .frame iframe{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;border:0}
.cm .frame .st-play{left:24px;bottom:24px;min-height:56px;padding:0 22px 0 18px;font-size:15px}
.cm .frame.logo{background:var(--white);display:grid;place-items:center;aspect-ratio:21/8;border-top:4px solid var(--c)}
.cm .frame.logo img{position:static;width:auto;height:auto;max-width:50%;max-height:45%;object-fit:contain}
.cm .frame.logo .wm{font-size:clamp(2.4rem,6vw,5rem);font-weight:700;letter-spacing:-.04em}
.cm figcaption{margin-top:10px;color:var(--ink-3)}
.cfacts{list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-bottom:1px solid var(--rule)}
.cfacts li{padding:26px 20px 26px 0;border-right:1px solid var(--rule)}
.cfacts li+li{padding-left:20px}
.cfacts li:last-child{border-right:0}
.cfacts b{display:block;font-size:clamp(2rem,3.6vw,3rem);font-weight:300;letter-spacing:-.05em;line-height:1}
.cfacts span{display:block;margin-top:10px;font-family:var(--mono);font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-3)}
.cbody{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:start}
.cside{grid-column:1/4;position:sticky;top:96px;display:flex;flex-direction:column;gap:22px}
.cside dl{border-top:2px solid var(--ink)}
.cside dt{font-family:var(--mono);font-size:10px;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-3);padding-top:16px}
.cside dd{padding:6px 0 16px;border-bottom:1px solid var(--rule);font-size:15px}
.cside dd a{border-bottom:1px solid currentColor}
.jlinks{display:flex;flex-direction:column;gap:8px}
.jlinks a{display:flex;align-items:center;gap:10px;border:0!important}
.jlinks a i{width:10px;height:10px;border-radius:50%;background:var(--c)}
.jlinks a:hover{text-decoration:underline}
.cside .btn{width:100%}
.cmain{grid-column:5/13;display:flex;flex-direction:column;gap:56px}
.cblk .mono{color:var(--green-ink);display:block;margin-bottom:14px}
.cblk h2{font-size:clamp(1.6rem,2.6vw,2.2rem);margin-bottom:18px}
.cblk p{font-size:18px;line-height:1.65;color:var(--ink-2);max-width:62ch}
.cblk p+p{margin-top:14px}
.cblk ul{list-style:none;border-top:1px solid var(--rule)}
.cblk li{padding:14px 0 14px 30px;border-bottom:1px solid var(--rule);font-size:17px;line-height:1.55;position:relative}
.cblk li::before{content:"";position:absolute;left:0;top:23px;width:14px;height:2px;background:var(--ink)}
.cblk.res li::before{content:"✓";background:none;width:auto;height:auto;top:13px;color:var(--green-ink);font-weight:700}
.cblk li b{font-weight:600}
.bq{background:var(--dark-3);color:var(--white);padding:clamp(28px,4vw,48px);position:relative}
.bq::before{content:"“";position:absolute;top:-6px;left:clamp(20px,3vw,40px);font-size:120px;line-height:1;color:var(--green);font-weight:600}
.bq blockquote{font-size:clamp(1.3rem,2.2vw,1.8rem);line-height:1.35;letter-spacing:-.02em;font-weight:300;margin-top:36px}
.bq cite{display:block;margin-top:20px;font-style:normal;font-size:14px}
.bq cite b{display:block;font-weight:600}
.bq cite span{color:rgba(255,255,255,.6)}
.techb .chips2{display:flex;flex-wrap:wrap;gap:10px}
.techb .chips2 span{border:1px solid var(--rule-d);padding:12px 18px;font-size:16px;transition:background .25s,color .25s,border-color .25s}
.techb .chips2 span:hover{background:var(--green);color:var(--dark-3);border-color:var(--green)}
.more{list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.mc{display:flex;flex-direction:column;background:var(--white);height:100%;border-top:3px solid var(--c);transition:transform .3s,box-shadow .3s}
.mc:hover{transform:translateY(-4px);box-shadow:0 18px 40px rgba(0,0,0,.08)}
.mc .mc-l{height:110px;display:grid;place-items:center;border-bottom:1px solid var(--rule);padding:18px}
.mc .mc-l img{max-height:48px;max-width:70%;width:auto}
.mc .mc-l .wm{font-size:22px;font-weight:700;letter-spacing:-.03em}
.mc .mc-b{padding:20px 22px 24px;display:flex;flex-direction:column;gap:10px;flex:1}
.mc .mc-b .mono{font-size:10px;color:var(--ink-3)}
.mc h3{font-size:19px;font-weight:600;letter-spacing:-.02em;line-height:1.25}
.mc .lnk{margin-top:auto;align-self:flex-start;font-size:13px}
/* ===== página de artigo ===== */
.ah{background:var(--paper);padding-top:clamp(48px,7vw,96px)}
.ah .wrap{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px}
.ah .meta{grid-column:3/11}
.ah h1{grid-column:3/11;font-size:clamp(2.1rem,4.4vw,3.8rem);margin-top:18px}
.ah .ex{grid-column:3/11;margin-top:20px;font-size:20px;color:var(--ink-2);max-width:56ch}
.ah .by{grid-column:3/11;margin-top:26px;display:flex;align-items:center;gap:14px;padding-top:20px;border-top:1px solid var(--rule)}
.ah .by .av{width:44px;height:44px;border-radius:50%;background:var(--dark-3);display:grid;place-items:center;flex:none}
.ah .by .av img{width:22px}
.ah .by b{display:block;font-weight:600;font-size:15px}
.ah .by span{font-size:13px;color:var(--ink-3)}
.acover{margin-top:clamp(40px,5vw,64px);display:block!important}
.acover .pc-img{aspect-ratio:21/9}
.acover .pc-img .tile b{font-size:clamp(2.4rem,6vw,5rem)}
.abody{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:start}
.ashare{grid-column:1/3;position:sticky;top:110px;display:flex;flex-direction:column;gap:10px}
.ashare .mono{color:var(--ink-3);font-size:10px}
.ashare button,.ashare a{display:inline-flex;align-items:center;gap:8px;min-height:40px;padding:0 14px;border:1px solid var(--rule);background:transparent;font-size:13px;font-weight:500;color:var(--ink);align-self:flex-start;transition:background .2s}
.ashare button:hover,.ashare a:hover{background:var(--white)}
.art{grid-column:3/11;font-size:19px;line-height:1.75;color:var(--ink)}
.art p{margin:0 0 22px;max-width:68ch}
.art h2{font-size:clamp(1.5rem,2.4vw,2rem);margin:48px 0 16px;font-weight:600;letter-spacing:-.025em;line-height:1.2}
.art ul{list-style:none;margin:0 0 26px;border-top:1px solid var(--rule)}
.art li{padding:12px 0 12px 28px;border-bottom:1px solid var(--rule);position:relative;font-size:18px;line-height:1.55}
.art li::before{content:"";position:absolute;left:0;top:24px;width:12px;height:2px;background:var(--green-ink)}
.art li b,.art p b{font-weight:600}
.art .pq{margin:36px 0;padding:6px 0 6px 26px;border-left:4px solid var(--green);font-size:clamp(1.4rem,2.4vw,1.9rem);line-height:1.3;letter-spacing:-.02em;font-weight:300}
.art .src{margin-top:40px;padding-top:18px;border-top:1px solid var(--rule);font-size:14px;color:var(--ink-3)}
.art .src a{border-bottom:1px solid currentColor}
.acase{margin:40px 0;display:grid;grid-template-columns:auto 1fr auto;gap:20px;align-items:center;background:var(--dark-3);color:var(--white);padding:22px 24px}
.acase .ch-logo{height:48px}
.acase .mono{color:var(--green);font-size:10px}
.acase b{display:block;font-weight:600;font-size:17px;margin-top:4px}
@media (max-width:900px){
  .ch .wrap,.cbody,.ah .wrap,.abody{grid-template-columns:1fr}
  .ch .wrap>*,.cbody>*,.ah .wrap>*,.abody>*{grid-column:1/-1!important}
  .ch .lede{margin-top:12px}
  .cside{position:static;order:2}
  .cmain{order:1}
  .more{grid-template-columns:1fr 1fr}
  .ashare{position:static;flex-direction:row;flex-wrap:wrap;order:2;margin-top:24px}
  .acase{grid-template-columns:1fr}
}
@media (max-width:560px){
  .cfacts{grid-template-columns:1fr}
  .cfacts li,.cfacts li+li{padding:18px 0;border-right:0;border-bottom:1px solid var(--rule)}
  .more{grid-template-columns:1fr}
  .art{font-size:18px}
  .acover .pc-img{aspect-ratio:4/3}
  .cm .frame.logo{aspect-ratio:16/9}
}
'''
from gen_blog import BLOG_CSS, visual

def logo_chip(c):
    return f'<span class="ch-logo"><img src="media/logos/clientes/{c["logo"]}" alt="{c["name"]}"></span>' if c['logo'] else f'<span class="ch-logo"><span class="wm">{c["name"]}</span></span>'

def jcol(c): return J[NUM2K[c['j'][0]]][2]

def media_html(c):
    m=c['media']
    if m[0]=='video':
        return f'''<figure class="cm rv"><div class="frame st-media" data-src="media/{m[1]}"><img src="media/{m[2]}" alt="Entrevista do case {c['name']}"><button class="st-play" aria-label="Assistir à história de {c['name']}">{PLAY}<span>Assistir ao case · {m[3]}</span></button></div></figure>'''
    if m[0]=='yt':
        return f'''<figure class="cm rv"><div class="frame"><iframe src="https://www.youtube-nocookie.com/embed/{m[1]}" title="Vídeo do case {c['name']}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div></figure>'''
    if m[0]=='photo':
        cap='SOC Introduce · monitoramento 24×7' if 'soc' in m[1] else c['name']
        return f'''<figure class="cm rv"><div class="frame"><img src="media/{m[1]}" alt="{cap}" style="object-position:{m[2]}"></div><figcaption class="mono">{cap}</figcaption></figure>'''
    inner=f'<img src="media/logos/clientes/{c["logo"]}" alt="{c["name"]}">' if c['logo'] else f'<span class="wm">{c["name"]}</span>'
    return f'<figure class="cm rv"><div class="frame logo" style="--c:{jcol(c)}">{inner}</div></figure>'

def mini_case(c):
    inner=f'<img src="media/logos/clientes/{c["logo"]}" alt="{c["name"]}" loading="lazy">' if c['logo'] else f'<span class="wm">{c["name"]}</span>'
    return f'<li><a class="mc" href="{case_url(c["slug"])}" style="--c:{jcol(c)}"><div class="mc-l">{inner}</div><div class="mc-b"><div class="cc-top" style="display:flex;justify-content:space-between;align-items:center;gap:8px"><span class="mono">{c["sector"]}</span>{jdots(c["j"])}</div><h3>{c["h1"]}</h3><span class="lnk">Ver o case <span aria-hidden="true">&rarr;</span></span></div></a></li>'

def related_cases(c,n=3):
    others=[o for o in CASES if o['slug']!=c['slug']]
    others.sort(key=lambda o:(-len(set(o['j'])&set(c['j'])),CASES.index(o)))
    return others[:n]

def case_page(c):
    css=BASE_CSS+LIST_CSS+DETAIL_CSS+NAV_CSS
    facts=''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in c['facts'])
    factsh=f'<ul class="cfacts rv">{facts}</ul>' if facts else ''
    jl=''.join(f'<a href="{url(NUM2K[n])}" style="--c:{J[NUM2K[n]][2]}"><i></i>{n} · {J[NUM2K[n]][0]}</a>' for n in c['j'])
    tech_side=''.join(f'{t}<br>' for t in c['tech'])
    EXT=' target="_blank" rel="noopener"'
    press=''.join('<dd><a href="'+link(u)+'"'+('' if u.startswith('post:') else EXT)+'>'+s+': '+t+'</a></dd>' for s,t,u in c['press'])
    pressh=f'<dt>Leia mais</dt>{press}' if press else ''
    def blk(n,lab,h,items,cls='',as_list=True):
        body=''.join(f'<li>{i}</li>' for i in items) if as_list else ''.join(f'<p>{i}</p>' for i in items)
        tag='ul' if as_list else 'div'
        return f'<section class="cblk {cls} rv"><span class="mono">{n} · {lab}</span><h2>{h}</h2><{tag}>{body}</{tag}></section>'
    q=c.get('quote'); qh=''
    if q:
        role=f'<span>{q[2]}</span>' if q[2] else ''
        qh=f'<div class="bq rv"><blockquote>{q[0]}</blockquote><cite><b>{q[1]}</b>{role}</cite></div>'
    q2=c.get('quote2'); q2h=''
    if q2: q2h=f'<div class="bq rv" style="background:var(--ink)"><blockquote>{q2[0]}</blockquote><cite><b>{q2[1]}</b><span>{q2[2]}</span></cite></div>'
    chips=''.join(f'<span>{t}</span>' for t in c['tech'])
    more=''.join(mini_case(o) for o in related_cases(c))
    return f'''{HEAD.format(title=f"Case {c['name']} · Introduce",desc=re.sub('<[^>]+>','',c['lede']))}<style>{css}</style>

{header('cases', H+'#diagnostico')}
<nav class="crumb mono" aria-label="Você está em"><div class="wrap"><a href="{H}">Início</a><span>/</span><a href="{url('cases')}">Cases</a><span>/</span><b>{c['name']}</b></div></nav>

<section class="ch">
  <div class="wrap">
    <div class="ch-id">{logo_chip(c)}<span class="mono">Case · {c['sector']}</span>{jdots(c['j'])}</div>
    <h1>{c['h1']}</h1>
    <p class="lede">{c['lede']}</p>
  </div>
</section>

<div class="wrap">{media_html(c)}{factsh}</div>

<section class="sec" style="padding-top:clamp(56px,7vw,96px)">
  <div class="wrap cbody">
    <aside class="cside rv" aria-label="Resumo do case">
      <dl>
        <dt>Cliente</dt><dd>{c['name']}</dd>
        <dt>Setor</dt><dd>{c['sector']}</dd>
        <dt>Jornadas</dt><dd class="jlinks">{jl}</dd>
        <dt>Tecnologia e serviços</dt><dd>{tech_side}</dd>
        {pressh}
      </dl>
      <a href="{H}#diagnostico" class="btn btn-k">Proteger a minha empresa <span aria-hidden="true">&rarr;</span></a>
    </aside>
    <div class="cmain">
      {blk('01','Contexto','O ponto de partida',c['contexto'],as_list=False)}
      {blk('02','Desafio','O que estava em jogo',c['desafio'])}
      {blk('03','Solução','O que a Introduce fez',c['fez'])}
      {qh}
      {blk('04','Resultado','O que mudou',c['resultado'],'res')}
      {q2h}
    </div>
  </div>
</section>

<section class="sec dark techb" style="padding-block:clamp(56px,7vw,88px)">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Tecnologia no case</span><h2>O que sustenta <b>esse resultado.</b></h2></div>
    <div class="chips2 rv">{chips}</div>
  </div>
</section>

<div class="endcta">
  <div class="wrap">
    <p>Sua empresa pode ser <b>a próxima história de crescimento.</b></p>
    <a href="{H}#diagnostico" class="btn btn-k">Proteger a minha empresa <span aria-hidden="true">&rarr;</span></a>
  </div>
</div>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Mais cases</span><h2>Outras histórias <b>de crescimento.</b></h2></div>
    <ul class="more rv">{more}</ul>
    <p style="margin-top:40px"><a href="{url('cases')}" class="lnk">Ver todos os cases <span aria-hidden="true">&rarr;</span></a></p>
  </div>
</section>

{FOOTER}

<script>
{JS_COMMON}
</script>
'''

def render_body(body):
    out=[];ul=[]
    def flush():
        if ul: out.append('<ul>'+''.join(f'<li>{x}</li>' for x in ul)+'</ul>'); ul.clear()
    for b in body:
        if b.startswith('LI:'): ul.append(b[3:]); continue
        flush()
        if b.startswith('H:'): out.append(f'<h2>{b[2:]}</h2>')
        elif b.startswith('Q:'): out.append(f'<p class="pq">{b[2:]}</p>')
        else: out.append(f'<p>{b}</p>')
    flush(); return '\n'.join(out)

ESC={'como-ganhar-espaco-na-mesa-do-board-em-2026':'https://economiasc.com/2026/04/08/como-ganhar-espaco-na-mesa-do-board-em-2026/',
'7-encontro-guardioes-digitais-lideranca-e-ia':'https://economiasc.com/2026/09/18/7o-encontro-guardioes-digitais-vai-debater-lideranca-e-ciberseguranca-na-era-de-transformacao-acelerada-pela-ia/',
'savar-seguranca-diferencial-competitivo':'https://economiasc.com/2026/09/01/seguranca-da-informacao-se-torna-diferencial-competitivo-e-impulsiona-maturidade-digital-do-grupo-savar/',
'guardioes-digitais-board-room-challenge':'https://economiasc.com/2026/07/13/mais-do-que-tecnologia-evento-dos-guardioes-digitais-leva-discussao-sobre-ciberseguranca-a-mesa-do-board/',
'hed-pilar-estrategico-de-ciberseguranca':'https://economiasc.com/2026/05/18/como-a-introduce-se-tornou-o-pilar-estrategico-de-ciberseguranca-do-hospital-ernesto-dornelles/',
'gestao-governanca-seguranca-resiliencia-2026':'https://economiasc.com/2026/02/05/gestao-governanca-seguranca-e-a-resiliencia-estrategica-no-ano-de-estresse-brasileiro/',
'resiliencia-organizacional-custo-de-oportunidade':'https://economiasc.com/2026/01/29/resiliencia-organizacional-o-custo-de-oportunidade-por-tras-das-interrupcoes-do-negocio/'}

from data_posts_esdras import ESC_ESDRAS
ESC.update(ESC_ESDRAS)

def post_card(p):
    d=fdate(p['date'])
    return f'<li><a class="pc" href="{post_url(p["slug"])}">{visual(p["cover"])}<div class="meta"><b>{CATN[p["cat"]]}</b><span>{d}</span></div><h3>{p["title"]}</h3><span class="src">Ler artigo &rarr;</span></a></li>'

def post_page(p):
    css=BASE_CSS+LIST_CSS+BLOG_CSS+DETAIL_CSS+NAV_CSS
    words=sum(len(re.sub('<[^>]+>','',b).split()) for b in p['body']); mins=max(2,math.ceil(words/200))
    who=f'<b>{p["author"]}</b><span>{p["role"]}</span>' if p['role'] else '<b>Introduce</b><span>Segurança é a base de tudo.</span>'
    src=ESC.get(p['slug'])
    srch=f'<p class="src">Publicado originalmente na <a href="{src}" target="_blank" rel="noopener">Economia SC</a>.</p>' if src else ''
    casebox=''
    if p.get('case'):
        c=next(x for x in CASES if x['slug']==p['case'])
        casebox=f'<a class="acase" href="{case_url(c["slug"])}">{logo_chip(c)}<span><span class="mono">Case completo</span><b>{c["h1"]}</b></span><span class="lnk" style="color:var(--green)">Ver o case <span aria-hidden="true">&rarr;</span></span></a>'
    body=render_body(p['body'])
    # insere o box do case depois do 4º parágrafo
    if casebox:
        parts=body.split('\n'); k=min(4,len(parts)); body='\n'.join(parts[:k]+[casebox]+parts[k:])
    rel=[x for x in ALLPOSTS if x['slug']!=p['slug']]
    rel.sort(key=lambda x:(x['cat']!=p['cat'],ALLPOSTS.index(x)))
    relh=''.join(post_card(x) for x in rel[:3])
    if p['cat']=='eventos':
        cta=('Faça parte da comunidade com mais de 1.500 especialistas, <b>linha de frente na cibersegurança brasileira.</b>','https://guardioesdigitais.com.br/','Conhecer os Guardiões Digitais',' target="_blank" rel="noopener"','&#8599;')
    else:
        cta=('Leve essa conversa para a sua empresa. <b>Fale com um especialista.</b>',H+'#diagnostico','Fazer meu diagnóstico','','&rarr;')
    return f'''{HEAD.format(title=f"{re.sub('<[^>]+>','',p['title'])} · Blog Introduce",desc=p['excerpt'])}<style>{css}</style>

{header('blog', H+'#diagnostico')}
<nav class="crumb mono" aria-label="Você está em"><div class="wrap"><a href="{H}">Início</a><span>/</span><a href="{url('blog')}">Blog</a><span>/</span><b>{CATN[p['cat']]}</b></div></nav>

<article>
<div class="ah">
  <div class="wrap">
    <div class="meta"><b>{CATN[p['cat']]}</b><span>{fdate(p['date'])}</span><span>{mins} min de leitura</span></div>
    <h1>{p['title']}</h1>
    <p class="ex">{p['excerpt']}</p>
    <div class="by"><span class="av"><img src="media/logos/introduce-in-green.svg" alt=""></span><span>{who}</span></div>
  </div>
  <div class="wrap acover">{visual(p['cover'])}</div>
</div>

<section class="sec" style="padding-top:clamp(48px,6vw,80px)">
  <div class="wrap abody">
    <aside class="ashare" aria-label="Compartilhar">
      <span class="mono">Compartilhar</span>
      <a href="https://www.linkedin.com/sharing/share-offsite/?url={post_url(p['slug'])}" target="_blank" rel="noopener">LinkedIn <span aria-hidden="true">&#8599;</span></a>
      <a href="https://wa.me/?text={post_url(p['slug'])}" target="_blank" rel="noopener">WhatsApp <span aria-hidden="true">&#8599;</span></a>
      <button type="button" id="cp">Copiar link</button>
    </aside>
    <div class="art">
{body}
{srch}
    </div>
  </div>
</section>
</article>

<div class="endcta">
  <div class="wrap">
    <p>{cta[0]}</p>
    <a href="{cta[1]}"{cta[3]} class="btn btn-k">{cta[2]} <span aria-hidden="true">{cta[4]}</span></a>
  </div>
</div>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Continue lendo</span><h2>Mais <b>do blog.</b></h2></div>
    <ul class="pgrid2 rv">{relh}</ul>
  </div>
</section>

{FOOTER}

<script>
{JS_COMMON}
(function(){{var b=document.getElementById('cp');b.addEventListener('click',function(){{var u='{post_url(p['slug'])}';function ok(){{b.textContent='Link copiado'}}if(navigator.clipboard)navigator.clipboard.writeText(u).then(ok,ok);else ok()}})}})();
</script>
'''


# ---------- índices ----------
from gen_cases import QUOTES, PRESS, FILTER_JS
import gen_blog

def case_card(c):
    inner=f'<img src="media/logos/clientes/{c["logo"]}" alt="{c["name"]}" loading="lazy">' if c['logo'] else f'<span class="wm">{c["name"]}</span>'
    vid='<span class="vbadge">'+PLAY+'Vídeo</span>' if c['media'][0] in ('video','yt') else ''
    if c['media'][0]=='video': src='media/'+c['media'][2]
    elif c['media'][0]=='yt': src=f'https://i.ytimg.com/vi/{c["media"][1]}/maxresdefault.jpg'
    else: src=None
    thumb=f'<div class="mc-l mc-v"><img src="{src}" alt="" loading="lazy" class="th">{vid}<span class="lg2">{inner}</span></div>' if src else f'<div class="mc-l">{inner}{vid}</div>'
    from data_sol import CASESEG
    seg=CASESEG.get(c['slug'],'')
    return f'<li data-f="{" ".join(c["j"])} {seg}"><a class="mc" href="{case_url(c["slug"])}" style="--c:{jcol(c)}">{thumb}<div class="mc-b"><div class="cc-top" style="display:flex;justify-content:space-between;align-items:center;gap:8px"><span class="mono">{c["sector"]}</span>{jdots(c["j"])}</div><h3>{c["h1"]}</h3><p style="font-size:15px;color:var(--ink-2)">{c["lede"]}</p><span class="lnk">Ver o case <span aria-hidden="true">&rarr;</span></span></div></a></li>'

IDX_CSS='''
.mc{position:relative}
.mc-l{position:relative}
.mc-v{height:auto!important;aspect-ratio:16/9;padding:0!important;overflow:hidden;background:#000}
.mc-v img.th{position:absolute;inset:0;width:100%;height:100%;max-width:none!important;max-height:none!important;object-fit:cover;transition:transform .8s cubic-bezier(.2,.7,.3,1)}
.mc:hover .mc-v img.th{transform:scale(1.04)}
.mc-v .lg2{position:absolute;left:14px;top:14px;background:#fff;padding:6px 10px;display:inline-flex;align-items:center;height:36px}
.mc-v .lg2 img{max-height:22px;max-width:110px;width:auto}
.mc-v .lg2 .wm{font-size:14px;font-weight:700}
.vbadge{position:absolute;right:12px;bottom:12px;display:inline-flex;align-items:center;gap:6px;background:var(--white);color:var(--ink);font-size:12px;font-weight:600;padding:6px 10px}
.vbadge svg{width:12px;height:12px}
.mc-l:not(.mc-v) .vbadge{background:var(--ink);color:var(--white)}
.idx{list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
@media (max-width:900px){.idx{grid-template-columns:1fr 1fr}}
@media (max-width:560px){.idx{grid-template-columns:1fr}}
'''

def cases_index():
    css=BASE_CSS+LIST_CSS+DETAIL_CSS+IDX_CSS+NAV_CSS
    allj=[x for c in CASES for x in c['j']]
    chips='<button class="chip" data-k="all" aria-pressed="true">Todas<span class="chip-n">'+str(len(CASES))+'</span></button>'
    for k in ORDER:
        n=J[k][1]
        chips+=f'<button class="chip" data-k="{n}" aria-pressed="false" style="--c:{J[k][2]}"><i></i>{J[k][0]}<span class="chip-n">{allj.count(n)}</span></button>'
    from data_sol import SEG, CASESEG
    segv=list(CASESEG.values())
    chips2=''.join(f'<button class="chip" data-k="{g["slug"]}" aria-pressed="false" style="--c:{g["col"]}"><i></i>{g["name"]}<span class="chip-n">{segv.count(g["slug"])}</span></button>' for g in SEG)
    cards=''.join(case_card(c) for c in CASES)
    sv=CASES[0]
    PROLAR=('Escolhemos a Introduce pela metodologia em que os trabalhos são desenvolvidos, onde fica claro o que cada um na relação precisa fazer para termos êxito nos negócios. Gera valor ao negócio a partir do momento em que nos orienta, cuida, e educa sobre boas práticas de tecnologia da informação, tecnologia de negócio e dando suporte para a tomada de decisão e o melhor caminho para o futuro tecnológico da organização.','Taylor Coelho Daniel','Diretor de Operações, Prolar')
    qs=''.join(f'<li><q>{a}</q><cite><b>{b}</b><span>{c}</span></cite></li>' for a,b,c in QUOTES[:2]+[ (lambda c:(c['quote'][0],c['quote'][1],c['quote'][2]))(next(x for x in CASES if x['slug']=='hospital-ernesto-dornelles')),PROLAR])
    press=''.join(f'<li><a href="{u}" target="_blank" rel="noopener"><span class="mono">{s}</span><h3>{t}</h3><small>{d} &#8599;</small></a></li>' for s,t,d,u in PRESS if s=='Baguete')
    press+=''.join(f'<li><a href="{post_url(p["slug"])}"><span class="mono">Blog</span><h3>{p["title"]}</h3><small>{fdate(p["date"]) or "Novo"} &rarr;</small></a></li>' for p in ALLPOSTS if p['cat']=='cases')
    return f'''{HEAD.format(title="Cases · Introduce",desc="Histórias de crescimento de clientes da Introduce em cibersegurança: SOC, GRC, LGPD, Escudo Digital e mais.")}<style>{css}</style>

{header('cases', H+'#diagnostico')}

<section class="lh">
  <div class="wrap">
    <span class="mono eb">Cases · Histórias de crescimento</span>
    <h1>Segurança que virou <b>resultado de negócio.</b></h1>
    <p class="lede">Quem lidera tecnologia e segurança conta como foi. Filtre pela jornada que mais se parece com o seu momento ou pelo seu segmento.</p>
    <div class="lh-kpis">
      <div><div class="v"><sup>+</sup>300</div><span class="mono">clientes</span></div>
      <div><div class="v"><sup>+</sup>20 mil</div><span class="mono">dispositivos protegidos</span></div>
      <div><div class="v"><sup>+</sup>3 mil</div><span class="mono">ameaças neutralizadas</span></div>
      <div><div class="v"><sup>+</sup>70</div><span class="mono">projetos de LGPD</span></div>
    </div>
  </div>
</section>

<section class="sec" style="padding-top:clamp(56px,7vw,96px)">
  <div class="wrap">
    <article class="feat rv" data-f="{" ".join(sv["j"])}">
      <div class="st-media" data-src="media/case-savar.mp4"><img src="media/v2-savar.jpg" alt="Gustavo Filomena, gerente de TI do Grupo Savar, em entrevista"><button class="st-play" aria-label="Assistir à história do Grupo Savar">{PLAY}<span class="mono">7:33</span></button></div>
      <div class="feat-b">
        <div class="cc-top" style="display:flex;justify-content:space-between;align-items:center"><span class="mono">Case em destaque · Grupo Savar</span>{jdots(sv['j'])}</div>
        <h2>{sv['h1']}</h2>
        <p>{sv['lede']}</p>
        <ul class="facts">{''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in sv['facts'])}</ul>
        <p style="margin-top:24px"><a href="{case_url(sv['slug'])}" class="btn btn-k">Ver o case completo <span aria-hidden="true">&rarr;</span></a></p>
      </div>
    </article>
    <div class="chips rv" role="group" aria-label="Filtrar cases por jornada" style="margin-bottom:12px"><span class="mono" style="align-self:center;margin-right:8px;color:var(--ink-3)">Jornada</span>{chips}</div>
    <div class="chips rv" role="group" aria-label="Filtrar cases por segmento"><span class="mono" style="align-self:center;margin-right:8px;color:var(--ink-3)">Segmento</span>{chips2}</div>
    <ul class="idx rv" aria-label="Cases">{cards}</ul>
    <p class="empty" id="empty" hidden>Ainda não publicamos um case com este filtro.</p>
  </div>
</section>

<section class="sec" style="background:var(--white)">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Depoimentos</span><h2>Em uma frase, <b>do lado do cliente.</b></h2></div>
    <ul class="qs rv">{qs}</ul>
  </div>
</section>


<div class="endcta">
  <div class="wrap">
    <p>A próxima história de crescimento <b>pode ser a sua.</b></p>
    <a href="{H}#diagnostico" class="btn btn-k">Proteger a minha empresa <span aria-hidden="true">&rarr;</span></a>
  </div>
</div>

{FOOTER}

<script>
{JS_COMMON}
{FILTER_JS}
</script>
'''

def blog_index():
    css=BASE_CSS+LIST_CSS+BLOG_CSS+DETAIL_CSS+NAV_CSS
    feat=next(p for p in ALLPOSTS if p['slug']=='como-ganhar-espaco-na-mesa-do-board-em-2026')
    items=[('int',p) for p in ALLPOSTS if p is not feat]
    extra=[e for e in gen_blog.POSTS if e[0] in ('imprensa','video')]
    cats=[p['cat'] for _,p in items]+[e[0] for e in extra]+[feat['cat']]
    import gen_material
    mats=gen_material.MATS
    cats+=['materiais']*len(mats)
    CATS=[('all','Todos'),('materiais','Materiais'),('artigos','Artigos'),('cases','Cases'),('eventos','Eventos'),('imprensa','Imprensa'),('video','Podcast e vídeo')]
    chips=''.join(f'<button class="chip" data-k="{k}" aria-pressed="{"true" if k=="all" else "false"}">{n}'+(f'<span class="chip-n">{cats.count(k)}</span>' if k!='all' else '')+'</button>' for k,n in CATS)
    cards=''
    for m in mats:
        v=('tile',m['kind']+'<br>gratuito','#9EFF00','#1E1E1E','Material') if m['fields']=='canvas' else ('tile','E-book<br>gratuito','#1E1E1E','#9EFF00','Material')
        cards+=f'<li data-f="materiais"><a class="pc" href="{post_url(m["slug"])}">{visual(v)}<div class="meta"><b>Material gratuito</b><span>{m["kind"]}</span></div><h3>{m["title"]}</h3><p>{m["excerpt"]}</p><span class="src">Baixar grátis &rarr;</span></a></li>'
    for _,p in items:
        d=fdate(p['date']) or 'Novo'
        cards+=f'<li data-f="{p["cat"]}"><a class="pc" href="{post_url(p["slug"])}">{visual(p["cover"])}<div class="meta"><b>{CATN[p["cat"]]}</b><span>{d}</span></div><h3>{p["title"]}</h3><p>{p["excerpt"]}</p><span class="src">Ler artigo &rarr;</span></a></li>'
    for cat,d,t,ex,u,src,v in extra:
        ext='cooltivo' not in u; tgt=' target="_blank" rel="noopener"' if ext else ''
        cards+=f'<li data-f="{cat}"><a class="pc" href="{u}"{tgt}>{visual(v)}<div class="meta"><b>{dict(CATS)[cat]}</b>{"<span>"+d+"</span>" if d else ""}</div><h3>{t}</h3><p>{ex}</p><span class="src">{src} {"&#8599;" if ext else "&rarr;"}</span></a></li>'
    return f'''{HEAD.format(title="Blog · Introduce",desc="Artigos, cases, eventos e vídeos da Introduce sobre cibersegurança, governança e o caminho do front ao board.")}<style>{css}</style>

{header('blog', H+'#diagnostico')}

<section class="lh">
  <div class="wrap">
    <span class="mono eb">Blog · Perspectivas</span>
    <h1>Cibersegurança na <b>língua do negócio.</b></h1>
    <p class="lede">Artigos, cases, eventos e vídeos para quem leva a segurança da operação ao conselho.</p>
  </div>
</section>

<section class="sec" style="padding-top:clamp(56px,7vw,96px)">
  <div class="wrap">
    <a class="bf rv" href="{post_url(feat['slug'])}" data-f="{feat['cat']}">
      <div class="bf-img"><img src="media/time-palco.jpg" alt="Palestra no 6º Encontro dos Guardiões Digitais" style="object-position:50% 40%"></div>
      <div class="bf-b">
        <div class="meta"><b>Em destaque · Artigo</b><span>{fdate(feat['date'])}</span></div>
        <h2>{feat['title']}</h2>
        <p>{feat['excerpt']}</p>
        <p class="meta" style="margin-top:14px"><span>Por {feat['author']}</span></p>
        <span class="lnk">Ler artigo <span aria-hidden="true">&rarr;</span></span>
      </div>
    </a>
    <div class="chips rv" role="group" aria-label="Filtrar conteúdos por tipo">{chips}</div>
    <ul class="pgrid2 rv">{cards}</ul>
    <p class="empty" id="empty" hidden>Nenhum conteúdo nesta categoria por enquanto.</p>
  </div>
</section>

<section class="sec nl">
  <div class="wrap">
    <div class="nl-l rv">
      <span class="mono">Newsletter</span>
      <h2>O que importa em cyber, <b>uma vez por mês.</b></h2>
      <p>Tendências, dados e histórias da linha de frente, escritos para quem decide.</p>
    </div>
    <form class="rv" id="nlf" novalidate>
      <label for="nl-email">E-mail corporativo<input id="nl-email" type="email" autocomplete="email" placeholder="maria@empresa.com.br"></label>
      <button type="submit" class="btn btn-g">Quero receber <span aria-hidden="true">&rarr;</span></button>
      <p class="note" id="nlnote">Sem spam. Cancele quando quiser.</p>
    </form>
  </div>
</section>

<div class="endcta">
  <div class="wrap">
    <p>Faça parte da comunidade com mais de 1.500 especialistas, <b>linha de frente na cibersegurança brasileira.</b></p>
    <a href="https://guardioesdigitais.com.br/" target="_blank" rel="noopener" class="btn btn-k">Conhecer os Guardiões Digitais <span aria-hidden="true">&#8599;</span></a>
  </div>
</div>

{FOOTER}

<script>
{JS_COMMON}
{FILTER_JS}
(function(){{var f=document.getElementById('nlf'),i=document.getElementById('nl-email'),n=document.getElementById('nlnote');f.addEventListener('submit',function(e){{e.preventDefault();if(!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(i.value.trim())){{i.setAttribute('aria-invalid','true');n.textContent='Digite um e-mail válido.';return}}n.textContent='Inscrição recebida. Protótipo: nenhum dado foi enviado.';n.className='note ok2'}})}})();
</script>
'''
