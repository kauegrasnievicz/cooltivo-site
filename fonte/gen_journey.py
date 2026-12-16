from gen_common import *

HOVER_CSS='''
/* hover de cor nas etapas e nas outras jornadas */
.steps{grid-template-columns:repeat(var(--n,4),minmax(0,1fr))}
.step,.step+.step{padding:28px 22px 30px;transition:background .35s cubic-bezier(.2,.7,.3,1),color .35s}
.step .n,.step p,.step .take .mono,.step .take span:last-child,.step .take{transition:color .35s,border-color .35s,opacity .35s}
.step:hover{background:var(--j);color:var(--j-on)}
.step:hover .n,.step:hover p,.step:hover .take .mono,.step:hover .take span:last-child{color:inherit}
.step:hover p,.step:hover .take .mono{opacity:.82}
.step:hover .take{border-top-color:currentColor}
.oj a{transition:background .3s,color .3s}
.oj a .mono,.oj a p{transition:color .3s}
.oj a:hover{background:var(--cf);color:var(--co)}
.oj a:hover .mono,.oj a:hover p{color:inherit}
.oj a:hover p{opacity:.85}
.dl-g{transition:border-color .3s}
.dl-g:hover{border-top-color:var(--j-lt)}
.st-media.photo img{transition:none}
.cs-b p.body{margin-top:18px;color:var(--ink-2);font-size:16px}
.cs-b .eb2{color:var(--j-ink)}
.cs2-b h4{font-size:22px;font-weight:400;letter-spacing:-.02em;line-height:1.3;margin-top:10px}
.cs2-b p{margin-top:10px;color:var(--ink-2);font-size:15px}
@media (max-width:900px){
  .steps{grid-template-columns:1fr 1fr}
  .step{border-right:1px solid var(--rule)}
  .step:nth-child(2n){border-right:0}
}
@media (max-width:560px){
  .steps{grid-template-columns:1fr}
  .step,.step+.step{border-right:0;padding:24px 16px 26px}
}
@media (hover:none){.step:hover{background:none;color:inherit}.step:hover .n{color:var(--j-ink)}}
'''

def step_html(i,s):
    t,p,leva=s
    return f'<li class="step"><span class="n">ETAPA {i:02d}</span><h3>{t}</h3><p>{p}</p><div class="take"><span class="mono">Você leva</span><span>{leva}</span></div></li>'

def group_html(g):
    lab,h,items=g
    lis=''.join(f'<li>{a}<small>{b}</small></li>' if b else f'<li>{a}</li>' for a,b in items)
    return f'<div class="dl-g"><span class="mono">{lab}</span><h3>{h}</h3><ul>{lis}</ul></div>'

INCLUI=('Toda jornada inclui','Quem conduz com você',[('Gerente de projeto',''),('Customer Success',''),('Gestão de mudanças','GMUD'),('Time especializado','')])

def media(m, big=True):
    if m['type']=='video':
        return f'''<div class="st-media" data-src="media/{m['src']}">
        <img src="media/{m['img']}" alt="{m['alt']}" loading="lazy">
        <button class="st-play" aria-label="{m['aria']}">{PLAY}<span class="mono">{m['dur']}</span></button>
      </div>'''
    pos=m.get('pos','50% 50%')
    return f'''<div class="st-media photo"><img src="media/{m['img']}" alt="{m['alt']}" loading="lazy" style="object-position:{pos}"></div>'''

def proof(d):
    f=d['feat']; s=d['sec']
    who=f'<p class="st-who"><strong>{f["who"]}</strong><span>{f["role"]}</span></p>' if f.get('who') else ''
    bq=f'<blockquote>{f["quote"]}</blockquote>' if f.get('quote') else ''
    body=f'<p class="body">{f["body"]}</p>' if f.get('body') else ''
    lst=''.join(f'<li><span class="mono">{a}</span>{b}</li>' for a,b in f['list'])
    swho=f'<p class="st-who"><strong>{s["who"]}</strong><span>{s["role"]}</span></p>' if s.get('who') else ''
    sq=f'<blockquote>{s["quote"]}</blockquote>' if s.get('quote') else ''
    sh=f'<h4>{s["h"]}</h4>' if s.get('h') else ''
    sp=f'<p>{s["p"]}</p>' if s.get('p') else ''
    return f'''<section class="sec" id="historias" style="background:var(--white)">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Prova social</span><h2>{d['proof_h2']}</h2></div>
    <article class="cs rv">
      {media(f)}
      <div class="cs-b">
        <span class="mono">{f['label']}</span>
        <h3>{f['h3']}</h3>
        {bq}{body}{who}
        <ul>{lst}</ul>
        {('<p style="margin-top:22px"><a class="lnk" href="'+H+'cases/'+f['case']+'/">Ver o case completo <span aria-hidden="true">&rarr;</span></a></p>') if f.get('case') else ''}
      </div>
    </article>
    <article class="cs2 rv">
      {media(s)}
      <div class="cs2-b">
        <span class="mono">{s['label']}</span>
        {sh}{sq}{sp}{swho}
        {('<p style="margin-top:16px"><a class="lnk" href="'+H+'cases/'+s['case']+'/">Ver o case <span aria-hidden="true">&rarr;</span></a></p>') if s.get('case') else ''}
      </div>
    </article>
  </div>
</section>'''

def content(d):
    st=d['stat']
    items=''
    for it in d['items']:
        thumb=f'<img src="media/{it["img"]}" alt="{it["alt"]}" loading="lazy">' if it.get('img') else f'<span class="ph" aria-hidden="true">{MIC if it["icon"]=="mic" else PLAY}</span>'
        ext=it['href'].startswith('http') and 'cooltivo' not in it['href']
        tgt=' target="_blank" rel="noopener"' if ext else ''
        arrow='&#8599;' if ext else '&rarr;'
        items+=f'<a class="ct-item" href="{it["href"]}"{tgt}>{thumb}<div><span class="mono">{it["label"]}</span><h3>{it["title"]}</h3><span class="lnk">{it["lnk"]} <span aria-hidden="true">{arrow}</span></span></div></a>'
    return f'''<section class="sec">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Conteúdo</span><h2>{d['content_h2']}</h2></div>
    <div class="ct">
      <div class="ct-stat rv">
        <div><span class="mono">{st['label']}</span><div class="v">{st['v']}</div><p>{st['p']}</p></div>
        <small>Fonte: Sygnia, CISO Survey 2026 · 600 decisores de segurança</small>
      </div>
      <div class="ct-list rv">{items}</div>
    </div>
  </div>
</section>'''

def others(k):
    cards=''
    for o in ORDER:
        if o==k: continue
        n,num,j,lt,ink,on,desc=J[o]
        cards+=f'<li><a href="{url(o)}" style="--c:{lt};--cf:{j};--co:{on}"><span class="mono">Jornada {num}</span><h3>{n}</h3><p>{desc}</p><span class="lnk">Conhecer <span aria-hidden="true">&rarr;</span></span></a></li>'
    return cards

import conv
JCONV={'escudo':('infra',['fw','rmm','backup','iam'],'Proteção da infraestrutura','Proteja a infraestrutura <b>com quem sustenta 24×7.</b>'),
 'guardioes':('phish',['cybersim','aware'],'Risco humano','Meça o risco humano <b>com uma campanha de phishing.</b>'),
 'pilares':('iso',['matur','lgpd','pentest'],'ISO 27001 e LGPD','Prepare a empresa <b>para a ISO 27001.</b>'),
 'acao':('soc',['vuln','leak','pentest'],'SOC e monitoramento','Coloque o seu ambiente <b>sob monitoramento 24×7.</b>'),
 'corp':('vciso',['audit','ia','dpo','pcn'],'vCISO e GRC','Tenha um CISO <b>na mesa de decisão.</b>')}
def _mq(q):
    return f'''<figure class="mq rv"><img src="media/time/dir-mauricio.jpg" alt="Maurício Gimenes" width="240" height="240"><div><blockquote>{q}</blockquote><figcaption><b>Maurício Gimenes</b>CSO da Introduce</figcaption></div></figure>'''
MQ={'escudo':_mq('O desafio dos negócios é orquestrar todas as tecnologias do seu ambiente para assegurar, de verdade, o negócio. Aqui ajudamos a adotar, conectar e extrair o melhor das tecnologias para a segurança do negócio.'),
 'guardioes':_mq('9 a cada 10 profissionais de TI respondem que o elo mais fraco na segurança da informação são as pessoas. Treinar, capacitar e aculturar é um desafio diário e requer estratégia e plano.')}

def page(k,d):
    n,num,j,lt,ink,on,desc=J[k]
    css=BASE_CSS+JCSS+HOVER_CSS+NAV_CSS+f':root{{--j:{j};--j-lt:{lt};--j-ink:{ink};--j-on:{on}}}\n.crumb b{{color:var(--j-lt)}}\n.band2{{color:{on}}}\n.band2 .btn-k{{background:{"#1E1E1E" if on!="#1E1E1E" else "#1E1E1E"}}}'
    m=MANDALA.replace(f'class="seg" id="seg-{k}"',f'class="seg on" id="seg-{k}"').replace('role="tablist"','role="img"').replace('aria-label="Jornadas da Introduce"',f'aria-label="Mandala das jornadas da Introduce, com a jornada {num} {n} em destaque"')
    m=re.sub(r' role="tab" tabindex="0" aria-controls="front-panel"','',m)
    tags=''.join(f'<span>{t}</span>' for t in d['tags'])
    pains=''.join(f'<li>{p}</li>' for p in d['pains'])
    steps=''.join(step_html(i+1,s) for i,s in enumerate(d['steps']))
    groups=''.join(group_html(g) for g in d['groups']+[INCLUI])
    comp=''.join(f'<b>{c}</b>' for c in d['comp'][1])
    why=''.join(f'<div class="why-c rv"><span class="mono">{a}</span><h3>{b}</h3>{c}</div>' for a,b,c in d['why'])
    nums=''.join(f'<div><div class="v"><sup>+</sup>{a}</div><span class="mono">{b}</span></div>' for a,b in d['nums'])
    faq=''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in d['faq'])
    JC=JCONV[k]
    asks=''.join(f'<a {conv.attrs(x)} class="cv-ask">{conv.CV[x][0]} <span aria-hidden="true">&rarr;</span></a>' for x in [JC[0]]+JC[1])
    mq=MQ.get(k,'')
    body=f'''{HEAD.format(title=f"{n} · Introduce",desc=d['meta'])}<style>{css}</style>

{header()}
<nav class="crumb mono" aria-label="Você está em"><div class="wrap"><a href="{H}">Início</a><span>/</span><a href="{H}#jornadas">Jornadas</a><span>/</span><b>{num} {n}</b></div></nav>

<section class="jh">
  <div class="wrap">
    <div class="jh-l">
      <span class="mono eb">Jornada {num} · {n} · {d['eb']}</span>
      <h1>{d['h1']}</h1>
      <p class="lede">{d['lede']}</p>
      <div class="acts">
        <a href="#diagnostico" class="btn btn-g">{d['cta']} <span aria-hidden="true">&rarr;</span></a>
        <a href="#caminho" class="btn btn-o">Ver como funciona</a>
      </div>
      <p class="who">{d['who']}</p>
      <div class="tags" aria-label="Destaques da jornada">{tags}</div>
    </div>
    <div class="jh-r">{m}</div>
  </div>
</section>

<section class="sec">
  <div class="wrap pains">
    <div class="pains-l rv">
      <span class="mono">A dor</span>
      <h2>{d['pain_h2']}</h2>
      <p>Se alguma dessas cenas é sua, esta jornada foi desenhada para você.</p>
    </div>
    <ul class="rv">{pains}</ul>
  </div>
</section>

<section class="sec" id="caminho" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">O caminho</span><h2>{d['path_h2']}</h2></div>
    <ol class="steps rv" style="--n:{len(d['steps'])}">{steps}</ol>
  </div>
</section>

<section class="sec dark" id="entregas">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">As entregas</span><h2>O que entra <b>na jornada.</b></h2></div>
    <div class="dl rv">{groups}</div>
    <p class="comp rv"><span class="mono">{d['comp'][0]}</span>{comp}</p>
    <div class="cv-asks rv"><span class="mono">Peça agora</span>{asks}</div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">O diferencial</span><h2>Por que <b>a Introduce.</b></h2></div>
    <div class="why">{why}
      <div class="why-nums rv">{nums}</div>
    </div>
    {mq}
  </div>
</section>

{proof(d)}

<div class="band2">
  <div class="wrap">
    <p>{d['band']}</p>
    <a href="#diagnostico" class="btn btn-k">{d['cta']} <span aria-hidden="true">&rarr;</span></a>
  </div>
</div>

{content(d)}

<section class="sec" style="padding-top:0">
  <div class="wrap faq">
    <div class="faq-l rv"><span class="mono">Perguntas frequentes</span><h2>Antes de <b>começar.</b></h2></div>
    <dl class="rv">{faq}</dl>
  </div>
</section>

<section class="sec dark" style="padding-block:clamp(64px,8vw,104px)">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Outras jornadas</span><h2>{d['others_h2']}</h2></div>
    <ul class="oj rv">{others(k)}</ul>
  </div>
</section>

{conv.section(JC[0],JC[2],JC[3])}

{POPUP}

{FOOTER}

<script>
{JS_COMMON}
(function(){{var m=document.querySelector('.jh-r');m.classList.add('mandala');if(RM){{m.classList.add('drawn');return}}setTimeout(function(){{m.classList.add('drawn')}},250)}})();
{JS_POPUP % 'entregas'}
{JS_FORM}
</script>
'''
    return body
