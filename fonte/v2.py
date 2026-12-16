import json,re
S='/home/claude/work/build/'
A=json.load(open(S+'assets.json'))
mandala=open(S+'mandala5.svgfrag',encoding='utf-8').read()
clients=[('media/logos/clientes/grupo-savar.png','Grupo Savar')]+[tuple(x) for x in A['clients']]
clients=clients[:24]
cl=''.join(f'<li><img src="{f}" alt="{a}" loading="lazy"></li>' for f,a in clients)
pa=''.join(f'<li><img src="{f}" alt="{a}" loading="lazy"></li>' for f,a in A['partners'])
ce=''.join(f'<li><img src="{f}" alt="{a}" loading="lazy" title="{a}"></li>' for f,a in A['certs'])
J=[
 ('escudo','01','#A8A8A8','Escudo Digital','Proteção integral para empresas em crescimento','Tecnologias de proteção implantadas e sustentadas, com NOC olhando 24×7.',['Firewall NGFW','XDR e DLP','Backup e DR','MFA e ZTNA','NOC 24×7'],'+20 mil','dispositivos protegidos'),
 ('guardioes','02','#B57AFF','Guardiões Digitais','Cultura de segurança e risco humano','Programa gamificado que transforma o time na primeira linha de defesa.',['Security Awareness','Phishing','CyberSim™','Gamificação'],'+15 mil','pessoas treinadas'),
 ('pilares','03','#00FFC8','Pilares de Segurança','Gestão em segurança da informação','Diagnóstico por frameworks e os planos que sustentam auditoria e certificação.',['ISO 27001','LGPD','NIST e CIS','PSI, PDR e PESI'],'+70','projetos de adequação à LGPD'),
 ('acao','04','#6FA3FF','Segurança em Ação','Gestão e resposta rápida a incidentes','SOC próprio, CSIRT com forense e testes que acham a brecha antes do atacante.',['SOC','MDR','CSIRT','Pentest','Threat Hunting'],'+3 mil','ameaças neutralizadas'),
 ('corp','05','#FFA54D','Segurança Corporativa Avançada','Governança do core business','vCISO e GRC para levar a segurança à mesa do conselho.',['vCISO','GRC','SGSI ISO 27001','DPOaaS','Governança de IA'],'+50','PESI entregues'),
]
tabs=''.join(f'<button class="jt" role="tab" data-front="{k}" aria-selected="{"true" if k=="escudo" else "false"}" style="--c:{c}"><span class="mono">{n}</span>{nm}</button>' for k,n,c,nm,*_ in J)
panels=''
for k,n,c,nm,sub,p,chips,num,lab in J:
    panels+=f'''<div class="jp{' on' if k=='escudo' else ''}" data-front="{k}" style="--c:{c}">
      <p class="mono jp-n">Jornada {n}</p>
      <h3>{nm}</h3>
      <p class="jp-sub">{sub}</p>
      <p class="jp-txt">{p}</p>
      <ul class="jp-list">{''.join(f'<li>{x}</li>' for x in chips)}</ul>
      <div class="jp-proof"><span class="big">{num}</span><span class="mono">{lab}</span></div>
      <a href="#diagnostico" class="lnk">Conhecer a jornada <span aria-hidden="true">&rarr;</span></a>
    </div>'''
def story(cls,brand,quote,who,role,src,poster,dur,tags):
    return f'''<article class="st {cls}">
      <div class="st-media" data-src="{src}">
        <img src="{poster}" alt="{who}, {role}, em entrevista" loading="lazy">
        <button class="st-play" aria-label="Assistir à história do {brand}"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15l13-7.5z"/></svg><span class="mono">{dur}</span></button>
      </div>
      <div class="st-body">
        <p class="mono st-brand">{brand}</p>
        <blockquote>{quote}</blockquote>
        <p class="st-who"><strong>{who}</strong><span>{role}</span></p>
        <p class="mono st-tags">{tags}</p>
      </div>
    </article>'''
stories=story('st-feat','Grupo Savar','Nós éramos muito voltados ao técnico; precisávamos evoluir o nível da segurança da informação do Grupo Savar.','Gustavo Filomena','Gerente de TI, Grupo Savar','media/case-savar.mp4','media/poster-savar.jpg','7:33','SOC · PESI · Monitoramento 24×7')
stories+='<div class="st-row">'+''.join([
 story('','Caderode','Tivemos uma implementação super rápida, em poucas semanas, com o apoio técnico do time da Introduce.','Fábio Fortunati','Gerente de TI, Caderode Móveis','media/case-caderode.mp4','media/poster-caderode.jpg','1:41','RMM · Gestão de TI'),
 story('','Clube do Valor','A Introduce entrou como uma apoiadora na nossa jornada de negócio.','Leonardo Cardoso','CISO, Clube do Valor','media/case-clube-do-valor.mp4','media/poster-clube-do-valor.jpg','1:53','GRC · Governança de IA'),
 story('','Grupo Redebrasil','É como se fosse um colega de trabalho, não um fornecedor.','Marcos Felipe','Coord. de Segurança da Informação, Grupo Redebrasil','media/case-redebrasil.mp4','media/poster-redebrasil.jpg','1:08','GRC · vCISO')])+'</div>'

html=f'''<title>Introduce · Home v2</title>
<meta name="description" content="Da operação ao conselho, ajudamos empresas a reduzir riscos, garantir continuidade e crescer com segurança por meio de tecnologia, especialistas e governança.">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Sora:wght@300;400;600;700&display=swap" rel="stylesheet">
<style>
/* Layout: editorial de consultoria. Off-white dominante, dois blocos escuros (hero e jornadas), grade de 12 colunas com filetes finos, verde só como acento. */
:root{{
  color-scheme:light;
  --ink:#1C1C1C; --ink-2:#4A4A4A; --ink-3:#6B6B6B;
  --paper:#F4F3F1; --paper-2:#EAE9EA; --white:#FFFFFF;
  --dark:#333333; --dark-2:#262626; --dark-3:#1E1E1E;
  --green:#9EFF00; --green-ink:#4E7F00;
  --rule:rgba(28,28,28,.14); --rule-d:rgba(255,255,255,.14);
  --sans:'Sora',system-ui,-apple-system,'Segoe UI',sans-serif;
  --mono:'IBM Plex Mono',ui-monospace,'SFMono-Regular',Menlo,monospace;
  --maxw:1280px;
  --gut:max(24px,env(safe-area-inset-left,0px));
  --gut-r:max(24px,env(safe-area-inset-right,0px));
}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{scroll-behavior:smooth}}
body{{font-family:var(--sans);background:var(--paper);color:var(--ink);font-size:17px;line-height:1.6;font-weight:300;-webkit-font-smoothing:antialiased;overflow-x:hidden}}
body::before{{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:200;background:var(--dark-3)}}
img{{max-width:100%;display:block}}
a{{color:inherit;text-decoration:none}}
button{{font-family:inherit;cursor:pointer}}
.wrap{{max-width:var(--maxw);margin:0 auto;padding-left:var(--gut);padding-right:var(--gut-r)}}
.mono{{font-family:var(--mono);font-weight:400;font-size:12px;letter-spacing:.06em;text-transform:uppercase}}
h1,h2,h3{{font-weight:300;letter-spacing:-.035em;line-height:1.04;text-wrap:balance}}
h1 b,h2 b,h3 b{{font-weight:600}}
h2{{font-size:clamp(2rem,4.2vw,3.6rem)}}
.sec{{padding-block:clamp(72px,10vw,140px)}}
.sec-head{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:end;padding-bottom:40px;margin-bottom:56px;border-bottom:1px solid var(--rule)}}
.sec-head .mono{{grid-column:1/4;color:var(--ink-3);align-self:start;padding-top:12px}}
.sec-head h2{{grid-column:4/11}}
.dark .sec-head{{border-color:var(--rule-d)}}
.dark .sec-head .mono{{color:rgba(255,255,255,.55)}}
.lnk{{display:inline-flex;gap:10px;align-items:center;font-weight:600;font-size:15px;padding-bottom:4px;border-bottom:1px solid currentColor;transition:gap .25s}}
.lnk:hover{{gap:16px}}
.btn{{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:0 26px;font-size:15px;font-weight:600;border:1px solid transparent;transition:background .2s,color .2s,border-color .2s}}
.btn:focus-visible,.lnk:focus-visible,a:focus-visible,button:focus-visible{{outline:2px solid var(--green);outline-offset:4px}}
.btn-g{{background:var(--green);color:var(--dark-3)}}
.btn-g:hover{{background:var(--white)}}
.btn-o{{border-color:rgba(255,255,255,.35);color:var(--white)}}
.btn-o:hover{{border-color:var(--white)}}
.btn-k{{background:var(--ink);color:var(--white)}}
.btn-k:hover{{background:var(--dark)}}

/* topo */
.util{{background:var(--dark-3);color:rgba(255,255,255,.7);border-bottom:1px solid var(--rule-d)}}
.util .wrap{{display:flex;justify-content:flex-end;gap:24px;min-height:36px;align-items:center}}
.util a:hover{{color:var(--white)}}
.util .sos{{color:var(--white)}}
.util .sos b{{color:var(--green);font-weight:500}}
header{{position:sticky;top:env(safe-area-inset-top,0px);z-index:100;background:var(--dark-3);color:var(--white);border-bottom:1px solid var(--rule-d)}}
header .wrap{{display:flex;align-items:center;justify-content:space-between;height:72px;gap:24px}}
header .logo img{{height:28px;width:auto}}
header nav ul{{display:flex;gap:36px;list-style:none}}
header nav a{{font-size:14px;font-weight:400;color:rgba(255,255,255,.78);transition:color .2s}}
header nav a:hover{{color:var(--white)}}
header .btn{{min-height:44px;padding:0 20px;font-size:14px}}

/* hero */
.hero{{position:relative;background:var(--dark-3);color:var(--white);overflow:hidden}}
.hero video,.hero .poster{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.45;filter:grayscale(.35)}}
.hero::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(30,30,30,.2) 0%,rgba(30,30,30,.55) 55%,var(--dark-3) 100%)}}
.hero .wrap{{position:relative;z-index:2;padding-top:clamp(96px,14vw,180px)}}
.hero .mono.eb{{color:var(--green);display:block;margin-bottom:28px}}
.hero h1{{font-size:clamp(2.8rem,7.4vw,6.4rem);max-width:13ch}}
.hero h1 b{{color:var(--green)}}
.hero .lede{{max-width:52ch;margin-top:32px;font-size:19px;color:rgba(255,255,255,.86)}}
.hero .acts{{display:flex;gap:12px;margin-top:44px;flex-wrap:wrap}}
.kpis{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin-top:clamp(72px,9vw,120px);border-top:1px solid var(--rule-d)}}
.kpi{{padding:28px 24px 32px 0;border-right:1px solid var(--rule-d)}}
.kpi+.kpi{{padding-left:24px}}
.kpi:last-child{{border-right:0}}
.kpi .v{{font-size:clamp(2rem,3.4vw,3rem);font-weight:300;letter-spacing:-.04em;line-height:1;font-variant-numeric:tabular-nums}}
.kpi .v sup{{font-size:.45em;vertical-align:.95em;color:var(--green);margin-right:2px;font-weight:400}}
.kpi .mono{{display:block;margin-top:12px;color:rgba(255,255,255,.6);line-height:1.5}}
.src{{padding:16px 0 28px;color:rgba(255,255,255,.4)}}

/* clientes */
.logos{{list-style:none;display:grid;grid-template-columns:repeat(6,minmax(0,1fr));border-top:1px solid var(--rule);border-left:1px solid var(--rule)}}
.logos li{{border-right:1px solid var(--rule);border-bottom:1px solid var(--rule);display:grid;place-items:center;aspect-ratio:2/1;padding:22px;background:var(--white);transition:background .25s}}
.logos li:hover{{background:var(--paper)}}
.logos img{{max-height:44px;width:auto;object-fit:contain}}

/* tensão */
.tens{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px}}
.tens-l{{grid-column:1/6}}
.tens-l h2{{margin-top:20px}}
.tens-l .mono{{color:var(--ink-3)}}
.tens-r{{grid-column:7/13;list-style:none}}
.tens-r li{{padding:24px 0;border-top:1px solid var(--rule);font-size:20px;line-height:1.45;font-weight:300;color:var(--ink)}}
.tens-r li:last-child{{border-bottom:1px solid var(--rule)}}
.stat{{grid-column:1/13;margin-top:96px;display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:end;padding-top:40px;border-top:2px solid var(--ink)}}
.stat .n{{grid-column:1/5;font-size:clamp(5rem,12vw,10rem);line-height:.85;letter-spacing:-.06em;font-weight:300}}
.stat .n sup{{font-size:.35em;vertical-align:1.4em}}
.stat p.t{{grid-column:5/11;font-size:clamp(1.2rem,2vw,1.6rem);line-height:1.35;font-weight:300}}
.stat .mono{{grid-column:5/13;color:var(--ink-3)}}

/* jornadas */
.dark{{background:var(--dark);color:var(--white)}}
.jgrid{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:center}}
.jtabs{{grid-column:1/13;display:flex;border-top:1px solid var(--rule-d);border-bottom:1px solid var(--rule-d);margin-bottom:56px;overflow-x:auto;scrollbar-width:none}}
.jt{{flex:1 0 auto;background:none;border:0;color:rgba(255,255,255,.55);padding:20px 22px;text-align:left;font-size:15px;font-weight:400;display:flex;gap:12px;align-items:baseline;border-right:1px solid var(--rule-d);position:relative;transition:color .25s;min-height:44px;white-space:nowrap}}
.jt:last-child{{border-right:0}}
.jt .mono{{font-size:11px;color:inherit}}
.jt::after{{content:"";position:absolute;left:0;right:0;bottom:-1px;height:2px;background:var(--c);transform:scaleX(0);transform-origin:left;transition:transform .4s}}
.jt[aria-selected="true"]{{color:var(--white)}}
.jt[aria-selected="true"]::after{{transform:scaleX(1)}}
.jt:hover{{color:var(--white)}}
.mandala{{grid-column:1/7;min-width:0}}
.jpanel{{grid-column:8/13;min-width:0}}
.mandala-svg{{width:100%;height:auto;display:block;font-family:var(--sans)}}
.sweep,.spark,.notches{{display:none}}
#orbitPath{{display:none}}
.ticks line{{stroke:rgba(255,255,255,.18)}}
.seg{{cursor:pointer;transform-box:view-box;transition:transform .7s cubic-bezier(.2,.8,.2,1),opacity .5s,filter .5s;opacity:.28;filter:saturate(.25)}}
.seg.on{{transform:translate(var(--dx),var(--dy));opacity:1;filter:none}}
.seg:hover{{opacity:.65}}
.seg.on:hover{{opacity:1}}
.seg:focus{{outline:none}}
.seg:focus-visible .seg-body{{stroke:#fff;stroke-width:3}}
.seg-name{{fill:#fff;font-weight:600;font-size:19px;letter-spacing:.14em;pointer-events:none}}
.seg-in{{pointer-events:none}}
.seg-num{{fill:currentColor;font-family:var(--mono);font-size:14px;opacity:.75}}
.seg-verb{{fill:currentColor;font-weight:600;font-size:22px}}
.seg-ico{{transition:transform .7s cubic-bezier(.2,.8,.2,1)}}
.reveal-arc{{stroke-dasharray:100;stroke-dashoffset:100;transition:stroke-dashoffset 1.6s cubic-bezier(.65,0,.35,1)}}
.mandala.drawn .reveal-arc{{stroke-dashoffset:0}}
.hub-progress,.hub-pulse,.hub-orbit{{display:none}}
.hub-label{{fill:rgba(255,255,255,.6);font-family:var(--mono);font-size:13px;letter-spacing:.12em;text-transform:uppercase}}
.jp{{display:none}}
.jp.on{{display:block;animation:jin .5s cubic-bezier(.2,.7,.3,1) both}}
@keyframes jin{{from{{opacity:0;transform:translateY(10px)}}to{{opacity:1;transform:none}}}}
.jp-n{{color:var(--c)}}
.jp h3{{font-size:clamp(2rem,3.2vw,2.8rem);margin-top:14px}}
.jp-sub{{margin-top:10px;color:rgba(255,255,255,.7)}}
.jp-txt{{margin-top:22px;font-size:18px;color:rgba(255,255,255,.9);max-width:44ch}}
.jp-list{{list-style:none;margin-top:26px;border-top:1px solid var(--rule-d)}}
.jp-list li{{padding:11px 0;border-bottom:1px solid var(--rule-d);font-size:15px;color:rgba(255,255,255,.85)}}
.jp-proof{{display:flex;align-items:baseline;gap:14px;margin-top:28px}}
.jp-proof .big{{font-size:2.4rem;letter-spacing:-.04em;color:var(--c)}}
.jp-proof .mono{{color:rgba(255,255,255,.6)}}
.jp .lnk{{margin-top:32px}}
.jincl{{margin-top:72px;padding-top:24px;border-top:1px solid var(--rule-d);color:rgba(255,255,255,.6);display:flex;gap:24px;flex-wrap:wrap}}
.jincl b{{color:var(--white);font-weight:500}}
.partners{{list-style:none;display:grid;grid-template-columns:repeat(13,minmax(0,1fr));gap:0;margin-top:40px;border-top:1px solid var(--rule-d);border-left:1px solid var(--rule-d)}}
.partners li{{border-right:1px solid var(--rule-d);border-bottom:1px solid var(--rule-d);display:grid;place-items:center;padding:20px 10px;min-height:76px}}
.partners img{{max-height:22px;width:auto;object-fit:contain}}

/* histórias */
.st{{position:relative}}
.st-media{{position:relative;aspect-ratio:16/9;background:#000;overflow:hidden}}
.st-media img,.st-media video{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.st-media img{{transition:transform .8s cubic-bezier(.2,.7,.3,1)}}
.st:hover .st-media img{{transform:scale(1.03)}}
.st-play{{position:absolute;left:20px;bottom:20px;z-index:2;display:inline-flex;align-items:center;gap:12px;border:0;background:var(--white);color:var(--ink);padding:0 18px 0 14px;min-height:48px;transition:background .2s}}
.st-play svg{{width:18px;height:18px}}
.st-play:hover{{background:var(--green)}}
.st-media.playing .st-play{{display:none}}
.st-brand{{color:var(--green-ink)}}
.st blockquote{{margin-top:14px;font-size:20px;line-height:1.4;letter-spacing:-.015em;font-weight:300}}
.st-who{{margin-top:18px;display:flex;flex-direction:column;font-size:14px}}
.st-who strong{{font-weight:600}}
.st-who span{{color:var(--ink-3)}}
.st-tags{{margin-top:16px;color:var(--ink-3);font-size:11px}}
.st-body{{padding-top:22px}}
.st-feat{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:end;padding-bottom:72px;border-bottom:1px solid var(--rule)}}
.st-feat .st-media{{grid-column:1/8}}
.st-feat .st-body{{grid-column:8/13;padding:0 0 8px}}
.st-feat blockquote{{font-size:clamp(1.5rem,2.4vw,2.1rem);line-height:1.25}}
.st-row{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;padding-top:56px}}

/* perspectivas */
.pgrid{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px}}
.p-main{{grid-column:1/8;background:var(--dark-3);color:var(--white);padding:clamp(32px,4vw,56px);display:flex;flex-direction:column;justify-content:space-between;min-height:460px}}
.p-main .mono{{color:var(--green)}}
.p-main h3{{font-size:clamp(1.8rem,3vw,2.6rem);margin-top:18px;max-width:18ch}}
.p-fig{{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:40px;padding-top:24px;border-top:1px solid var(--rule-d)}}
.p-fig .v{{font-size:clamp(2.6rem,4.4vw,3.8rem);letter-spacing:-.05em;line-height:1}}
.p-fig p{{font-size:14px;color:rgba(255,255,255,.72);margin-top:10px;line-height:1.45}}
.p-main .src2{{margin-top:28px;color:rgba(255,255,255,.45);font-size:11px}}
.p-main .lnk{{margin-top:28px;align-self:flex-start}}
.p-side{{grid-column:8/13;display:flex;flex-direction:column;border-top:1px solid var(--rule)}}
.p-item{{display:block;padding:28px 0;border-bottom:1px solid var(--rule);transition:padding .25s}}
.p-item:hover{{padding-left:10px}}
.p-item .mono{{color:var(--ink-3)}}
.p-item h4{{font-size:22px;font-weight:400;letter-spacing:-.02em;margin-top:10px;line-height:1.25}}
.p-item p{{font-size:15px;color:var(--ink-2);margin-top:8px}}
.p-item .lnk{{margin-top:14px;font-size:14px}}

/* quem somos */
.about-fig{{position:relative}}
.about-fig img{{width:100%;aspect-ratio:21/9;object-fit:cover;object-position:50% 40%}}
.about-fig figcaption{{margin-top:12px;color:var(--ink-3)}}
.about{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;margin-top:72px}}
.about h2{{grid-column:1/6}}
.about .txt{{grid-column:7/13;font-size:20px;line-height:1.55}}
.about .txt p+p{{margin-top:20px;color:var(--ink-2);font-size:17px}}
.certs-h{{margin-top:96px;display:flex;justify-content:space-between;align-items:baseline;gap:24px;padding-bottom:20px;border-bottom:1px solid var(--rule)}}
.certs-h h3{{font-size:24px;font-weight:400}}
.certs-h .mono{{color:var(--ink-3)}}
.certs{{list-style:none;display:grid;grid-template-columns:repeat(9,minmax(0,1fr));border-left:1px solid var(--rule)}}
.certs li{{border-right:1px solid var(--rule);border-bottom:1px solid var(--rule);display:grid;place-items:center;padding:22px 14px;aspect-ratio:1/1;background:var(--white)}}
.certs img{{max-height:76px;width:auto;object-fit:contain}}

/* diagnóstico */
.dg{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:start}}
.dg-l{{grid-column:1/6}}
.dg-l .mono{{color:var(--ink-3)}}
.dg-l h2{{margin-top:20px}}
.dg-l p{{margin-top:24px;font-size:19px;color:var(--ink-2);max-width:40ch}}
.dg-l ul{{list-style:none;margin-top:36px;border-top:1px solid var(--rule)}}
.dg-l li{{padding:14px 0;border-bottom:1px solid var(--rule);font-size:15px;display:flex;gap:14px}}
.dg-l li .mono{{color:var(--green-ink);min-width:28px}}
.dg-f{{grid-column:7/13;background:var(--white);padding:clamp(28px,3.5vw,48px);border-top:3px solid var(--green)}}
.dg-f .row{{display:grid;grid-template-columns:1fr 1fr;gap:20px}}
.dg-f label{{display:flex;flex-direction:column;gap:8px;font-family:var(--mono);font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-2);margin-bottom:20px}}
.dg-f input,.dg-f select{{font:inherit;font-family:var(--sans);text-transform:none;letter-spacing:0;font-size:16px;color:var(--ink);padding:12px 0;border:0;border-bottom:1px solid rgba(28,28,28,.35);background:transparent;border-radius:0;min-height:48px}}
.dg-f input:focus,.dg-f select:focus{{outline:none;border-bottom:2px solid var(--ink)}}
.dg-f input[aria-invalid="true"]{{border-bottom-color:#A0001C}}
.dg-f .err{{color:#8A0018;font-size:14px;margin-bottom:16px}}
.dg-f .btn{{width:100%;margin-top:8px}}
.dg-f .note{{margin-top:14px;font-size:13px;color:var(--ink-3)}}
.ok{{border-top:3px solid var(--green);background:var(--white);padding:40px}}
.ok strong{{font-size:22px;font-weight:600;display:block}}
.ok p{{margin-top:8px;color:var(--ink-2)}}

/* rodapé */
footer{{background:var(--dark-3);color:var(--white);padding-block:88px 32px}}
.f-top{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;padding-bottom:56px;border-bottom:1px solid var(--rule-d)}}
.f-brand{{grid-column:1/5}}
.f-brand img{{height:44px;width:auto}}
.f-brand p{{margin-top:24px;font-size:22px;letter-spacing:-.02em;max-width:16ch}}
.f-col{{grid-column:span 2}}
.f-col .mono{{color:rgba(255,255,255,.5);display:block;margin-bottom:18px}}
.f-col ul{{list-style:none;display:grid;gap:10px;font-size:14px;color:rgba(255,255,255,.8)}}
.f-col a:hover{{color:var(--green)}}
.f-bot{{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;padding-top:24px;color:rgba(255,255,255,.45)}}

/* entrada */
.rv{{transform:translateY(18px);transition:transform .9s cubic-bezier(.2,.7,.3,1)}}
.rv.in{{transform:none}}

@media (max-width:1080px){{
  .logos{{grid-template-columns:repeat(4,minmax(0,1fr))}}
  .partners{{grid-template-columns:repeat(5,minmax(0,1fr))}}
  .certs{{grid-template-columns:repeat(6,minmax(0,1fr))}}
}}
@media (max-width:900px){{
  header nav{{display:none}}
  .sec-head{{grid-template-columns:1fr;gap:14px}}
  .sec-head .mono,.sec-head h2{{grid-column:1/-1}}
  .kpis{{grid-template-columns:1fr 1fr}}
  .kpi{{border-bottom:1px solid var(--rule-d)}}
  .kpi:nth-child(2){{border-right:0}}
  .kpi:nth-child(3){{padding-left:0}}
  .tens,.stat,.jgrid,.st-feat,.pgrid,.about,.dg,.f-top{{grid-template-columns:1fr}}
  .tens>*,.stat>*,.jgrid>*,.st-feat>*,.pgrid>*,.about>*,.dg>*,.f-top>*{{grid-column:1/-1!important}}
  .tens-r{{margin-top:32px}}
  .stat{{margin-top:64px}}
  .mandala{{max-width:520px;margin:0 auto;width:100%}}
  .jpanel{{margin-top:32px}}
  .st-row{{grid-template-columns:1fr;gap:48px}}
  .st-feat .st-body{{padding-top:22px}}
  .p-side{{margin-top:24px}}
  .about .txt{{margin-top:20px}}
  .dg-f{{margin-top:40px}}
  .f-col{{margin-top:24px}}
}}
@media (max-width:560px){{
  body{{font-size:16px}}
  .util .hide{{display:none}}
  .util .wrap{{justify-content:center}}
  header .btn{{display:none}}
  .hero .acts .btn{{width:100%}}
  .logos{{grid-template-columns:repeat(3,minmax(0,1fr))}}
  .logos li{{padding:14px}}
  .logos img{{max-height:32px}}
  .partners{{grid-template-columns:repeat(3,minmax(0,1fr))}}
  .certs{{grid-template-columns:repeat(3,minmax(0,1fr))}}
  .tens-r li{{font-size:18px}}
  .seg-num,.seg-verb{{display:none}}
  .seg-ico{{transform:scale(1.6)}}
  .seg-name{{font-size:28px;letter-spacing:.06em}}
  .hub-label{{display:none}}
  .jt{{padding:16px 16px}}
  .dg-f .row{{grid-template-columns:1fr;gap:0}}
  .p-fig{{grid-template-columns:1fr}}
  .about-fig img{{aspect-ratio:4/3}}
}}
@media (prefers-reduced-motion:reduce){{
  *,*::before,*::after{{animation:none!important;transition:none!important}}
  .rv{{transform:none}}
  .reveal-arc{{stroke-dashoffset:0}}
}}
</style>

<div class="util mono" id="topo">
  <div class="wrap">
    <a href="#diagnostico" class="sos">Sob ataque agora? <b>Acione o CSIRT &rarr;</b></a>
    <a href="#diagnostico" class="hide">Portal do cliente</a>
  </div>
</div>

<header>
  <div class="wrap">
    <a href="#topo" class="logo" aria-label="Introduce, início"><img src="media/logos/introduce-word-white.svg" alt="Introduce"></a>
    <nav aria-label="Principal"><ul>
      <li><a href="#jornadas">Jornadas</a></li>
      <li><a href="https://cooltivo.com.br/introduce-v2/tecnologia/">Parceiros</a></li>
      <li><a href="#historias">Histórias</a></li>
      <li><a href="#perspectivas">Perspectivas</a></li>
      <li><a href="#quem">Quem somos</a></li>
    </ul></nav>
    <a href="#diagnostico" class="btn btn-g">Fazer meu diagnóstico</a>
  </div>
</header>

<section class="hero">
  <img class="poster" src="media/hero-poster.jpg" alt="" aria-hidden="true">
  <video id="heroVid" src="media/hero-loop.mp4" muted loop playsinline preload="auto" aria-hidden="true"></video>
  <div class="wrap">
    <span class="mono eb">Cibersegurança e governança · Do front ao board</span>
    <h1><b>Segurança</b> é a base de tudo.</h1>
    <p class="lede">Da operação ao conselho, ajudamos empresas a reduzir riscos, garantir continuidade e crescer com segurança por meio de tecnologia, especialistas e governança.</p>
    <div class="acts">
      <a href="#diagnostico" class="btn btn-g">Fazer meu diagnóstico <span aria-hidden="true">&rarr;</span></a>
      <a href="#historias" class="btn btn-o">Ver histórias de crescimento</a>
    </div>
    <div class="kpis">
      <div class="kpi"><div class="v"><sup>+</sup>300</div><span class="mono">clientes</span></div>
      <div class="kpi"><div class="v"><sup>+R$</sup>50 bi</div><span class="mono">em proteção</span></div>
      <div class="kpi"><div class="v"><sup>+</sup>3 mil</div><span class="mono">ameaças neutralizadas</span></div>
      <div class="kpi"><div class="v"><sup>+</sup>150</div><span class="mono">certificações no time</span></div>
    </div>
    <p class="mono src">Fonte: Grupo Introduce, 2026</p>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv">
      <span class="mono">Clientes</span>
      <h2>Mais de 300 empresas confiam a continuidade da operação <b>à Introduce.</b></h2>
    </div>
    <ul class="logos rv">{cl}</ul>
  </div>
</section>

<section class="sec" style="padding-top:0">
  <div class="wrap">
    <div class="tens">
      <div class="tens-l rv">
        <span class="mono">Para quem lidera tecnologia e cyber</span>
        <h2>A conta da segurança da empresa <b>tem o seu nome nela.</b></h2>
      </div>
      <ul class="tens-r rv">
        <li>O conselho pergunta se a empresa está segura e você não tem uma resposta curta.</li>
        <li>O último pentest tem item aberto desde o ano passado. Você sabe qual.</li>
        <li>Sexta à noite, a fila de alertas sobe e ninguém está olhando.</li>
        <li>O time já usa IA e ninguém escreveu uma regra sobre isso.</li>
        <li>Você sabe o que precisa ser feito. Falta braço para executar.</li>
      </ul>
      <div class="stat rv">
        <div class="n">73<sup>%</sup></div>
        <p class="t">dos líderes de segurança dizem que sua empresa não estaria totalmente pronta para responder a um ataque significativo.</p>
        <span class="mono">Fonte: Sygnia, CISO Survey 2026 · 600 decisores de segurança, pesquisa Vanson Bourne</span>
      </div>
    </div>
  </div>
</section>

<section class="sec dark" id="jornadas">
  <div class="wrap">
    <div class="sec-head rv">
      <span class="mono">Mapa de entregas</span>
      <h2>Cinco jornadas. <b>Um parceiro do front ao board.</b></h2>
    </div>
    <div class="jgrid">
      <div class="jtabs" role="tablist" aria-label="Jornadas">{tabs}</div>
      <div class="mandala" id="mandala">{mandala}</div>
      <div class="jpanel" id="front-panel" aria-live="polite">{panels}</div>
    </div>
    <p class="jincl mono"><b>Toda jornada inclui</b><span>Gerente de projeto</span><span>Customer Success</span><span>Gestão de mudanças (GMUD)</span><span>Diagnóstico</span></p>
    <ul class="partners" aria-label="Parceiros de tecnologia">{pa}</ul>
    <p style="margin-top:28px"><a href="https://cooltivo.com.br/introduce-v2/tecnologia/" class="lnk">Ver tecnologias e parceiros <span aria-hidden="true">&rarr;</span></a></p>
  </div>
</section>

<section class="sec" id="historias">
  <div class="wrap">
    <div class="sec-head rv">
      <span class="mono">Histórias de crescimento</span>
      <h2><b>Quem lidera</b> a segurança conta como foi.</h2>
    </div>
    {stories}
  </div>
</section>

<section class="sec" id="perspectivas" style="background:var(--white)">
  <div class="wrap">
    <div class="sec-head rv">
      <span class="mono">Perspectivas</span>
      <h2>O que estamos vendo <b>na linha de frente.</b></h2>
    </div>
    <div class="pgrid">
      <article class="p-main rv">
        <div>
          <span class="mono">Dado de mercado · Resposta a incidentes</span>
          <h3>Plano de resposta só vale se foi testado.</h3>
          <div class="p-fig">
            <div><div class="v">73%</div><p>dizem que não estariam totalmente prontos para um ataque significativo.</p></div>
            <div><div class="v">&lt;40%</div><p>classificam os componentes de resposta a incidentes da empresa como altamente eficazes.</p></div>
          </div>
          <p class="mono src2">Fonte: Sygnia, CISO Survey 2026 · The State of Incident Response Readiness</p>
        </div>
        <a href="#diagnostico" class="lnk">Avaliar a prontidão da sua operação <span aria-hidden="true">&rarr;</span></a>
      </article>
      <div class="p-side rv">
        <a class="p-item" href="https://www.youtube.com/watch?v=71Xv7KDSPSo" target="_blank" rel="noopener">
          <span class="mono">Podcast · Guardiões Digitais × Café com Bytes</span>
          <h4>Alfabetização em IA para executivos</h4>
          <p>Gustavo Almeida, CIO, sobre Shadow AI e governança sem travar a inovação.</p>
          <span class="lnk">Ouvir no YouTube <span aria-hidden="true">&#8599;</span></span>
        </a>
        <a class="p-item" href="#historias">
          <span class="mono">Série em vídeo</span>
          <h4>Introduce · Os Desafios de 2027</h4>
          <p>Especialistas falando dos desafios que chegam ao board.</p>
          <span class="lnk">Assistir <span aria-hidden="true">&rarr;</span></span>
        </a>
        <a class="p-item" href="https://guardioesdigitais.com.br/" target="_blank" rel="noopener">
          <span class="mono">Comunidade</span>
          <h4>Guardiões Digitais</h4>
          <p>Faça parte da comunidade com mais de 1.500 especialistas, linha de frente na cibersegurança brasileira.</p>
          <span class="lnk">Fazer parte <span aria-hidden="true">&#8599;</span></span>
        </a>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="quem">
  <div class="wrap">
    <div class="sec-head rv">
      <span class="mono">Quem somos</span>
      <h2>Cibersegurança com <b>espírito consultivo.</b></h2>
    </div>
    <figure class="about-fig rv">
      <img src="media/time-guardioes.jpg" alt="Time da Introduce no palco do 6º Encontro dos Guardiões Digitais, em Porto Alegre" loading="lazy">
      <figcaption class="mono">Time Introduce · 6º Encontro dos Guardiões Digitais, Porto Alegre</figcaption>
    </figure>
    <div class="about rv">
      <h2 style="font-size:clamp(1.6rem,2.6vw,2.2rem)">Construir histórias de crescimento de pessoas e negócios <b>através da tecnologia.</b></h2>
      <div class="txt">
        <p>A Introduce é uma empresa que nasceu com o propósito de construir histórias de crescimento de pessoas e negócios através da tecnologia.</p>
        <p>Primeiro entendemos o negócio, depois recomendamos tecnologia.</p>
      </div>
    </div>
    <div class="certs-h rv"><h3>Time certificado</h3><span class="mono">Governança · Segurança ofensiva · IA</span></div>
    <ul class="certs rv">{ce}</ul>
  </div>
</section>

<section class="sec" id="diagnostico" style="background:var(--paper-2)">
  <div class="wrap dg">
    <div class="dg-l rv">
      <span class="mono">Diagnóstico</span>
      <h2>Comece pelo <b>diagnóstico.</b></h2>
      <p>Uma conversa com um especialista para mapear onde sua operação está e o que vem primeiro.</p>
      <ul>
        <li><span class="mono">01</span>Você conta o cenário e o que preocupa hoje.</li>
        <li><span class="mono">02</span>Um especialista mapeia maturidade e riscos.</li>
        <li><span class="mono">03</span>Você sai com as prioridades, contrate ou não.</li>
      </ul>
    </div>
    <div class="rv" style="grid-column:7/13">
      <form class="dg-f" id="dform" novalidate>
        <div class="row">
          <label for="f-nome">Nome<input id="f-nome" autocomplete="name" placeholder="Maria Silva"></label>
          <label for="f-email">E-mail corporativo<input id="f-email" type="email" autocomplete="email" placeholder="maria@empresa.com.br"></label>
        </div>
        <div class="row">
          <label for="f-empresa">Empresa<input id="f-empresa" autocomplete="organization" placeholder="Nome da empresa"></label>
          <label for="f-cargo">Cargo<input id="f-cargo" autocomplete="organization-title" placeholder="CIO, CISO, gerente de TI"></label>
        </div>
        <label for="f-jornada">O que você quer resolver primeiro?<select id="f-jornada"><option>Ainda não sei</option><option>Proteger a infraestrutura</option><option>Treinar o time</option><option>LGPD, auditoria ou ISO 27001</option><option>Responder a incidentes (SOC)</option><option>Governança e GRC</option></select></label>
        <p class="err" id="derr" hidden>Preencha nome, empresa e um e-mail válido para continuar.</p>
        <button type="submit" class="btn btn-k">Agendar diagnóstico <span aria-hidden="true">&rarr;</span></button>
        <p class="note">Resposta em até 1 dia útil.</p>
      </form>
      <div class="ok" id="dok" hidden role="status" tabindex="-1"><strong>Recebemos sua solicitação.</strong><p>Um especialista entra em contato em até 1 dia útil. Protótipo: nenhum dado foi enviado.</p></div>
    </div>
  </div>
</section>

<footer>
  <div class="wrap">
    <div class="f-top">
      <div class="f-brand"><img src="media/logos/introduce-word-white.svg" alt="Introduce"><p>Segurança é a base de tudo.</p></div>
      <div class="f-col"><span class="mono">Jornadas</span><ul>
        <li><a href="#jornadas" data-front-link="escudo">Escudo Digital</a></li>
        <li><a href="#jornadas" data-front-link="guardioes">Guardiões Digitais</a></li>
        <li><a href="#jornadas" data-front-link="pilares">Pilares de Segurança</a></li>
        <li><a href="#jornadas" data-front-link="acao">Segurança em Ação</a></li>
        <li><a href="#jornadas" data-front-link="corp">Corporativa Avançada</a></li></ul></div>
      <div class="f-col"><span class="mono">Empresa</span><ul>
        <li><a href="#quem">Quem somos</a></li><li><a href="#historias">Histórias</a></li><li><a href="#perspectivas">Perspectivas</a></li><li><a href="https://guardioesdigitais.com.br/" target="_blank" rel="noopener">Guardiões Digitais</a></li></ul></div>
      <div class="f-col" style="grid-column:span 4"><span class="mono">Contato</span><ul>
        <li>introduce@introduce.com.br</li><li>54 3041 5254</li><li>54 98121 2173</li><li><a href="#topo" style="color:var(--green)">Incidente agora &rarr;</a></li></ul></div>
    </div>
    <div class="f-bot mono"><span>© 2026 Introduce</span><span>Privacidade · Cookies · Termos</span></div>
  </div>
</footer>

<script>
var RM=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
(function(){{var v=document.getElementById('heroVid');if(v&&!RM){{var p=v.play();if(p&&p.catch)p.catch(function(){{}})}}}})();
(function(){{
  var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}})}},{{threshold:.08,rootMargin:'0px 0px -40px'}});
  document.querySelectorAll('.rv').forEach(function(e){{io.observe(e)}});
}})();
(function(){{
  var order=['escudo','guardioes','pilares','acao','corp'],root=document.getElementById('mandala');
  function set(k){{order.forEach(function(o){{var on=o===k;
    var s=document.getElementById('seg-'+o);s.classList.toggle('on',on);s.setAttribute('aria-selected',on);
    document.querySelector('.jt[data-front="'+o+'"]').setAttribute('aria-selected',on);
    document.querySelector('.jp[data-front="'+o+'"]').classList.toggle('on',on);}})}}
  order.forEach(function(k){{
    var g=document.getElementById('seg-'+k);
    g.addEventListener('click',function(){{set(k)}});
    g.addEventListener('keydown',function(e){{if(e.key==='Enter'||e.key===' '){{e.preventDefault();set(k)}}}});
    document.querySelector('.jt[data-front="'+k+'"]').addEventListener('click',function(){{set(k)}});
  }});
  document.querySelectorAll('[data-front-link]').forEach(function(a){{a.addEventListener('click',function(){{set(a.dataset.frontLink)}})}});
  set('escudo');
  if(RM){{root.classList.add('drawn');return}}
  new IntersectionObserver(function(es,ob){{es.forEach(function(e){{if(e.isIntersecting){{root.classList.add('drawn');ob.disconnect()}}}})}},{{threshold:.3}}).observe(root);
}})();
(function(){{
  document.querySelectorAll('.st-media').forEach(function(m){{
    var b=m.querySelector('.st-play');
    b.addEventListener('click',function(){{
      document.querySelectorAll('.st-media video').forEach(function(v){{v.pause()}});
      var v=document.createElement('video');v.src=m.dataset.src;v.controls=true;v.playsInline=true;v.autoplay=true;
      v.setAttribute('aria-label',b.getAttribute('aria-label'));m.appendChild(v);m.classList.add('playing');v.focus();
    }});
  }});
}})();
(function(){{
  var f=document.getElementById('dform'),ok=document.getElementById('dok'),er=document.getElementById('derr');
  f.addEventListener('submit',function(e){{e.preventDefault();var bad=false;
    ['f-nome','f-empresa','f-email'].forEach(function(id){{var i=document.getElementById(id),v=i.value.trim();
      var inv=!v||(id==='f-email'&&!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(v));i.setAttribute('aria-invalid',inv);if(inv)bad=true}});
    er.hidden=!bad;if(bad)return;f.hidden=true;ok.hidden=false;ok.focus();}});
}})();
</script>
'''
open('/home/claude/introduce-site/v2.html','w',encoding='utf-8').write(html)
print(len(html))
