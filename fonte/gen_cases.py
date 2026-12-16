from gen_common import *

JC={k:(J[k][1],J[k][0],J[k][2],J[k][3]) for k in ORDER}  # num, name, strong, light
NUM2K={J[k][1]:k for k in ORDER}

LIST_CSS='''
/* ===== listagens (cases e blog) ===== */
.lh{background:var(--dark-3);color:var(--white)}
.lh .wrap{padding-block:clamp(64px,9vw,120px) clamp(48px,6vw,80px);display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:end}
.lh .eb{grid-column:1/-1;color:var(--green)}
.lh h1{grid-column:1/9;font-size:clamp(2.6rem,6vw,5.2rem);max-width:14ch}
.lh h1 b{color:var(--green)}
.lh .lede{grid-column:9/13;font-size:18px;color:rgba(255,255,255,.82)}
.lh-kpis{grid-column:1/-1;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid var(--rule-d);margin-top:40px}
.lh-kpis div{padding:24px 20px 4px 0;border-right:1px solid var(--rule-d)}
.lh-kpis div+div{padding-left:20px}
.lh-kpis div:last-child{border-right:0}
.lh-kpis .v{font-size:clamp(1.8rem,3vw,2.6rem);letter-spacing:-.04em;line-height:1;font-weight:300}
.lh-kpis .v sup{font-size:.45em;vertical-align:.95em;color:var(--green)}
.lh-kpis .mono{display:block;margin-top:10px;color:rgba(255,255,255,.55)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:40px}
.chip{border:1px solid var(--rule);background:transparent;color:var(--ink);padding:0 16px;min-height:40px;border-radius:999px;font-size:14px;font-weight:500;display:inline-flex;align-items:center;gap:8px;transition:background .2s,color .2s,border-color .2s}
.chip i{width:8px;height:8px;border-radius:50%;background:var(--c,var(--ink));display:inline-block}
.chip:hover{border-color:var(--ink)}
.chip[aria-pressed="true"]{background:var(--ink);color:var(--white);border-color:var(--ink)}
.chip[aria-pressed="true"] i{background:var(--c,var(--green))}
.chip-n{font-family:var(--mono);font-size:11px;opacity:.6}
.empty{padding:40px 0;color:var(--ink-3)}
/* destaque */
.feat{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:center;padding-bottom:64px;margin-bottom:64px;border-bottom:1px solid var(--rule)}
.feat .st-media{grid-column:1/8}
.feat-b{grid-column:8/13}
.feat-b .mono{color:var(--green-ink)}
.feat-b h2{font-size:clamp(1.8rem,3vw,2.6rem);margin-top:14px}
.feat-b p{margin-top:16px;color:var(--ink-2)}
.feat-b blockquote{margin-top:20px;padding-left:16px;border-left:3px solid var(--green);font-size:18px;line-height:1.45}
.facts{list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));margin-top:22px;border-top:1px solid var(--rule)}
.facts li{padding:14px 12px 0 0}
.facts b{display:block;font-size:24px;font-weight:300;letter-spacing:-.03em}
.facts span{font-family:var(--mono);font-size:10px;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-3)}
.links{display:flex;flex-wrap:wrap;gap:10px 22px;margin-top:22px}
.links a{font-size:14px;font-weight:600;border-bottom:1px solid currentColor;padding-bottom:2px}
.links a:hover{color:var(--green-ink)}
/* vídeos */
.vrow{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin-bottom:72px}
.vrow .st-body{padding-top:18px}
.vrow blockquote{font-size:18px;line-height:1.4;margin-top:10px}
.jdots{display:inline-flex;gap:6px;align-items:center}
.jdots i{display:inline-flex;align-items:center;justify-content:center;font-style:normal;font-family:var(--mono);font-size:10px;min-width:26px;height:20px;padding:0 6px;border-radius:999px;background:var(--c);color:var(--co)}
/* cards de case */
.cgrid{list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.cc{background:var(--white);display:flex;flex-direction:column;height:100%;border-top:3px solid var(--c);transition:transform .3s cubic-bezier(.2,.7,.3,1),box-shadow .3s}
.cc:hover{transform:translateY(-4px);box-shadow:0 18px 40px rgba(0,0,0,.08)}
.cc-logo{height:120px;display:grid;place-items:center;border-bottom:1px solid var(--rule);padding:20px}
.cc-logo img{max-height:52px;max-width:70%;width:auto;object-fit:contain}
.cc-logo .wm{font-size:26px;font-weight:700;letter-spacing:-.03em}
.cc-b{padding:22px 24px 26px;display:flex;flex-direction:column;gap:12px;flex:1}
.cc-top{display:flex;justify-content:space-between;align-items:center;gap:10px}
.cc-top .mono{color:var(--ink-3);font-size:10px}
.cc h3{font-size:21px;font-weight:600;letter-spacing:-.02em;line-height:1.2}
.cc p{font-size:15px;color:var(--ink-2)}
.cc blockquote{font-size:15px;line-height:1.5;padding-left:12px;border-left:2px solid var(--c)}
.cc blockquote cite{display:block;font-style:normal;font-size:12px;color:var(--ink-3);margin-top:6px}
.cc .tags2{font-family:var(--mono);font-size:10px;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-3)}
.cc .links{margin-top:auto;padding-top:8px}
[hidden]{display:none!important}
/* depoimentos */
.qs{list-style:none;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:2px solid var(--ink)}
.qs li{padding:26px 22px 28px 0;border-right:1px solid var(--rule)}
.qs li+li{padding-left:22px}
.qs li:last-child{border-right:0}
.qs q{display:block;font-size:17px;line-height:1.45;quotes:"“" "”"}
.qs cite{display:block;margin-top:14px;font-style:normal;font-size:13px}
.qs cite b{display:block;font-weight:600}
.qs cite span{color:var(--ink-3)}
/* imprensa */
.press{list-style:none;border-top:1px solid var(--rule-d)}
.press a{display:grid;grid-template-columns:160px minmax(0,1fr) auto;gap:20px;align-items:baseline;padding:22px 0;border-bottom:1px solid var(--rule-d);transition:padding .25s}
.press a:hover{padding-left:10px}
.press .mono{color:var(--green)}
.press h3{font-size:20px;font-weight:400;letter-spacing:-.02em;line-height:1.3}
.press small{font-family:var(--mono);font-size:11px;color:rgba(255,255,255,.5);white-space:nowrap}
/* cta final */
.endcta{background:var(--green);color:var(--dark-3)}
.endcta .wrap{display:flex;align-items:center;justify-content:space-between;gap:24px;padding-block:56px;flex-wrap:wrap}
.endcta p{font-size:clamp(1.5rem,3vw,2.4rem);font-weight:300;letter-spacing:-.03em;line-height:1.15;max-width:24ch}
.endcta p b{font-weight:600}
@media (max-width:900px){
  .lh .wrap,.feat{grid-template-columns:1fr}
  .lh .wrap>*,.feat>*{grid-column:1/-1!important}
  .lh-kpis{grid-template-columns:1fr 1fr}
  .lh-kpis div{border-bottom:1px solid var(--rule-d)}
  .lh-kpis div:nth-child(2){border-right:0}
  .lh-kpis div:nth-child(3){padding-left:0}
  .feat-b{margin-top:22px}
  .vrow,.cgrid{grid-template-columns:1fr 1fr}
  .qs{grid-template-columns:1fr 1fr}
  .qs li{border-bottom:1px solid var(--rule)}
  .qs li:nth-child(2n){border-right:0}
  .qs li:nth-child(3){padding-left:0}
  .press a{grid-template-columns:1fr;gap:6px}
}
@media (max-width:560px){
  .vrow,.cgrid,.qs{grid-template-columns:1fr}
  .qs li,.qs li+li{padding-left:0;border-right:0}
  .facts{grid-template-columns:1fr 1fr}
  .endcta .btn{width:100%}
}
'''

FILTER_JS='''
(function(){
  var chips=document.querySelectorAll('.chip'),items=document.querySelectorAll('[data-f]'),empty=document.getElementById('empty');
  chips.forEach(function(c){c.addEventListener('click',function(){
    var f=c.dataset.k;chips.forEach(function(x){x.setAttribute('aria-pressed',x===c)});
    var n=0;items.forEach(function(it){var ok=f==='all'||(' '+it.dataset.f+' ').indexOf(' '+f+' ')>-1;it.hidden=!ok;if(ok)n++});
    if(empty)empty.hidden=n>0;
  })});
  var q=new URLSearchParams(location.search).get('seg');if(q){var c=document.querySelector('.chip[data-k="'+q+'"]');if(c)c.click()}
})();
'''

def jdots(nums):
    out=''
    for n in nums:
        k=NUM2K[n]; on=J[k][5]
        out+=f'<i style="--c:{J[k][2]};--co:{on}" title="Jornada {n} · {J[k][0]}">{n}</i>'
    return f'<span class="jdots" aria-label="Jornadas {", ".join(nums)}">{out}</span>'

VIDEOS=[
 dict(src='case-caderode.mp4',img='v2-caderode.jpg',dur='1:41',brand='Caderode Móveis',j=['01'],q='Tivemos uma implementação super rápida, em poucas semanas, com o apoio técnico do time da Introduce.',who='Fábio Fortunati',role='Gerente de TI, Caderode Móveis',tags='RMM · Gestão de TI'),
 dict(src='case-clube-do-valor.mp4',img='v2-clube.jpg',dur='1:53',brand='Clube do Valor',j=['05'],q='A Introduce entrou como uma apoiadora na nossa jornada de negócio.',who='Leonardo Cardoso',role='CISO, Clube do Valor',tags='GRC · Governança de IA'),
 dict(src='case-redebrasil.mp4',img='v2-redebrasil.jpg',dur='1:08',brand='Grupo Redebrasil',j=['05'],q='É como se fosse um colega de trabalho, não um fornecedor.',who='Marcos Felipe',role='Coord. de Segurança da Informação, Grupo Redebrasil',tags='GRC · vCISO'),
]

CASES=[
 dict(name='Hospital Ernesto Dornelles',logo='hed.png',sector='Saúde',j=['04','05','02'],title='Cibersegurança como pilar da governança hospitalar.',
      text='O hospital saiu da TI reativa para uma segurança estruturada: diagnóstico e gestão de riscos, SOC/MDR 24×7, políticas, conscientização e apoio às decisões da liderança. Parceria de mais de dez anos.',
      quote=('Escolhi a Introduce por ser um forte partner do fabricante que compunham nossa estratégia de melhoria.','Amaro Neto, Coordenador de Infra'),
      tags='SOC/MDR · Governança · Conscientização',links=[('Ler na Economia SC','https://economiasc.com/2026/05/18/como-a-introduce-se-tornou-o-pilar-estrategico-de-ciberseguranca-do-hospital-ernesto-dornelles/')]),
 dict(name='Alfa Transportes',logo='alfa-transportes.png',sector='Transporte e logística',j=['01'],title='Escudo Digital para a operação não parar.',
      text='Firewalls Sophos com redundância de links e SD-WAN, monitoramento 24×7 de firewalls, endpoints, wireless e backups, preventivas semanais e resposta a incidentes. Parceria desde 2016, renovada por mais três anos.',
      tags='Escudo Digital · Sophos · SD-WAN',links=[('Ler na Economia SC','https://economiasc.com/2025/07/30/alfa-transportes-fortalece-seguranca-digital-com-parceria-estrategica-com-a-introduce/')]),
 dict(name='Lojas Edmil',logo='lojas-edmil.png',sector='Varejo',j=['03'],title='LGPD e comitê de privacidade para 73 lojas interligadas.',
      text='Com TI interna de 36 profissionais, lojas, e-commerce e marketplaces, o grupo adequou-se à LGPD, implantou políticas de SI, estruturou o comitê de SI e privacidade e o escritório de processos.',
      tags='LGPD · Políticas de SI · Continuidade',links=[('Ver o case','https://introduce.com.br/clientes/introduce-e-lojas-edmil')]),
 dict(name='Unyterra',logo='unyterra.png',sector='Máquinas agrícolas',j=['01'],title='Gestão de TI, continuidade e segurança em um só parceiro.',
      text='A relação cresceu projeto a projeto até a Introduce assumir a gestão de todos os processos de TI da empresa, com continuidade e segurança.',
      quote=('Hoje a Introduce é estratégica para a Unyterra, pois tem a gestão de todos os processos de TI das empresas.','Mauro Bellenzier, CEO'),
      tags='Gestão de TI · Continuidade · Segurança',links=[('Ler o case','https://blog.introduce.com.br/introduce-e-a-responsavel-pela-gestao-de-ti-continuidade-e-seguranca-da-unyterra/')]),
 dict(name='TESC',logo=None,sector='LGPD',j=['03'],title='LGPD é mais do que segurança.',
      text='A adequação envolveu negócio, segurança e jurídico, com a LGPD tratada como tema de pessoas, processos e tecnologia.',
      quote=('A Introduce conseguiu nos mostrar que LGPD é um encontro de pessoas, processos, tecnologia. Negócio, Segurança e Jurídico.','TESC'),
      tags='Adequação à LGPD',links=[('Assistir no YouTube','https://youtu.be/kb999vu_Yic')]),
 dict(name='Tramontina Multi',logo=None,sector='Indústria',j=['01'],title='Alta disponibilidade em ambiente crítico de TI.',
      text='Cluster de alta disponibilidade sobre os servidores virtualizados existentes e backup reestruturado, sem parar a operação durante a implantação.',
      tags='Alta disponibilidade · Backup · Continuidade',links=[('Ver o case','https://introduce.com.br/clientes/case-tramontina/')]),
 dict(name='Terra &amp; Água',logo=None,sector='Indústria',j=['01'],title='Muito além de infraestrutura e segurança.',
      text='Unidades e parque fabril interligados com firewall e Wi-Fi corporativo, datacenter redefinido, backup e gestão de TI com planejamento estratégico.',
      tags='Firewall · Backup · Gestão de TI',links=[('Ver o case','https://introduce.com.br/clientes/case-terraeagua/')]),
]

QUOTES=[
 ('A Introduce é nosso parceiro estratégico para evoluir tecnologia e processos na Casttini.','Vitor Agostini','CEO, Casttini'),
 ('Escolhemos a Introduce, pois podemos notar durante as negociações a qualidade e a dedicação dos envolvidos.','Tuane Willers','Coordenadora de TI, Cermissões'),
 ('A Introduce é nossa parceira de tecnologia para projetos de alto risco a nível de negócios.','Isaac R. Sartori Jr.','Supervisor de TI, Tramontina Multi'),
 ('Eles orquestram a TI como um todo, não apenas na infraestrutura e segurança.','Diego Bonet','Gestor de TI, Terra &amp; Água'),
]

PRESS=[
 ('Baguete','Grupo Savar estrutura SOC com Introduce','24/09/2026','https://www.baguete.com.br/noticias/grupo-savar-estrutura-soc-com-introduce'),
 ('Economia SC','Segurança da informação se torna diferencial competitivo e impulsiona maturidade digital do Grupo Savar','01/09/2026','https://economiasc.com/2026/09/01/seguranca-da-informacao-se-torna-diferencial-competitivo-e-impulsiona-maturidade-digital-do-grupo-savar/'),
 ('Economia SC','Como a Introduce se tornou o pilar estratégico de cibersegurança do Hospital Ernesto Dornelles','18/05/2026','https://economiasc.com/2026/05/18/como-a-introduce-se-tornou-o-pilar-estrategico-de-ciberseguranca-do-hospital-ernesto-dornelles/'),
 ('Economia SC','Alfa Transportes fortalece segurança digital com parceria estratégica com a Introduce','30/07/2025','https://economiasc.com/2025/07/30/alfa-transportes-fortalece-seguranca-digital-com-parceria-estrategica-com-a-introduce/'),
]

def card(c):
    k=NUM2K[c['j'][0]]
    logo=f'<img src="media/logos/clientes/{c["logo"]}" alt="{c["name"]}" loading="lazy">' if c['logo'] else f'<span class="wm">{c["name"]}</span>'
    q=f'<blockquote>{c["quote"][0]}<cite>{c["quote"][1]}</cite></blockquote>' if c.get('quote') else ''
    links=''.join(f'<a href="{u}" target="_blank" rel="noopener">{t} <span aria-hidden="true">&#8599;</span></a>' for t,u in c['links'])
    return f'''<li data-f="{' '.join(c['j'])}"><article class="cc" style="--c:{J[k][2]}">
  <div class="cc-logo">{logo}</div>
  <div class="cc-b">
    <div class="cc-top"><span class="mono">{c['sector']}</span>{jdots(c['j'])}</div>
    <h3>{c['title']}</h3>
    <p>{c['text']}</p>{q}
    <span class="tags2">{c['tags']}</span>
    <div class="links">{links}</div>
  </div></article></li>'''

def vcard(v):
    return f'''<li data-f="{' '.join(v['j'])}" style="list-style:none"><article class="st">
  <div class="st-media" data-src="media/{v['src']}"><img src="media/{v['img']}" alt="{v['who']}, {v['role']}, em entrevista" loading="lazy"><button class="st-play" aria-label="Assistir à história de {v['brand']}">{PLAY}<span class="mono">{v['dur']}</span></button></div>
  <div class="st-body"><div class="cc-top"><span class="mono st-brand">{v['brand']}</span>{jdots(v['j'])}</div><blockquote>{v['q']}</blockquote><p class="st-who"><strong>{v['who']}</strong><span>{v['role']}</span></p><p class="mono st-tags">{v['tags']}</p></div>
</article></li>'''

def page():
    css=BASE_CSS+LIST_CSS+NAV_CSS
    chips='<button class="chip" data-k="all" aria-pressed="true">Todas</button>'
    allj=[x for c in CASES+VIDEOS for x in c['j']]+['04','03']
    for k in ORDER:
        n=J[k][1]; cnt=allj.count(n)
        chips+=f'<button class="chip" data-k="{n}" aria-pressed="false" style="--c:{J[k][2]}"><i></i>{J[k][0]}<span class="chip-n">{cnt}</span></button>'
    vids=''.join(vcard(v) for v in VIDEOS)
    cards=''.join(card(c) for c in CASES)
    qs=''.join(f'<li><q>{a}</q><cite><b>{b}</b><span>{c}</span></cite></li>' for a,b,c in QUOTES)
    press=''.join(f'<li><a href="{u}" target="_blank" rel="noopener"><span class="mono">{s}</span><h3>{t}</h3><small>{d} &#8599;</small></a></li>' for s,t,d,u in PRESS)
    return f'''{HEAD.format(title="Cases · Introduce",desc="Histórias de crescimento de clientes da Introduce em cibersegurança: SOC, GRC, LGPD, Escudo Digital e mais.")}<style>{css}</style>

{header('cases', H+'#diagnostico')}

<section class="lh">
  <div class="wrap">
    <span class="mono eb">Cases · Histórias de crescimento</span>
    <h1>Segurança que virou <b>resultado de negócio.</b></h1>
    <p class="lede">Quem lidera tecnologia e segurança conta como foi. Filtre pela jornada que mais se parece com o seu momento.</p>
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
    <article class="feat rv" data-f="04 03">
      <div class="st-media" data-src="media/case-savar.mp4"><img src="media/v2-savar.jpg" alt="Gustavo Filomena, gerente de TI do Grupo Savar, em entrevista"><button class="st-play" aria-label="Assistir à história do Grupo Savar">{PLAY}<span class="mono">7:33</span></button></div>
      <div class="feat-b">
        <div class="cc-top"><span class="mono">Case em destaque · Grupo Savar</span>{jdots(['04','03'])}</div>
        <h2>SOC com MDR Sophos para <b>tirar a segurança do técnico</b> e levar à estratégia.</h2>
        <p>Um dos principais grupos de concessionárias do Sul do Brasil estruturou SOC com monitoramento e resposta 24×7. A segurança passou a sustentar as exigências de montadoras e parceiros.</p>
        <blockquote>Nós éramos muito voltados ao técnico; precisávamos evoluir o nível da segurança da informação do Grupo Savar.</blockquote>
        <p class="st-who" style="margin-top:12px"><strong>Gustavo Filomena</strong><span>Gerente de TI, Grupo Savar</span></p>
        <ul class="facts"><li><b>34</b><span>unidades</span></li><li><b>+900</b><span>colaboradores</span></li><li><b>24×7</b><span>monitoramento e resposta</span></li></ul>
        <div class="links"><a href="https://www.baguete.com.br/noticias/grupo-savar-estrutura-soc-com-introduce" target="_blank" rel="noopener">Ler no Baguete <span aria-hidden="true">&#8599;</span></a><a href="https://economiasc.com/2026/09/01/seguranca-da-informacao-se-torna-diferencial-competitivo-e-impulsiona-maturidade-digital-do-grupo-savar/" target="_blank" rel="noopener">Ler na Economia SC <span aria-hidden="true">&#8599;</span></a></div>
      </div>
    </article>

    <div class="chips rv" role="group" aria-label="Filtrar cases por jornada">{chips}</div>

    <ul class="vrow rv" aria-label="Histórias em vídeo">{vids}</ul>
    <ul class="cgrid rv" aria-label="Cases">{cards}</ul>
    <p class="empty" id="empty" hidden>Ainda não publicamos um case desta jornada aqui. <a href="#diagnostico-cta" class="lnk">Fale com um especialista</a></p>
  </div>
</section>

<section class="sec" style="background:var(--white)">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Depoimentos</span><h2>Em uma frase, <b>do lado do cliente.</b></h2></div>
    <ul class="qs rv">{qs}</ul>
  </div>
</section>

<section class="sec dark">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Na imprensa</span><h2>Cases que <b>viraram notícia.</b></h2></div>
    <ul class="press rv">{press}</ul>
  </div>
</section>

<div class="endcta" id="diagnostico-cta">
  <div class="wrap">
    <p>A próxima história de crescimento <b>pode ser a sua.</b></p>
    <a href="{H}#diagnostico" class="btn btn-k">Fazer meu diagnóstico <span aria-hidden="true">&rarr;</span></a>
  </div>
</div>

{FOOTER}

<script>
{JS_COMMON}
{FILTER_JS}
</script>
'''
