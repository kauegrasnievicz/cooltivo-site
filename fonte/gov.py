import re
v2=open('/home/claude/introduce-site/v2.html',encoding='utf-8').read()
style=v2[v2.index('<style>')+7:v2.index('</style>')]
style=style.replace('/* Layout: editorial de consultoria.','/* Página interna de jornada, mesmo sistema da home v2.')
mi=v2.index('<svg class="mandala-svg"'); mj=v2.index('</svg>',v2.index('class="hub"'))+6
mandala=v2[mi:mj].replace('class="seg" id="seg-corp"','class="seg on" id="seg-corp"').replace('role="tablist"','role="img"').replace('aria-label="Jornadas da Introduce"','aria-label="Mandala das jornadas da Introduce, com a jornada 05 Governança Corporativa em destaque"')
mandala=re.sub(r' role="tab" tabindex="0" aria-controls="front-panel"','',mandala)
pop_i=v2.index('<aside class="esp"'); pop_j=v2.index('</aside>',pop_i)+8
popup=v2[pop_i:pop_j]
f_i=v2.index('<footer>'); f_j=v2.index('</footer>')+9
footer=v2[f_i:f_j]
H='https://cooltivo.com.br/introduce-v2/'
footer=re.sub(r'href="#jornadas" data-front-link="\w+"',f'href="{H}#jornadas"',footer)
for a in ['quem','historias','perspectivas','topo']:
    footer=footer.replace(f'href="#{a}"',f'href="{H}#{a}"' if a!='topo' else 'href="#topo"')

extra='''
/* ===== página de jornada ===== */
:root{--j:#FF7C00;--j-lt:#FFA54D;--j-ink:#B35400}
.crumb{background:var(--dark-3);border-bottom:1px solid var(--rule-d)}
.crumb .wrap{display:flex;gap:10px;align-items:center;min-height:44px;color:rgba(255,255,255,.5);flex-wrap:wrap}
.crumb a:hover{color:var(--white)}
.crumb b{color:var(--j-lt);font-weight:400}
.jh{background:var(--dark-3);color:var(--white);overflow:hidden}
.jh .wrap{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:center;padding-block:clamp(56px,8vw,112px) clamp(56px,7vw,96px)}
.jh-l{grid-column:1/8}
.jh-l .eb{color:var(--j-lt);display:block;margin-bottom:26px}
.jh h1{font-size:clamp(2.6rem,6vw,5.2rem);max-width:14ch}
.jh h1 b{color:var(--green)}
.jh .lede{margin-top:28px;font-size:19px;color:rgba(255,255,255,.86);max-width:50ch}
.jh .acts{display:flex;gap:12px;margin-top:40px;flex-wrap:wrap}
.jh .who{margin-top:44px;padding-top:20px;border-top:1px solid var(--rule-d);color:rgba(255,255,255,.62);max-width:56ch;line-height:1.7}
.jh .who b{color:var(--white);font-weight:500}
.jh-r{grid-column:8/13;position:relative}
.jh-r .mandala-svg{width:118%;margin-left:-4%;height:auto;display:block;font-family:var(--sans)}
.tags{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px}
.tags span{font-family:var(--mono);font-size:11px;letter-spacing:.06em;text-transform:uppercase;padding:6px 10px;border:1px solid var(--rule-d);color:rgba(255,255,255,.75)}
/* dor */
.pains{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px}
.pains-l{grid-column:1/6}
.pains-l .mono{color:var(--ink-3)}
.pains-l h2{margin-top:20px}
.pains-l p{margin-top:24px;color:var(--ink-2);max-width:40ch}
.pains ul{grid-column:7/13;list-style:none}
.pains li{padding:22px 0 22px 22px;border-top:1px solid var(--rule);font-size:20px;line-height:1.45;position:relative}
.pains li:last-child{border-bottom:1px solid var(--rule)}
.pains li::before{content:"";position:absolute;left:0;top:32px;width:8px;height:8px;background:var(--j)}
/* caminho */
.steps{list-style:none;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:2px solid var(--ink)}
.step{padding:28px 24px 32px 0;border-right:1px solid var(--rule);display:flex;flex-direction:column;gap:14px}
.step+.step{padding-left:24px}
.step:last-child{border-right:0}
.step .n{font-family:var(--mono);font-size:12px;color:var(--j-ink);letter-spacing:.06em}
.step h3{font-size:22px;font-weight:600;letter-spacing:-.02em;line-height:1.2}
.step p{font-size:15px;color:var(--ink-2);line-height:1.55}
.step .take{margin-top:auto;padding-top:16px;border-top:1px dashed var(--rule)}
.step .take .mono{display:block;color:var(--ink-3);font-size:10px;margin-bottom:6px}
.step .take span:last-child{font-size:15px;font-weight:500;color:var(--ink)}
/* entregas */
.dl{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px}
.dl-g{grid-column:span 4;border-top:1px solid var(--rule-d);padding-top:20px}
.dl-g .mono{color:var(--j-lt)}
.dl-g h3{font-size:22px;margin-top:10px;font-weight:400}
.dl-g ul{list-style:none;margin-top:16px}
.dl-g li{padding:9px 0;border-bottom:1px solid var(--rule-d);font-size:15px;color:rgba(255,255,255,.86);display:flex;justify-content:space-between;gap:12px}
.dl-g li small{font-family:var(--mono);font-size:10px;letter-spacing:.06em;text-transform:uppercase;color:rgba(255,255,255,.45);white-space:nowrap}
.comp{margin-top:56px;padding-top:24px;border-top:1px solid var(--rule-d);display:flex;flex-wrap:wrap;gap:12px 32px;align-items:baseline}
.comp .mono{color:rgba(255,255,255,.55)}
.comp b{font-weight:500;font-size:17px}
/* diferencial */
.why{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px}
.why-c{grid-column:span 4;padding:28px 0;border-top:1px solid var(--rule)}
.why-c .mono{color:var(--j-ink)}
.why-c h3{font-size:24px;font-weight:600;letter-spacing:-.02em;margin-top:12px;line-height:1.2}
.why-c p{margin-top:12px;color:var(--ink-2);font-size:16px}
.why-c q{display:block;margin-top:12px;font-size:18px;font-weight:300;quotes:"“" "”"}
.why-nums{grid-column:1/13;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));margin-top:40px;border-top:2px solid var(--ink)}
.why-nums div{padding:24px 24px 8px 0;border-right:1px solid var(--rule)}
.why-nums div+div{padding-left:24px}
.why-nums div:last-child{border-right:0}
.why-nums .v{font-size:clamp(2.4rem,4vw,3.4rem);letter-spacing:-.05em;line-height:1;font-weight:300}
.why-nums .v sup{font-size:.45em;vertical-align:.9em;color:var(--j-ink)}
.why-nums .mono{display:block;margin-top:10px;color:var(--ink-3)}
/* case */
.cs{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:center}
.cs .st-media{grid-column:1/8}
.cs-b{grid-column:8/13}
.cs-b .mono{color:var(--green-ink)}
.cs-b h3{font-size:clamp(1.5rem,2.4vw,2rem);margin-top:14px;line-height:1.25;font-weight:300}
.cs-b blockquote{margin-top:22px;padding-left:18px;border-left:3px solid var(--j);font-size:18px;line-height:1.5}
.cs-b .st-who{margin-top:16px}
.cs-b ul{list-style:none;margin-top:24px;border-top:1px solid var(--rule)}
.cs-b li{padding:10px 0;border-bottom:1px solid var(--rule);font-size:15px;display:flex;gap:12px}
.cs-b li .mono{color:var(--ink-3);min-width:96px;font-size:10px;padding-top:4px}
.cs2{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;margin-top:56px;padding-top:40px;border-top:1px solid var(--rule);align-items:center}
.cs2 .st-media{grid-column:1/5}
.cs2-b{grid-column:6/13}
.cs2-b blockquote{font-size:22px;line-height:1.4;font-weight:300;margin-top:10px}
.cs2-b .mono{color:var(--green-ink)}
/* cta faixa */
.band2{background:var(--j);color:var(--dark-3)}
.band2 .wrap{display:flex;align-items:center;justify-content:space-between;gap:24px;padding-block:44px;flex-wrap:wrap}
.band2 p{font-size:clamp(1.4rem,2.6vw,2.2rem);font-weight:300;letter-spacing:-.03em;line-height:1.15;max-width:26ch}
.band2 p b{font-weight:600}
/* conteúdo */
.ct{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px}
.ct-stat{grid-column:1/6;background:var(--dark-3);color:var(--white);padding:36px;display:flex;flex-direction:column;justify-content:space-between;min-height:340px}
.ct-stat .mono{color:var(--green)}
.ct-stat .v{font-size:clamp(4rem,8vw,6.4rem);letter-spacing:-.06em;line-height:.9;margin-top:24px;font-weight:300}
.ct-stat p{margin-top:16px;font-size:17px;color:rgba(255,255,255,.85)}
.ct-stat small{display:block;margin-top:18px;font-family:var(--mono);font-size:10px;letter-spacing:.06em;text-transform:uppercase;color:rgba(255,255,255,.45)}
.ct-list{grid-column:6/13;border-top:1px solid var(--rule)}
.ct-item{display:grid;grid-template-columns:132px minmax(0,1fr);gap:20px;padding:20px 0;border-bottom:1px solid var(--rule);align-items:center}
.ct-item img{width:132px;aspect-ratio:4/3;object-fit:cover}
.ct-item .ph{width:132px;aspect-ratio:4/3;background:var(--dark-3);display:grid;place-items:center;color:var(--green)}
.ct-item .ph svg{width:30px;height:30px}
.ct-item .mono{color:var(--ink-3);font-size:10px}
.ct-item h4{font-size:19px;font-weight:400;letter-spacing:-.02em;margin-top:6px;line-height:1.25}
.ct-item .lnk{margin-top:10px;font-size:13px}
/* faq */
.faq{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px}
.faq-l{grid-column:1/5}
.faq-l .mono{color:var(--ink-3)}
.faq-l h2{margin-top:20px;font-size:clamp(1.8rem,3vw,2.6rem)}
.faq dl{grid-column:6/13;border-top:1px solid var(--rule)}
.faq details{border-bottom:1px solid var(--rule)}
.faq summary{list-style:none;cursor:pointer;padding:22px 40px 22px 0;font-size:19px;font-weight:400;position:relative}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";position:absolute;right:4px;top:18px;font-size:24px;font-weight:300;transition:transform .3s}
.faq details[open] summary::after{transform:rotate(45deg)}
.faq details p{padding:0 40px 24px 0;color:var(--ink-2);font-size:16px;max-width:62ch}
/* outras jornadas */
.oj{list-style:none;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid var(--rule-d);border-left:1px solid var(--rule-d)}
.oj a{display:flex;flex-direction:column;gap:10px;padding:26px 22px 28px;border-right:1px solid var(--rule-d);border-bottom:1px solid var(--rule-d);min-height:220px;position:relative;transition:background .25s}
.oj a::before{content:"";position:absolute;left:0;top:0;right:0;height:3px;background:var(--c)}
.oj a:hover{background:rgba(255,255,255,.04)}
.oj .mono{color:var(--c)}
.oj h3{font-size:22px;font-weight:600;letter-spacing:-.02em;line-height:1.15}
.oj p{font-size:14px;color:rgba(255,255,255,.68)}
.oj .lnk{margin-top:auto;font-size:13px;align-self:flex-start}
@media (max-width:900px){
  .jh .wrap,.pains,.dl,.why,.cs,.cs2,.ct,.faq{grid-template-columns:1fr}
  .jh .wrap>*,.pains>*,.dl>*,.why>*,.cs>*,.cs2>*,.ct>*,.faq>*{grid-column:1/-1!important}
  .jh-r{max-width:440px;margin:24px auto 0;width:100%}
  .jh-r .mandala-svg{width:100%;margin:0}
  .pains ul{margin-top:28px}
  .steps{grid-template-columns:1fr 1fr}
  .step{border-bottom:1px solid var(--rule)}
  .step:nth-child(2){border-right:0}
  .step:nth-child(3){padding-left:0}
  .why-nums{grid-template-columns:1fr}
  .why-nums div{border-right:0;border-bottom:1px solid var(--rule);padding-left:0!important}
  .cs-b,.cs2-b{margin-top:20px}
  .ct-list{margin-top:24px}
  .faq dl{margin-top:24px}
  .oj{grid-template-columns:1fr 1fr}
}
@media (max-width:560px){
  .jh .acts .btn{width:100%}
  .steps{grid-template-columns:1fr}
  .step,.step+.step{padding-left:0;border-right:0}
  .pains li{font-size:18px}
  .ct-item{grid-template-columns:92px minmax(0,1fr)}
  .ct-item img,.ct-item .ph{width:92px}
  .oj{grid-template-columns:1fr}
  .oj a{min-height:0}
  .band2 .btn{width:100%}
}
'''
OJ=[('escudo','01','#A8A8A8','Escudo Digital','Proteção integral, com NOC olhando 24×7.'),
    ('guardioes','02','#B57AFF','Guardiões Digitais','Cultura de segurança e gestão do risco humano.'),
    ('pilares','03','#00FFC8','Pilares de Segurança','ISO 27001, LGPD e os planos que sustentam auditoria.'),
    ('acao','04','#6FA3FF','Segurança em Ação','SOC próprio, CSIRT e resposta rápida a incidentes.')]
oj=''.join(f'<li><a href="{H}#jornadas" style="--c:{c}"><span class="mono">Jornada {n}</span><h3>{nm}</h3><p>{d}</p><span class="lnk">Conhecer <span aria-hidden="true">&rarr;</span></span></a></li>' for k,n,c,nm,d in OJ)

body=f'''<title>Governança Corporativa · Introduce</title>
<meta name="description" content="vCISO, GRC e governança de IA para levar a segurança à mesa do conselho. Jornada 05 da Introduce.">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Sora:wght@300;400;600;700&display=swap" rel="stylesheet">
<style>{style}{extra}</style>

<div class="util mono" id="topo"><div class="wrap"><a href="#diagnostico" class="sos">Sob ataque agora? <b>Acione o CSIRT &rarr;</b></a></div></div>
<header>
  <div class="wrap">
    <a href="{H}" class="logo" aria-label="Introduce, início"><img src="media/logos/introduce-word-white.svg" alt="Introduce"></a>
    <nav aria-label="Principal"><ul>
      <li><a href="{H}#jornadas">Jornadas</a></li>
      <li><a href="{H}#historias">Histórias</a></li>
      <li><a href="{H}#perspectivas">Perspectivas</a></li>
      <li><a href="{H}#quem">Quem somos</a></li>
    </ul></nav>
    <a href="#diagnostico" class="btn btn-g">Fazer meu diagnóstico</a>
  </div>
</header>
<nav class="crumb mono" aria-label="Você está em"><div class="wrap"><a href="{H}">Início</a><span>/</span><a href="{H}#jornadas">Jornadas</a><span>/</span><b>05 Governança Corporativa</b></div></nav>

<section class="jh">
  <div class="wrap">
    <div class="jh-l">
      <span class="mono eb">Jornada 05 · Governança Corporativa · GRC</span>
      <h1>Leve a segurança <b>para a mesa do conselho.</b></h1>
      <p class="lede">vCISO, GRC e governança de IA para transformar risco cibernético em decisão de negócio, com política, plano e evidência por trás.</p>
      <div class="acts">
        <a href="#diagnostico" class="btn btn-g">Agendar diagnóstico de governança <span aria-hidden="true">&rarr;</span></a>
        <a href="#caminho" class="btn btn-o">Ver como funciona</a>
      </div>
      <p class="who"><b>Para CIOs, CISOs e diretores de TI</b> de empresas que respondem a conselho, auditoria ou regulador.</p>
      <div class="tags" aria-label="Exigências atendidas"><span>BACEN</span><span>ONA Hospitalar</span><span>S.A.</span><span>M&amp;A</span><span>LGPD</span><span>ISO 27001</span></div>
    </div>
    <div class="jh-r" aria-hidden="false">{mandala}</div>
  </div>
</section>

<section class="sec">
  <div class="wrap pains">
    <div class="pains-l rv">
      <span class="mono">A dor</span>
      <h2>Quando a segurança não chega ao board, <b>ela vira custo.</b></h2>
      <p>Se alguma dessas cenas é sua, esta jornada foi desenhada para você.</p>
    </div>
    <ul class="rv">
      <li>O conselho pergunta se a empresa está segura e você não tem uma resposta curta.</li>
      <li>O orçamento de segurança é discutido como custo, nunca como risco reduzido.</li>
      <li>A auditoria pediu evidência e a política está num PDF que ninguém abre.</li>
      <li>A empresa precisa de um CISO, mas ainda não comporta um em tempo integral.</li>
      <li>O time já usa IA e ninguém escreveu uma regra sobre isso.</li>
    </ul>
  </div>
</section>

<section class="sec" id="caminho" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">O caminho</span><h2>Do diagnóstico <b>ao relatório do conselho.</b></h2></div>
    <ol class="steps rv">
      <li class="step"><span class="n">ETAPA 01</span><h3>Diagnóstico, gestão e curadoria</h3><p>Mapeamos maturidade, riscos e obrigações regulatórias do seu negócio.</p><div class="take"><span class="mono">Você leva</span><span>Retrato de maturidade e prioridades.</span></div></li>
      <li class="step"><span class="n">ETAPA 02</span><h3>Avaliação de riscos e testes de resiliência</h3><p>Testamos o ambiente como um atacante testaria: pentest, engenharia social, phishing e vazamento de dados.</p><div class="take"><span class="mono">Você leva</span><span>Riscos priorizados por impacto no negócio.</span></div></li>
      <li class="step"><span class="n">ETAPA 03</span><h3>Planos, preventivas e aprimoramentos</h3><p>Escrevemos e colocamos em prática políticas, PESI, plano de continuidade e de recuperação.</p><div class="take"><span class="mono">Você leva</span><span>Governança documentada e em execução.</span></div></li>
      <li class="step"><span class="n">ETAPA 04</span><h3>Respostas e auditorias</h3><p>Plano de resposta a incidentes, acompanhamento de auditorias e reporte recorrente à diretoria.</p><div class="take"><span class="mono">Você leva</span><span>Evidência para auditoria e um relatório que o board entende.</span></div></li>
    </ol>
  </div>
</section>

<section class="sec dark" id="entregas">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">As entregas</span><h2>O que entra <b>na jornada.</b></h2></div>
    <div class="dl rv">
      <div class="dl-g"><span class="mono">Liderança</span><h3>Senioridade de CISO no comitê</h3><ul><li>vCISO<small>as a service</small></li><li>Relatórios executivos para a diretoria</li><li>Planejamento orçamentário de segurança</li></ul></div>
      <div class="dl-g"><span class="mono">Governança e risco</span><h3>Regras claras e risco medido</h3><ul><li>GRC</li><li>Avaliação de riscos</li><li>Políticas de segurança</li><li>SGSI<small>ISO 27001</small></li><li>PESI<small>Plano estratégico</small></li></ul></div>
      <div class="dl-g"><span class="mono">Continuidade</span><h3>A operação segue de pé</h3><ul><li>Plano de resposta a incidentes</li><li>PGCN TI<small>Continuidade</small></li><li>PDR<small>Recuperação</small></li></ul></div>
      <div class="dl-g"><span class="mono">Privacidade e IA</span><h3>Dado protegido, IA com regra</h3><ul><li>DPO<small>as a service</small></li><li>Governança de IA</li><li>Adequação à LGPD</li></ul></div>
      <div class="dl-g"><span class="mono">Testes de resiliência</span><h3>Prova para o auditor</h3><ul><li>Pentest corporativo</li><li>Engenharia social</li><li>Campanha de phishing</li><li>Análise de vazamento de dados</li><li>Gestão de vulnerabilidades</li></ul></div>
      <div class="dl-g"><span class="mono">Toda jornada inclui</span><h3>Quem conduz com você</h3><ul><li>Gerente de projeto</li><li>Customer Success</li><li>Gestão de mudanças<small>GMUD</small></li><li>Time especializado</li></ul></div>
    </div>
    <p class="comp rv"><span class="mono">Exigências atendidas</span><b>BACEN</b><b>ONA Hospitalar</b><b>Auditorias de qualidade</b><b>S.A.</b><b>M&amp;A</b></p>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">O diferencial</span><h2>Por que <b>a Introduce.</b></h2></div>
    <div class="why">
      <div class="why-c rv"><span class="mono">Do front ao board</span><h3>Governança apoiada na operação</h3><p>A Introduce opera SOC próprio. O relatório que chega ao conselho se apoia no que acontece no seu ambiente.</p></div>
      <div class="why-c rv"><span class="mono">Linguagem de negócio</span><h3>Risco que a diretoria entende</h3><q>Ajudaram a construir cibersegurança na linguagem do negócio.</q><p style="margin-top:8px;font-size:14px">É o retorno que mais ouvimos de clientes.</p></div>
      <div class="why-c rv"><span class="mono">Ecossistema do grupo</span><h3>Governança com IA</h3><p>A BoardSafe, plataforma de governança com IA do Grupo Introduce, apoia a gestão de políticas e evidências.</p></div>
      <div class="why-nums rv">
        <div><div class="v"><sup>+</sup>50</div><span class="mono">PESI entregues</span></div>
        <div><div class="v"><sup>+</sup>70</div><span class="mono">projetos de adequação à LGPD</span></div>
        <div><div class="v"><sup>+</sup>150</div><span class="mono">certificações · ISO 27001 Lead Auditor, COBIT, CISO, ISO/IEC 42001</span></div>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="historias" style="background:var(--white)">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Prova social</span><h2>Governança na prática, <b>contada por quem viveu.</b></h2></div>
    <article class="cs rv">
      <div class="st-media" data-src="media/case-redebrasil.mp4">
        <img src="media/v2-redebrasil.jpg" alt="Marcos Felipe, coordenador de Segurança da Informação do Grupo Redebrasil, em entrevista" loading="lazy">
        <button class="st-play" aria-label="Assistir à história do Grupo Redebrasil"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15l13-7.5z"/></svg><span class="mono">1:08</span></button>
      </div>
      <div class="cs-b">
        <span class="mono">Case · Grupo Redebrasil</span>
        <h3>GRC, vCISO e proteção digital para estruturar a segurança do grupo.</h3>
        <blockquote>A Introduce veio para nos ajudar a estruturar, enxergar os cenários e trazer a melhor solução. É como se fosse um colega de trabalho, não um fornecedor.</blockquote>
        <p class="st-who"><strong>Marcos Felipe</strong><span>Coordenador de Segurança da Informação, Grupo Redebrasil</span></p>
        <ul><li><span class="mono">Jornada</span>05 · Governança Corporativa</li><li><span class="mono">Entregas</span>GRC · vCISO · Proteção digital</li></ul>
      </div>
    </article>
    <article class="cs2 rv">
      <div class="st-media" data-src="media/case-clube-do-valor.mp4">
        <img src="media/v2-clube.jpg" alt="Leonardo Cardoso, CISO do Clube do Valor, em entrevista" loading="lazy">
        <button class="st-play" aria-label="Assistir à história do Clube do Valor"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15l13-7.5z"/></svg><span class="mono">1:53</span></button>
      </div>
      <div class="cs2-b">
        <span class="mono">Case · Clube do Valor · GRC e governança de IA</span>
        <blockquote>A Introduce entrou como uma apoiadora na nossa jornada de negócio.</blockquote>
        <p class="st-who"><strong>Leonardo Cardoso</strong><span>CISO, Clube do Valor</span></p>
      </div>
    </article>
  </div>
</section>

<div class="band2">
  <div class="wrap">
    <p>Seu próximo comitê pode ter <b>uma resposta curta.</b></p>
    <a href="#diagnostico" class="btn btn-k">Agendar diagnóstico de governança <span aria-hidden="true">&rarr;</span></a>
  </div>
</div>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Conteúdo</span><h2>Para levar <b>ao próximo comitê.</b></h2></div>
    <div class="ct">
      <div class="ct-stat rv">
        <div><span class="mono">Dado de mercado · Resposta a incidentes</span><div class="v">73%</div><p>dos líderes de segurança dizem que a empresa não estaria totalmente pronta para um ataque significativo.</p></div>
        <small>Fonte: Sygnia, CISO Survey 2026 · 600 decisores de segurança</small>
      </div>
      <div class="ct-list rv">
        <a class="ct-item" href="https://guardioesdigitais.com.br/" target="_blank" rel="noopener"><img src="media/time-palco.jpg" alt="Palestra no 6º Encontro dos Guardiões Digitais" loading="lazy"><div><span class="mono">Evento · 6º Encontro dos Guardiões Digitais</span><h4>Como ganhar espaço na mesa do board?</h4><span class="lnk">Conhecer a comunidade <span aria-hidden="true">&#8599;</span></span></div></a>
        <a class="ct-item" href="https://www.youtube.com/watch?v=71Xv7KDSPSo" target="_blank" rel="noopener"><span class="ph" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg></span><div><span class="mono">Podcast · Guardiões Digitais × Café com Bytes</span><h4>Alfabetização em IA para executivos: governança sem travar a inovação</h4><span class="lnk">Ouvir no YouTube <span aria-hidden="true">&#8599;</span></span></div></a>
        <a class="ct-item" href="{H}#perspectivas" target="_blank" rel="noopener"><span class="ph" aria-hidden="true"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg></span><div><span class="mono">Série em vídeo</span><h4>Introduce · Os Desafios de 2027</h4><span class="lnk">Assistir <span aria-hidden="true">&rarr;</span></span></div></a>
      </div>
    </div>
  </div>
</section>

<section class="sec" style="padding-top:0">
  <div class="wrap faq">
    <div class="faq-l rv"><span class="mono">Perguntas frequentes</span><h2>Antes de <b>começar.</b></h2></div>
    <dl class="rv">
      <details><summary>O vCISO substitui um CISO interno?</summary><p>Pode substituir ou apoiar. Em empresas sem CISO, o vCISO assume a liderança de segurança no comitê. Onde já existe um, reforça o time com método e reporte ao conselho.</p></details>
      <details><summary>Serve para quem vai passar por auditoria, abertura de capital ou M&amp;A?</summary><p>Sim. A jornada atende exigências de BACEN, ONA Hospitalar, auditorias de qualidade, sociedades anônimas e processos de M&amp;A.</p></details>
      <details><summary>Preciso contratar as outras jornadas?</summary><p>Não. A Governança Corporativa funciona sozinha e se conecta às outras quando a operação pede.</p></details>
      <details><summary>Por onde começa?</summary><p>Pelo diagnóstico: uma conversa com um especialista para mapear onde sua operação está e o que vem primeiro.</p></details>
    </dl>
  </div>
</section>

<section class="sec dark" style="padding-block:clamp(64px,8vw,104px)">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Outras jornadas</span><h2>A governança se conecta <b>ao resto da operação.</b></h2></div>
    <ul class="oj rv">{oj}</ul>
  </div>
</section>

<section class="sec" id="diagnostico" style="background:var(--paper-2)">
  <div class="wrap dg">
    <div class="dg-l rv">
      <span class="mono">Diagnóstico de governança</span>
      <h2>Comece pelo <b>diagnóstico.</b></h2>
      <p>Uma conversa com um especialista para mapear onde sua operação está e o que vem primeiro.</p>
      <ul>
        <li><span class="mono">01</span>Você conta o cenário e o que o conselho cobra.</li>
        <li><span class="mono">02</span>Um especialista mapeia maturidade, riscos e exigências.</li>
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
          <label for="f-cargo">Cargo<input id="f-cargo" autocomplete="organization-title" placeholder="CIO, CISO, diretor de TI"></label>
        </div>
        <label for="f-exig">Alguma exigência no radar?<select id="f-exig"><option>Nenhuma específica</option><option>Auditoria ou certificação ISO 27001</option><option>LGPD</option><option>BACEN</option><option>ONA Hospitalar</option><option>Abertura de capital ou M&amp;A</option><option>Governança de IA</option></select></label>
        <label for="f-desafio">Conte brevemente seus desafios de governança<textarea id="f-desafio" rows="3" placeholder="Ex.: o conselho pediu um panorama de risco, não temos CISO, cliente cobrando evidências."></textarea></label>
        <p class="err" id="derr" hidden>Preencha nome, empresa e um e-mail válido para continuar.</p>
        <button type="submit" class="btn btn-k">Agendar diagnóstico de governança <span aria-hidden="true">&rarr;</span></button>
        <p class="note">Resposta em até 1 dia útil.</p>
      </form>
      <div class="ok" id="dok" hidden role="status" tabindex="-1"><strong>Recebemos sua solicitação.</strong><p>Um especialista em governança entra em contato em até 1 dia útil. Protótipo: nenhum dado foi enviado.</p></div>
    </div>
  </div>
</section>

{popup}

{footer}

<script>
var RM=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
(function(){{var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}})}},{{threshold:.08,rootMargin:'0px 0px -40px'}});document.querySelectorAll('.rv').forEach(function(e){{io.observe(e)}})}})();
(function(){{var m=document.querySelector('.jh-r');if(RM){{m.classList.add('mandala','drawn');return}}m.classList.add('mandala');setTimeout(function(){{m.classList.add('drawn')}},250)}})();
(function(){{document.querySelectorAll('.st-media').forEach(function(m){{var b=m.querySelector('.st-play');b.addEventListener('click',function(){{document.querySelectorAll('.st-media video').forEach(function(v){{v.pause()}});var v=document.createElement('video');v.src=m.dataset.src;v.controls=true;v.playsInline=true;v.autoplay=true;v.setAttribute('aria-label',b.getAttribute('aria-label'));m.appendChild(v);m.classList.add('playing');v.focus()}})}})}})();
(function(){{
  var box=document.getElementById('esp'),x=document.getElementById('espX'),anchor=document.getElementById('entregas'),done=false;
  try{{if(sessionStorage.getItem('espFechado'))return}}catch(e){{}}
  function check(){{if(done)return;if(anchor.getBoundingClientRect().bottom<window.innerHeight*0.6){{done=true;box.hidden=false;requestAnimationFrame(function(){{requestAnimationFrame(function(){{box.classList.add('show')}})}});window.removeEventListener('scroll',check)}}}}
  window.addEventListener('scroll',check,{{passive:true}});check();
  new IntersectionObserver(function(es){{es.forEach(function(e){{box.classList.toggle('away',e.isIntersecting)}})}},{{threshold:.05}}).observe(document.querySelector('footer'));
  new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.target.id==='diagnostico')box.classList.toggle('away',e.isIntersecting)}})}},{{threshold:.2}}).observe(document.getElementById('diagnostico'));
  x.addEventListener('click',function(){{box.classList.remove('show');setTimeout(function(){{box.hidden=true}},400);try{{sessionStorage.setItem('espFechado','1')}}catch(e){{}}}});
}})();
(function(){{var f=document.getElementById('dform'),ok=document.getElementById('dok'),er=document.getElementById('derr');
  f.addEventListener('submit',function(e){{e.preventDefault();var bad=false;['f-nome','f-empresa','f-email'].forEach(function(id){{var i=document.getElementById(id),v=i.value.trim();var inv=!v||(id==='f-email'&&!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(v));i.setAttribute('aria-invalid',inv);if(inv)bad=true}});er.hidden=!bad;if(bad)return;f.hidden=true;ok.hidden=false;ok.focus()}})}})();
</script>
'''
open('/home/claude/introduce-site/jornada-governanca.html','w',encoding='utf-8').write(body)
print(len(body))
