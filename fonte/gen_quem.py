from gen_common import *

Q_CSS='''
/* ===== quem somos ===== */
.qh{background:var(--dark-3);color:var(--white)}
.qh .wrap{padding-top:clamp(64px,9vw,120px)}
.qh .eb{color:var(--green);display:block;margin-bottom:26px}
.qh-top{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:end}
.qh h1{grid-column:1/9;font-size:clamp(2.6rem,6vw,5.2rem);max-width:15ch}
.qh h1 b{color:var(--green)}
.qh-r{grid-column:9/13}
.qh-r p{font-size:18px;color:rgba(255,255,255,.84)}
.qh-r .acts{display:flex;gap:12px;flex-wrap:wrap;margin-top:28px}
.qh figure{margin-top:clamp(48px,6vw,80px);position:relative}
.qh figure img{width:100%;aspect-ratio:21/9;object-fit:cover;object-position:50% 38%}
.qh figcaption{padding:14px 0 28px;color:rgba(255,255,255,.5)}
.mf{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px}
.mf blockquote{grid-column:1/6;font-size:clamp(1.6rem,2.8vw,2.4rem);line-height:1.2;letter-spacing:-.03em;font-weight:300}
.mf blockquote b{font-weight:600}
.mf .txt{grid-column:7/13;font-size:18px;line-height:1.6}
.mf .txt p+p{margin-top:18px;color:var(--ink-2);font-size:17px}
.nums{list-style:none;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin-top:88px;border-top:2px solid var(--ink)}
.nums li{padding:26px 20px 26px 0;border-bottom:1px solid var(--rule);border-right:1px solid var(--rule)}
.nums li:nth-child(4n){border-right:0}
.nums li:not(:nth-child(4n+1)){padding-left:20px}
.nums .v{font-size:clamp(2.2rem,3.6vw,3.2rem);letter-spacing:-.05em;line-height:1;font-weight:300}
.nums .v sup{font-size:.45em;vertical-align:.9em;color:var(--green-ink)}
.nums .mono{display:block;margin-top:10px;color:var(--ink-3)}
/* grupo */
.gp-intro{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;margin-bottom:48px}
.gp-intro p{grid-column:4/11;font-size:19px;color:rgba(255,255,255,.82)}
.gp{list-style:none;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid var(--rule-d);border-left:1px solid var(--rule-d)}
.gp li{border-right:1px solid var(--rule-d);border-bottom:1px solid var(--rule-d)}
.gp .card{display:flex;flex-direction:column;gap:14px;padding:30px 24px;min-height:320px;height:100%;position:relative;transition:background .3s,color .3s}
.gp .card::before{content:"";position:absolute;left:0;right:0;top:0;height:3px;background:var(--c)}
.gp .card img{height:36px;width:auto;max-width:170px;object-fit:contain;object-position:left;transition:filter .3s}
.gp .card .mono{color:var(--c);margin-top:18px}
.gp .card h3{font-size:24px;font-weight:600;letter-spacing:-.02em}
.gp .card p{font-size:15px;color:rgba(255,255,255,.72)}
.gp .card .lnk{margin-top:auto;font-size:13px;align-self:flex-start}
.gp a.card:hover{background:var(--c);color:var(--dark-3)}
.gp a.card:hover .mono,.gp a.card:hover p{color:inherit}
.gp a.card:hover img{filter:brightness(0)}
.layers{margin-top:56px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;border-top:1px solid var(--rule-d)}
.layers div{padding:24px 24px 8px 0;border-right:1px solid var(--rule-d)}
.layers div+div{padding-left:24px}
.layers div:last-child{border-right:0}
.layers .mono{color:var(--green)}
.layers h4{font-size:20px;font-weight:400;margin-top:10px;letter-spacing:-.02em}
.layers p{font-size:14px;color:rgba(255,255,255,.6);margin-top:6px}
/* como trabalhamos */
.pr{list-style:none;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:2px solid var(--ink)}
.pr li{padding:28px 22px 32px;border-right:1px solid var(--rule);transition:background .35s,color .35s}
.pr li:last-child{border-right:0}
.pr .mono{color:var(--green-ink);transition:color .35s}
.pr h3{font-size:22px;font-weight:600;letter-spacing:-.02em;margin-top:14px;line-height:1.2}
.pr p{margin-top:10px;font-size:15px;color:var(--ink-2);transition:color .35s}
.pr li:hover{background:var(--green);color:var(--dark-3)}
.pr li:hover .mono,.pr li:hover p{color:inherit}
.soc-g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;margin-top:56px}
.soc-fig{grid-column:1/9}
.soc-fig.soc-v{grid-column:9/13}
.soc-fig img{width:100%;aspect-ratio:3/2;object-fit:cover;object-position:50% 30%}
.soc-fig.soc-v img{aspect-ratio:auto;height:calc(100% - 30px);object-position:50% 35%}
.soc-fig figcaption{margin-top:12px;color:var(--ink-3)}
/* time */
.tm{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px}
.tm-a{grid-column:1/6;position:relative}
.tm-b{grid-column:6/13;display:grid;gap:24px}
.tm img{width:100%;height:100%;object-fit:cover}
.tm-a img{aspect-ratio:auto;height:calc(100% - 30px);object-position:50% 40%}
.tm-b img{aspect-ratio:16/9;object-position:50% 35%}
.tm figcaption{margin-top:10px;color:var(--ink-3)}
.dir{list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.dir li{border-top:2px solid var(--ink);padding-top:28px;display:flex;flex-direction:column}
.dir-av{width:112px;height:112px;overflow:hidden;display:grid;place-items:center;background:var(--dark);color:var(--green);font-weight:600;font-size:22px;letter-spacing:-.02em;margin-bottom:24px;clip-path:polygon(0 0,100% 0,100% calc(100% - 14px),calc(100% - 14px) 100%,0 100%)}
.dir-av img{width:100%;height:100%;object-fit:cover}
.dir .mono{color:var(--green-ink)}
.dir h3{font-size:clamp(1.4rem,2vw,1.75rem);font-weight:600;letter-spacing:-.02em;margin:8px 0 12px}
.dir p{color:var(--ink-2);font-size:16px;line-height:1.6;flex:1}
.dir-l{display:flex;flex-wrap:wrap;gap:12px 24px;margin-top:20px}.dir .lnk{color:var(--ink)}
@media (max-width:900px){.dir{grid-template-columns:1fr;gap:40px}}
.gr{list-style:none;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;margin-top:56px}
.gr li{border-top:1px solid var(--rule);padding-top:22px}
.gr .v{font-size:clamp(2rem,3.2vw,2.8rem);letter-spacing:-.05em;font-weight:300;line-height:1}
.gr h3{font-size:20px;font-weight:600;margin-top:12px;letter-spacing:-.02em}
.gr p{margin-top:8px;color:var(--ink-2);font-size:15px}
/* vagas */
.fp{background:var(--dark-3);color:var(--white);position:relative;overflow:hidden}
.fp::before{content:"";position:absolute;left:0;top:0;bottom:0;width:6px;background:var(--green)}
.fp-g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:start}
.fp-l{grid-column:1/7}
.fp-l .mono{color:var(--green)}
.fp-l h2{margin-top:20px}
.fp-l h2 b{color:var(--green)}
.fp-l > p{margin-top:22px;font-size:18px;color:rgba(255,255,255,.82);max-width:46ch}
.traits{display:flex;flex-wrap:wrap;gap:8px;margin-top:24px}
.traits span{border:1px solid var(--green);color:var(--green);padding:8px 14px;border-radius:999px;font-size:14px;font-weight:500;transition:background .25s,color .25s}
.traits span:hover{background:var(--green);color:var(--dark-3)}
.fp-l ul.find{list-style:none;margin-top:36px;border-top:1px solid var(--rule-d)}
.fp-l ul.find li{padding:13px 0;border-bottom:1px solid var(--rule-d);font-size:15px;color:rgba(255,255,255,.85);display:flex;gap:14px}
.fp-l ul.find .mono{color:rgba(255,255,255,.45);min-width:28px}
.fp-card{grid-column:8/13;background:var(--green);color:var(--dark-3);padding:clamp(28px,3.5vw,44px);display:flex;flex-direction:column;gap:14px}
.fp-card .mono{opacity:.75}
.fp-card h3{font-size:clamp(1.8rem,3vw,2.4rem);font-weight:300;letter-spacing:-.03em;line-height:1.1}
.fp-card h3 b{font-weight:600}
.fp-card p{font-size:16px}
.fp-card .btn{margin-top:10px;width:100%}
.fp-card small{font-size:13px;opacity:.8}
/* cta duplo */
.two{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid var(--rule);border-left:1px solid var(--rule)}
.two a{display:flex;flex-direction:column;gap:12px;padding:clamp(28px,4vw,48px);border-right:1px solid var(--rule);border-bottom:1px solid var(--rule);transition:background .3s,color .3s;min-height:240px}
.two .mono{color:var(--ink-3)}
.two h3{font-size:clamp(1.6rem,2.8vw,2.4rem);font-weight:300;letter-spacing:-.03em;line-height:1.1}
.two h3 b{font-weight:600}
.two .lnk{margin-top:auto;align-self:flex-start}
.two a:hover{background:var(--ink);color:var(--white)}
.two a:hover .mono{color:var(--green)}
@media (max-width:900px){
  .qh-top,.mf,.gp-intro,.tm,.fp-g{grid-template-columns:1fr}
  .qh-top>*,.mf>*,.gp-intro>*,.tm>*,.fp-g>*{grid-column:1/-1!important}
  .qh-r{margin-top:20px}
  .qh figure img{aspect-ratio:4/3}
  .mf .txt{margin-top:24px}
  .nums{grid-template-columns:1fr 1fr;margin-top:56px}
  .nums li,.nums li:not(:nth-child(4n+1)){padding:22px 14px 22px 0;border-right:0}
  .nums li:nth-child(2n){padding-left:14px;border-left:1px solid var(--rule)}
  .gp{grid-template-columns:1fr 1fr}
  .layers{grid-template-columns:1fr}
  .layers div,.layers div+div{padding:20px 0;border-right:0;border-bottom:1px solid var(--rule-d)}
  .pr{grid-template-columns:1fr 1fr}
  .pr li{border-bottom:1px solid var(--rule)}
  .pr li:nth-child(2n){border-right:0}
  .soc-g{grid-template-columns:1fr}
  .soc-fig,.soc-fig.soc-v{grid-column:1/-1}
  .soc-fig img{aspect-ratio:16/9}
  .soc-fig.soc-v img{aspect-ratio:4/5;height:auto}
  .tm-a img{aspect-ratio:4/5;height:auto}
  .tm-b{margin-top:8px}
  .gr{grid-template-columns:1fr}
  .fp-card{margin-top:40px}
}
@media (max-width:560px){
  .qh-r .acts .btn{width:100%}
  .gp{grid-template-columns:1fr}
  .gp .card{min-height:0}
  .pr{grid-template-columns:1fr}
  .pr li{border-right:0}
  .two{grid-template-columns:1fr}
  .two a{min-height:0}
}
@media (hover:none){.pr li:hover{background:none;color:inherit}.pr li:hover .mono{color:var(--green-ink)}}
'''

NUMS=[('300','clientes'),('20 mil','dispositivos protegidos'),('R$ 50 bi','em proteção'),('15 mil','pessoas treinadas'),('70','projetos de adequação à LGPD'),('50','PESI entregues'),('150','certificações no time'),('3 mil','ameaças neutralizadas')]

GRUPO=[
 ('#9EFF00','introduce-full-white.svg','Introduce','Cibersegurança','SOC próprio, GRC, vCISO e cinco jornadas de segurança, da operação ao conselho.',H+'#jornadas','Ver as jornadas',False),
 ('#4FC3F7','grupo/supreme.png','Supreme','Cloud','Cloud para crescer: migração para a nuvem, backup em nuvem e sustentação de ambientes Microsoft.','https://www.supreme.inf.br/','Conhecer a Supreme',True),
 ('#B57AFF','grupo/guardioes-digitais.png','Guardiões Digitais','Ecossistema de educação','Comunidade com mais de 1.500 especialistas, linha de frente na cibersegurança brasileira, com encontros, podcast e conteúdo.','https://guardioesdigitais.com.br/','Conhecer a comunidade',True),
 ('#FFA54D','grupo/boardsafe.png','BoardSafe','Plataforma de governança com IA','Tecnologia para a governança chegar ao board com dados, políticas e evidências.','https://boardsafe.com.br/','Conhecer a BoardSafe',True),
]

def gcard(c):
    col,logo,n,role,p,href,lnk,ext=c
    src='media/logos/'+logo
    inner=f'<img src="{src}" alt="{n}"><span class="mono">{role}</span><h3>{n}</h3><p>{p}</p>'
    if href:
        tgt=' target="_blank" rel="noopener"' if ext else ''
        arrow='&#8599;' if ext else '&rarr;'
        return f'<li><a class="card" href="{href}"{tgt} style="--c:{col}">{inner}<span class="lnk">{lnk} <span aria-hidden="true">{arrow}</span></span></a></li>'
    return f'<li><div class="card" style="--c:{col}">{inner}</div></li>'

def page():
    css=BASE_CSS+Q_CSS+NAV_CSS
    nums=''.join(f'<li><div class="v"><sup>+</sup>{a}</div><span class="mono">{b}</span></li>' for a,b in NUMS)
    gp=''.join(gcard(c) for c in GRUPO)
    return f'''{HEAD.format(title="Quem somos · Introduce",desc="A Introduce é a empresa de cibersegurança do Grupo Introduce. Propósito, grupo, time e vagas.")}<style>{css}</style>

{header('quem', H+'#diagnostico')}

<section class="qh">
  <div class="wrap">
    <span class="mono eb">Quem somos · Grupo Introduce</span>
    <div class="qh-top">
      <h1>Construímos histórias de crescimento <b>com pessoas e tecnologia.</b></h1>
      <div class="qh-r">
        <p>Somos a empresa de cibersegurança do Grupo Introduce. Trabalhamos do front ao board: da operação que precisa ficar de pé ao conselho que precisa de uma resposta.</p>
        <div class="acts">
          <a href="#grupo" class="btn btn-g">Conhecer o grupo</a>
          <a href="#faca-parte" class="btn btn-o">Trabalhe conosco</a>
        </div>
      </div>
    </div>
    <figure>
      <img src="media/equipe-stand.jpg" alt="Time da Introduce comemorando no stand da empresa, com bandeiras Segurança é a base de tudo e Guardiões Digitais">
      <figcaption class="mono">Time Introduce · stand Introduce e Guardiões Digitais</figcaption>
    </figure>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Propósito</span><h2>Para negócios em crescimento, <b>a segurança é a base de tudo.</b></h2></div>
    <div class="mf rv">
      <blockquote>Construir histórias de crescimento de pessoas e negócios <b>através da tecnologia.</b></blockquote>
      <div class="txt">
        <p>É só com segurança que uma empresa tem tranquilidade para focar no próprio crescimento, protege seus ativos mais importantes e mantém a confiança de quem compartilha dados com ela.</p>
        <p>Por isso criamos uma abordagem própria, que combina conhecimento técnico, jurídico e de negócio, e desenhamos cada jornada conforme a maturidade digital de cada empresa.</p>
        <p>Primeiro entendemos o negócio, depois recomendamos tecnologia.</p>
        <p>Com sede em Caxias do Sul, na Serra Gaúcha, atendemos empresas do Rio Grande do Sul e de Santa Catarina, do SOC próprio ao conselho.</p>
      </div>
    </div>
    <ul class="nums rv" aria-label="Introduce em números">{nums}</ul>
  </div>
</section>

<section class="sec" id="diretoria" style="background:var(--white)">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Diretoria</span><h2>Quem conduz <b>a Introduce.</b></h2></div>
    <ul class="dir rv">
      <li><span class="dir-av"><img src="media/time/dir-esdras.jpg" alt="Esdras Moreira" width="240" height="240" loading="lazy"></span><span class="mono">CEO</span><h3>Esdras Moreira</h3><p>Conduz a visão de negócio da Introduce e a conversa com diretorias e conselhos.</p><div class="dir-l"><a class="lnk" href="https://www.youtube.com/watch?v=hc4tpWXaG7A" target="_blank" rel="noopener">Podcast · Segurança na era da IA <span aria-hidden="true">&#8599;</span></a><a class="lnk" href="https://www.linkedin.com/in/esdras-moreira/" target="_blank" rel="noopener">LinkedIn <span aria-hidden="true">&#8599;</span></a></div></li>
      <li><span class="dir-av"><img src="media/time/dir-mauricio.jpg" alt="Maurício Gimenes" width="240" height="240" loading="lazy"></span><span class="mono">CSO</span><h3>Maurício Gimenes</h3><p>Cuida do relacionamento com os clientes e da comunidade Guardiões Digitais.</p><div class="dir-l"><a class="lnk" href="https://www.youtube.com/watch?v=pewa4owkwSY" target="_blank" rel="noopener">Podcast · Cibersegurança para o board <span aria-hidden="true">&#8599;</span></a><a class="lnk" href="https://www.linkedin.com/in/mauriciogimenesoficial/" target="_blank" rel="noopener">LinkedIn <span aria-hidden="true">&#8599;</span></a></div></li>
      <li><span class="dir-av"><img src="media/time/dir-brayan.jpg" alt="Brayan Poloni" width="240" height="240" loading="lazy"></span><span class="mono">CISO</span><h3>Brayan Poloni</h3><p>Lidera a frente técnica de segurança da Introduce, com mais de uma década à frente de equipes de segurança.</p><div class="dir-l"><a class="lnk" href="https://www.youtube.com/watch?v=DZZt_1WONDI" target="_blank" rel="noopener">GD Talks · Next Gen SOC <span aria-hidden="true">&#8599;</span></a><a class="lnk" href="https://www.linkedin.com/in/brayanpoloni/" target="_blank" rel="noopener">LinkedIn <span aria-hidden="true">&#8599;</span></a></div></li>
    </ul>
  </div>
</section>

<section class="sec dark" id="grupo">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Grupo Introduce</span><h2>Quatro empresas. <b>Um parceiro para crescer.</b></h2></div>
    <div class="gp-intro rv"><p>Cibersegurança, cloud, educação e governança reunidas para acompanhar o negócio em cada fase do crescimento, com a mesma visão de segurança.</p></div>
    <ul class="gp rv">{gp}</ul>
    <div class="layers rv">
      <div><span class="mono">Front · Operação</span><h4>Infraestrutura e proteção</h4><p>Supreme e Introduce</p></div>
      <div><span class="mono">Pessoas · Cultura</span><h4>Educação e comunidade</h4><p>Guardiões Digitais</p></div>
      <div><span class="mono">Board · Governança</span><h4>Risco, evidência e decisão</h4><p>Introduce e BoardSafe</p></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Como trabalhamos</span><h2>Cibersegurança com <b>espírito consultivo.</b></h2></div>
    <ol class="pr rv">
      <li><span class="mono">01</span><h3>Primeiro o negócio</h3><p>Entendemos a operação e os objetivos antes de recomendar qualquer tecnologia.</p></li>
      <li><span class="mono">02</span><h3>Dentro da operação</h3><p>SOC próprio, com sala física e time dedicado acompanhando o seu ambiente.</p></li>
      <li><span class="mono">03</span><h3>Linguagem do negócio</h3><p>Traduzimos risco técnico em decisão para a diretoria e o conselho.</p></li>
      <li><span class="mono">04</span><h3>Gente que acompanha</h3><p>Toda jornada tem gerente de projeto, Customer Success e gestão de mudanças.</p></li>
    </ol>
    <div class="soc-g rv">
      <figure class="soc-fig"><img src="media/soc-sala.jpg" alt="Analistas trabalhando no SOC da Introduce, com painéis de monitoramento na parede" loading="lazy"><figcaption class="mono">SOC Introduce · sala física e time dedicado</figcaption></figure>
      <figure class="soc-fig soc-v"><img src="media/soc-monitores.jpg" alt="Painéis de monitoramento acesos na parede do SOC da Introduce" loading="lazy"><figcaption class="mono">Monitoramento 24×7</figcaption></figure>
    </div>
    <div class="certs-h rv"><h3>Time certificado</h3><span class="mono">Governança · Segurança ofensiva · IA</span></div>
    {CERTS}
  </div>
</section>

<section class="sec" id="time" style="background:var(--white)">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Histórias de crescimento · Time</span><h2>Quem protege os clientes <b>também cresce aqui.</b></h2></div>
    <div class="tm rv">
      <figure class="tm-a"><img src="media/equipe-caldeira.jpg" alt="Time da Introduce em roda, de braços erguidos, comemorando no Campus Caldeira" loading="lazy"><figcaption class="mono">Time Introduce · Campus Caldeira, Porto Alegre</figcaption></figure>
      <div class="tm-b">
        <figure><img src="media/time-guardioes.jpg" alt="Time da Introduce no palco do 6º Encontro dos Guardiões Digitais" loading="lazy"><figcaption class="mono">6º Encontro dos Guardiões Digitais</figcaption></figure>
        <figure><img src="media/time-palco.jpg" alt="Especialista da Introduce palestrando no 6º Encontro dos Guardiões Digitais" loading="lazy"><figcaption class="mono">Palestra no 6º Encontro dos Guardiões Digitais</figcaption></figure>
      </div>
    </div>
    <ul class="gr rv">
      <li><div class="v">+150</div><h3>Certificações no time</h3><p>Governança, segurança ofensiva e IA, incluindo ISO 27001 Lead Auditor, OSCP e ISO/IEC 42001.</p></li>
      <li><div class="v">+1.500</div><h3>Especialistas por perto</h3><p>Quem trabalha aqui convive com a comunidade Guardiões Digitais, linha de frente na cibersegurança brasileira.</p></li>
    </ul>
  </div>
</section>

<section class="sec fp" id="faca-parte">
  <div class="wrap fp-g">
    <div class="fp-l rv">
      <span class="mono">Trabalhe conosco</span>
      <h2>Quer construir histórias de crescimento <b>com a gente?</b></h2>
      <p>Procuramos gente que gosta de aprender rápido, resolver problema real e explicar segurança para quem não é da área.</p>
      <span class="mono" style="display:block;margin-top:28px;color:rgba(255,255,255,.6)">Nossos valores</span><div class="traits" aria-label="Nossos valores" style="margin-top:12px"><span>Buscamos clareza</span><span>Coerência e autenticidade</span><span>Evoluímos com o processo</span><span>Reconhecimento e valorização</span><span>Bora lá sem barreiras</span></div>
      <ul class="find">
        <li><span class="mono">01</span>SOC próprio e projetos para mais de 300 clientes.</li>
        <li><span class="mono">02</span>Time certificado em governança, segurança ofensiva e IA.</li>
        <li><span class="mono">03</span>Comunidade Guardiões Digitais, encontros e palco.</li>
        <li><span class="mono">04</span>Trabalho do front ao board, da operação ao conselho.</li>
      </ul>
    </div>
    <div class="fp-card rv">
      <span class="mono">Vagas abertas</span>
      <h3>Veja as oportunidades <b>no nosso portal.</b></h3>
      <p>Lá você confere as vagas abertas e se candidata em poucos minutos.</p>
      <a href="{VAGAS}" target="_blank" rel="noopener" class="btn btn-k">Ver vagas abertas <span aria-hidden="true">&#8599;</span></a>
      <small>Não encontrou a sua vaga? Cadastre o currículo no mesmo portal.</small>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="two rv">
      <a href="{H}#diagnostico"><span class="mono">Para empresas</span><h3>Fale com <b>um especialista.</b></h3><p>Conte o que precisa resolver e receba a resposta no WhatsApp em até 5 minutos.</p><span class="lnk">Falar com um especialista <span aria-hidden="true">&rarr;</span></span></a>
      <a href="{VAGAS}" target="_blank" rel="noopener"><span class="mono">Para talentos</span><h3>Trabalhe <b>conosco.</b></h3><p>Confira as vagas abertas e cadastre o currículo no nosso portal.</p><span class="lnk">Ver vagas <span aria-hidden="true">&#8599;</span></span></a>
    </div>
  </div>
</section>

{FOOTER}

<script>
{JS_COMMON}
</script>
'''
