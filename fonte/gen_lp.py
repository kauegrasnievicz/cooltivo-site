from gen_common import *
import json
import conv

WA='5554981212173'

LP_CSS='''
/* ===== landing pages de mídia ===== */
.lp-h{position:sticky;top:0;z-index:40;background:var(--dark);border-bottom:1px solid var(--rule-d)}
.lp-h .wrap{display:flex;align-items:center;justify-content:space-between;min-height:68px;gap:16px}
.lp-h img{height:26px;width:auto}
.lp-h .btn{min-height:44px}
.lph{background:var(--dark-3);color:var(--white);overflow:hidden}
.lph .wrap{padding-top:clamp(48px,7vw,104px);padding-bottom:clamp(48px,6vw,88px);display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:center}
.lph-t{grid-column:1/8}
.lph .eb{color:var(--green);display:block;margin-bottom:22px}
.lph h1{font-size:clamp(2.3rem,4.4vw,4rem);line-height:1.04;max-width:20ch}
.lph h1 b{color:var(--green)}
.lph-t>p{font-size:clamp(17px,1.5vw,19px);color:rgba(255,255,255,.84);margin-top:22px;max-width:52ch}
.lph .acts{display:flex;gap:12px;flex-wrap:wrap;margin-top:30px}
.lph-m{grid-column:8/13;position:relative}
.lph-m img{width:100%;aspect-ratio:4/5;object-fit:cover;clip-path:polygon(0 0,100% 0,100% calc(100% - 28px),calc(100% - 28px) 100%,0 100%)}
.lph-m figcaption{position:absolute;left:16px;bottom:16px;background:var(--dark);color:var(--white);padding:10px 14px;font-size:12px}
.lph-m figcaption b{color:var(--green);font-weight:500}
.lpk{list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;margin-top:40px;border-top:1px solid var(--rule-d)}
.lpk li{padding:20px 20px 0 0}
.lpk li+li{padding-left:20px;border-left:1px solid var(--rule-d)}
.lpk .v{font-size:clamp(1.8rem,2.6vw,2.4rem);font-weight:600;letter-spacing:-.03em;color:var(--white)}
.lpk .v sup{font-size:.5em;color:var(--green);vertical-align:.7em;margin-right:2px}
.lpk .mono{color:rgba(255,255,255,.6);display:block;margin-top:4px}
.btn-wa{background:transparent;color:var(--white);border:1px solid rgba(255,255,255,.4);display:inline-flex;align-items:center;gap:10px}
.btn-wa svg{width:18px;height:18px}
.btn-wa:hover{border-color:var(--green);color:var(--green)}
.lpl{background:var(--white);border-bottom:1px solid var(--rule)}
.lpl .wrap{display:flex;align-items:center;gap:clamp(24px,4vw,56px);min-height:112px;flex-wrap:wrap;padding-top:20px;padding-bottom:20px}
.lpl .mono{color:var(--ink-3);flex:none}
.lpl ul{list-style:none;display:flex;align-items:center;gap:clamp(24px,4vw,56px);flex-wrap:wrap}
.lpl img{max-height:34px;max-width:120px;width:auto;object-fit:contain;filter:grayscale(1);opacity:.75}
.lpp{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px}
.lpp-h{grid-column:1/6}
.lpp-h h2{font-size:clamp(1.9rem,3.4vw,3rem)}
.lpp-h p{margin-top:18px;color:var(--ink-2);font-size:17px}
.lpp ul{grid-column:7/13;list-style:none;border-top:2px solid var(--ink)}
.lpp li{padding:20px 0 20px 36px;border-bottom:1px solid var(--rule);position:relative;font-size:18px;line-height:1.45}
.lpp li::before{content:"";position:absolute;left:0;top:28px;width:14px;height:2px;background:var(--ink)}
.lpp .bridge{grid-column:7/13;margin-top:20px;font-size:18px;font-weight:600;padding-left:16px;border-left:3px solid var(--green)}
.lpe{list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.lpe li{background:var(--white);padding:26px 24px;border-top:3px solid var(--c,var(--green))}
.lpe h3{font-size:1.15rem;font-weight:600;letter-spacing:-.01em}
.lpe p{color:var(--ink-2);font-size:15.5px;line-height:1.55;margin-top:8px}
.lpe-x{margin-top:28px;display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.lpe-x .mono{margin-right:8px;color:var(--ink-3)}
.lpe-x span.t{background:var(--white);border:1px solid var(--rule);padding:6px 12px;font-size:13px}
.lpc{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:start}
.lpc .st-media{grid-column:1/8}
.lpc-t{grid-column:8/13}
.lpc-t .ch-logo{margin-bottom:20px}
.lpc-t blockquote{font-size:clamp(1.25rem,1.9vw,1.6rem);line-height:1.3;letter-spacing:-.02em;font-weight:300;color:var(--white)}
.lpc-t blockquote::before{content:"“";color:var(--green);font-weight:600}
.lpc-t cite{display:block;margin-top:16px;font-style:normal;font-size:14px;color:rgba(255,255,255,.7)}
.lpc-t cite b{color:var(--white);display:block;font-weight:600}
.lpc-f{list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:28px;border-top:1px solid var(--rule-d)}
.lpc-f li{padding-top:14px}
.lpc-f b{display:block;font-size:1.4rem;font-weight:600;color:var(--green);letter-spacing:-.02em}
.lpc-f span{font-size:13px;color:rgba(255,255,255,.65);line-height:1.4;display:block;margin-top:4px}
.lpc2{list-style:none;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:56px}
.lpc2 li{border:1px solid var(--rule-d);padding:24px;display:flex;gap:20px;align-items:flex-start}
.lpc2 .ch-logo{flex:none}
.lpc2 q{display:block;color:var(--white);font-size:17px;line-height:1.45}
.lpc2 small{display:block;margin-top:12px;color:rgba(255,255,255,.6);font-size:13px}
.lpc2 ul{list-style:none;margin-top:4px}
.lpc2 ul li{border:0;padding:0;display:block;color:rgba(255,255,255,.78);font-size:15px;line-height:1.5}
.lpc2 h3{color:var(--white);font-size:1.1rem;font-weight:600;margin-bottom:8px}
.lps{list-style:none;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:2px solid var(--ink)}
.lps li{padding:26px 22px 6px 0}
.lps li+li{padding-left:22px;border-left:1px solid var(--rule)}
.lps .mono{color:var(--green-ink)}
.lps h3{font-size:1.2rem;font-weight:600;margin:10px 0 8px;letter-spacing:-.01em}
.lps p{color:var(--ink-2);font-size:15.5px;line-height:1.55}
.lpa{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:stretch}
.lpa-p{grid-column:1/6;background:var(--white);padding:28px;display:flex;gap:22px;align-items:flex-start}
.lpa-p img{width:112px;height:112px;object-fit:cover;flex:none;clip-path:polygon(0 0,100% 0,100% calc(100% - 14px),calc(100% - 14px) 100%,0 100%)}
.lpa-p .mono{color:var(--green-ink)}
.lpa-p h3{font-size:1.4rem;font-weight:600;letter-spacing:-.02em;margin:6px 0 8px}
.lpa-p p{color:var(--ink-2);font-size:15.5px;line-height:1.55}
.lpa-p .lnk{margin-top:14px;display:inline-flex;color:var(--ink)}
.lpa-f{grid-column:6/13;position:relative;margin:0;min-height:280px;overflow:hidden}
.lpa-f img{position:absolute;inset:0;width:100%;height:100%!important;object-fit:cover}
.lpa-f figcaption{position:absolute;left:16px;bottom:16px;background:var(--dark);color:var(--white);padding:8px 12px;font-size:12px}
.lpa-c{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:8px;margin-top:8px;align-items:center}
.lpa-c .mono{margin-right:8px;color:var(--ink-3)}
.lpa-c span.t{border:1px solid var(--rule);padding:6px 12px;font-size:13px;background:var(--white)}
.lpq{max-width:860px}
.lpq details{border-bottom:1px solid var(--rule)}
.lpq details:first-child{border-top:2px solid var(--ink)}
.lpq summary{list-style:none;cursor:pointer;padding:22px 40px 22px 0;font-size:18px;font-weight:600;position:relative}
.lpq summary::-webkit-details-marker{display:none}
.lpq summary::after{content:"+";position:absolute;right:4px;top:18px;font-size:24px;font-weight:300;transition:transform .2s}
.lpq details[open] summary::after{transform:rotate(45deg)}
.lpq details p{padding:0 0 22px;color:var(--ink-2);font-size:16px;line-height:1.6;max-width:68ch}
.lpf{background:var(--dark-3);color:var(--white)}
.lpf .wrap{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:start}
.lpf-l{grid-column:1/6}
.lpf-l .eb{color:var(--green);display:block;margin-bottom:18px}
.lpf-l h2{font-size:clamp(2rem,3.6vw,3.2rem)}
.lpf-l h2 b{color:var(--green)}
.lpf-l>p{margin-top:18px;color:rgba(255,255,255,.8);font-size:17px}
.lpf-l ul{list-style:none;margin-top:28px;border-top:1px solid var(--rule-d)}
.lpf-l ul li{padding:14px 0 14px 28px;border-bottom:1px solid var(--rule-d);position:relative;color:rgba(255,255,255,.85);font-size:16px}
.lpf-l ul li::before{content:"";position:absolute;left:0;top:22px;width:12px;height:2px;background:var(--green)}
.lpf-l .btn-wa{margin-top:28px}
.lpf .dg-f{grid-column:7/13;color:var(--ink)}
.lpf .ok{grid-column:7/13;background:var(--white);color:var(--ink);padding:40px}
.lp-ft{background:var(--dark);color:rgba(255,255,255,.6);font-size:14px}
.lp-ft .wrap{display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap;min-height:96px;padding-top:24px;padding-bottom:24px}
.lp-ft img{height:22px;width:auto}
.lp-ft a:hover{color:var(--white)}
.lp-bar{display:none}
@media (max-width:900px){
  .lph .wrap,.lpp,.lpc,.lpa,.lpf .wrap{grid-template-columns:1fr}
  .lph .wrap>*,.lpp>*,.lpc>*,.lpa>*,.lpf .wrap>*{grid-column:1/-1!important}
  .lph-m{order:-1;max-width:420px}
  .lph-m img{aspect-ratio:16/10}
  .lpe{grid-template-columns:1fr 1fr}
  .lps{grid-template-columns:1fr 1fr}
  .lps li:nth-child(3){padding-left:0;border-left:0}
  .lpc2{grid-template-columns:1fr}
  .lpf .dg-f{margin-top:32px}
}
@media (max-width:560px){
  .lp-h .btn{display:none}
  .lph-m{display:none}
  .lpk{grid-template-columns:1fr 1fr 1fr}
  .lpk li,.lpk li+li{padding:16px 8px 0 0;border-left:0}
  .lpk .v{font-size:1.5rem}
  .lph .acts .btn{width:100%;justify-content:center}
  .lpe,.lps{grid-template-columns:1fr}
  .lps li,.lps li+li{padding:22px 0 6px;border-left:0}
  .lps li+li{border-top:1px solid var(--rule)}
  .lpc-f{grid-template-columns:1fr 1fr 1fr}
  .lpa-p{flex-direction:column}
  .lpc2 li{flex-direction:column}
  .lp-bar{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:50;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:var(--dark);border-top:1px solid var(--rule-d);gap:8px;transform:translateY(110%);transition:transform .3s}
  .lp-bar.on{transform:none}
  .lp-bar .btn{flex:1;justify-content:center;min-height:48px}
  .lp-bar .btn-wa{flex:none;padding:0 14px}
  body{padding-bottom:0}
}
'''

WA_SVG='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.1-.1-.2-1.1-1.5-1.1-2.9s.7-2.1 1-2.4c.3-.3.6-.3.8-.3h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.4.6-.4.4c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.6.3.1.2.1.7-.1 1.2z"/></svg>'
PLAY='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15l13-7.5z"/></svg>'

def wa(msg):
    from urllib.parse import quote
    return f'https://wa.me/{WA}?text={quote(msg)}'

LPS=[
dict(slug='soc-24x7',key='soc',ck='soc',col='#005BFF',
  title='SOC 24×7 e MDR para empresas do RS e SC',
  desc='SOC próprio com Sophos MDR, CSIRT com forense digital e relatórios para a diretoria. Fale com um especialista da Introduce.',
  eb='SOC 24×7 · MDR · Resposta a incidentes',
  h1='Seu ambiente monitorado 24×7 <b>por um time que responde.</b>',
  lede='SOC próprio com Sophos MDR e CSIRT com forense digital, para a sua equipe cuidar do estratégico enquanto alguém olha o ambiente o tempo todo.',
  cta='Falar com um especialista em SOC',
  wamsg='Olá! Vim pela página de SOC 24×7 da Introduce e quero falar com um especialista.',
  hero=('soc-sala.jpg','Analistas no SOC da Introduce','SOC Introduce · <b>sala física e time dedicado</b>'),
  kpis=[('20 mil','dispositivos protegidos'),('300','clientes'),('150','certificações no time')],
  logos=['grupo-savar','hed','3s-corp','alfa-transportes','redebrasil','tesc'],
  pain_h='Se alguma dessas cenas é familiar, <b>vale a conversa.</b>',
  pain_p='Detecção e resposta não podem depender do horário comercial nem de três fornecedores diferentes.',
  pains=['Sexta à noite, a fila de alertas sobe e ninguém está olhando.',
         'As ferramentas geram alerta demais e investigação de menos.',
         'Um incidente pode estar acontecendo agora e levar meses para ser descoberto.',
         'Não existe um plano testado para as primeiras horas de um ataque.'],
  bridge='Com o ambiente vigiado o tempo todo, o seu time volta a cuidar do que faz a empresa crescer.',
  ent_h='O que entra <b>no SOC da Introduce.</b>',
  ent=[('Monitoramento 24×7','Eventos do ambiente acompanhados por um time da própria Introduce, inclusive fora do horário da sua equipe.'),
       ('Detecção e resposta gerenciada','Sophos MDR com triagem, investigação e contenção de ameaças em tempo real.'),
       ('CSIRT com forense digital','Time de resposta a incidentes para conter, investigar e recuperar quando algo acontece.'),
       ('Gestão de vulnerabilidades','Análise e correção contínua com Acronis RMM e Vicarius, priorizada pelo risco.'),
       ('Marca e vazamento de dados','Monitoramento com Axur do que aparece sobre a empresa fora do seu ambiente.'),
       ('Relatórios executivos','O que aconteceu, o que foi feito e o que vem a seguir, em linguagem que a diretoria entende.')],
  tags=('Tecnologias',['Sophos MDR','SIEM','Acronis RMM','Vicarius','Axur','Framework NIST']),
  case=dict(slug='grupo-savar',logo='grupo-savar.png',name='Grupo Savar',video=('case-savar.mp4','v2-savar.jpg','7:33'),
       h='Mais de 3 mil ataques neutralizados nos primeiros 15 dias.',
       q='Nós éramos muito voltados ao técnico; precisávamos evoluir o nível da segurança da informação do Grupo Savar.',
       who=('Gustavo Filomena','Gerente de TI, Grupo Savar'),
       facts=[('34','unidades monitoradas'),('+900','colaboradores'),('24×7','SOC com Sophos MDR')]),
  case2=[dict(logo='hed.png',name='Hospital Ernesto Dornelles',q='O principal propósito do hospital é salvar vidas. Assim, a segurança é um elemento essencial para a continuidade dos negócios, para a qualidade assistencial e para a proteção dos pacientes.',who='Luis Goulart, Gerente de TI'),
         dict(logo='3s-corp.png',name='Grupo 3S Corp',h='Mais de 8 anos de parceria',items=['Introduce como extensão do time interno.','SOC com Blue Team em implantação.','Segurança desde o projeto, das unidades às aplicações de IA.'])],
  steps=[('Conversa com um especialista','Você conta como está o ambiente e o que preocupa hoje.'),
         ('Diagnóstico pelo NIST','Mapeamos o que está exposto e o que precisa vir primeiro.'),
         ('Implantação','SIEM, Sophos MDR e plano de resposta, com gerente de projeto e controle de cada mudança.'),
         ('Operação 24×7','SOC monitorando, CSIRT pronto para responder e relatório recorrente para a diretoria.')],
  lead=dict(img='dir-brayan.jpg',role='CISO',name='Brayan Poloni',p='Lidera a frente técnica de segurança da Introduce, com mais de uma década à frente de equipes de segurança.',
       link=('https://www.youtube.com/watch?v=DZZt_1WONDI','Assistir: GD Talks · Next Gen SOC')),
  auth_img=('soc-monitores.jpg','Monitoramento 24×7 no SOC da Introduce'),
  certs=['OSCP','CEH Practical','CompTIA PenTest+','eCPPT','ISO 27001 Lead Auditor','CSIRT'],
  faq=[('Vocês atendem incidente em andamento?','Sim. O CSIRT atua na contenção, na investigação forense e na recuperação. Se for agora, chame no WhatsApp para um atendimento imediato.'),
       ('Preciso ter SIEM para começar?','Não. A implantação do SIEM e das tecnologias de SOC faz parte do projeto.'),
       ('O SOC substitui o meu time de segurança?','Não precisa substituir. O SOC cobre o 24×7 e a resposta, e o seu time ganha tempo para o que é estratégico.'),
       ('Já tenho ferramentas de segurança. Preciso trocar?','Não necessariamente. O projeto parte do que já existe no seu ambiente e recomenda mudanças só quando fazem sentido.'),
       ('Vocês atendem a minha região?','Atendemos empresas do Rio Grande do Sul e de Santa Catarina, com sede em Caxias do Sul.')],
  sel=['SOC e monitoramento 24×7','Resposta a incidentes','Gestão de vulnerabilidades','Ainda não sei'],
  ph='Ex.: muitos alertas sem triagem, ninguém olhando o ambiente à noite, ferramentas sem integração.',
  why=['Resposta de um especialista em até 5 minutos, no WhatsApp.','Atendimento para empresas do Rio Grande do Sul e de Santa Catarina.','Você sai com os próximos passos, contrate ou não.']),

dict(slug='grc-vciso',key='grc',ck='vciso',col='#FF7C00',
  title='GRC e vCISO: segurança na pauta do conselho',
  desc='vCISO, GRC e governança de IA para transformar risco cibernético em decisão de negócio. Fale com um especialista da Introduce.',
  eb='GRC · vCISO · Governança de IA',
  h1='Leve a segurança para a pauta do conselho <b>com um CISO ao seu lado.</b>',
  lede='vCISO, GRC e governança de IA para transformar risco cibernético em decisão de negócio, com política, plano e evidência que a auditoria aceita.',
  cta='Falar com um especialista em GRC',
  wamsg='Olá! Vim pela página de GRC e vCISO da Introduce e quero falar com um especialista.',
  hero=('time-palco.jpg','Especialista da Introduce palestrando no Encontro dos Guardiões Digitais','Encontro dos Guardiões Digitais · <b>cibersegurança no board</b>'),
  kpis=[('50','planos estratégicos de segurança'),('70','projetos de adequação à LGPD'),('150','certificações no time')],
  logos=['redebrasil','hed','tesc','grupo-savar','lojas-edmil','tramontina'],
  pain_h='Se alguma dessas cenas é sua, <b>vale a conversa.</b>',
  pain_p='Quem responde ao conselho precisa de risco medido, reporte recorrente e evidência pronta.',
  pains=['O conselho pergunta se a empresa está segura e você não tem uma resposta curta.',
         'O orçamento de segurança é discutido como custo, nunca como risco reduzido.',
         'A auditoria pediu evidência e a política está num PDF que ninguém abre.',
         'A empresa precisa de um CISO, mas ainda não comporta um em tempo integral.'],
  bridge='Com risco medido e reporte recorrente, a segurança entra no planejamento do crescimento.',
  ent_h='O que entra <b>na governança.</b>',
  ent=[('vCISO no comitê','Senioridade de CISO conduzindo a segurança e o reporte à diretoria e ao conselho.'),
       ('Avaliação de riscos','Riscos priorizados por impacto no negócio, com base em ISO 27001, NIST e CIS Controls.'),
       ('Políticas e SGSI','Políticas de segurança e implantação do SGSI conforme a ISO 27001, em uso pela operação.'),
       ('Continuidade e resposta','Plano de resposta a incidentes, de continuidade de negócios e de recuperação.'),
       ('Privacidade e IA','DPO as a service, adequação à LGPD e regras claras para o uso de IA.'),
       ('Relatórios executivos','Reporte recorrente para a diretoria, com evidência organizada na plataforma BoardSafe.')],
  tags=('Exigências atendidas',['BACEN','ONA Hospitalar','Auditorias de qualidade','S.A.','M&amp;A','LGPD']),
  case=dict(slug='grupo-redebrasil',logo='redebrasil.png',name='Grupo Redebrasil',video=('case-redebrasil.mp4','v2-redebrasil.jpg','1:08'),
       h='Auditorias dos maiores bancos do país, o ano inteiro.',
       q='A Introduce veio para nos ajudar a estruturar, enxergar os cenários e trazer a melhor solução. É como se fosse um colega de trabalho, não um fornecedor.',
       who=('Marcos Felipe','Coordenador de Segurança da Informação, Grupo Redebrasil'),
       facts=[('~3 mil','funcionários'),('3','frentes integradas'),('vCISO','e GRC contínuos')]),
  case2=[dict(logo=None,name='Clube do Valor',q='A Introduce entrou como uma apoiadora na nossa jornada de negócio.',who='Leonardo Cardoso, CISO'),
         dict(logo='hed.png',name='Hospital Ernesto Dornelles',h='Segurança como pilar da governança',items=['Parceria desde 2016.','Segurança tratada perto do board e do conselho.','R$ 10 mi em soluções e serviços implantados.'])],
  steps=[('Conversa com um especialista','Você conta o cenário, as exigências e o que o conselho cobra hoje.'),
         ('Diagnóstico e riscos','Mapeamos maturidade, riscos e obrigações regulatórias do negócio.'),
         ('Planos e políticas','Políticas, SGSI e planos de continuidade escritos e colocados em prática.'),
         ('Reporte e auditorias','vCISO no comitê, auditorias acompanhadas e relatório recorrente para a diretoria.')],
  lead=dict(img='dir-mauricio.jpg',role='CSO',name='Maurício Gimenes',p='Cuida do relacionamento com os clientes e da comunidade Guardiões Digitais.',
       link=('https://www.youtube.com/watch?v=pewa4owkwSY','Assistir: Cibersegurança para o board')),
  auth_img=('time-guardioes.jpg','Time da Introduce no Encontro dos Guardiões Digitais'),
  certs=['ISO 27001 Lead Auditor','CISO','COBIT 5','ISO/IEC 42001','EXIN Privacy &amp; Data Protection','ISO 27005'],
  faq=[('O vCISO substitui um CISO interno?','Pode substituir ou apoiar. Em empresas sem CISO, o vCISO assume a liderança de segurança no comitê. Onde já existe um, reforça o time com método e reporte ao conselho.'),
       ('Serve para quem vai passar por auditoria, abertura de capital ou M&amp;A?','Sim. Atendemos exigências de BACEN, ONA Hospitalar, auditorias de qualidade, sociedades anônimas e processos de M&amp;A.'),
       ('Vocês ajudam com governança de IA?','Sim. Definimos regras para o uso de IA na empresa e incluímos o tema no reporte ao conselho.'),
       ('Vocês atendem a minha região?','Atendemos empresas do Rio Grande do Sul e de Santa Catarina, com sede em Caxias do Sul.')],
  sel=['vCISO','Reporte ao conselho','Auditoria ou exigência regulatória','LGPD','Governança de IA','Ainda não sei'],
  ph='Ex.: auditoria de cliente marcada, conselho pedindo indicadores, empresa sem CISO.',
  why=['Resposta de um especialista em até 5 minutos, no WhatsApp.','Atendimento para empresas do Rio Grande do Sul e de Santa Catarina.','Você sai com os próximos passos, contrate ou não.']),

dict(slug='iso-27001',key='iso',ck='iso',col='#00E6B4',
  title='Implementação e certificação ISO 27001',
  desc='Da implementação da ISO/IEC 27001:2022 à auditoria de certificação: diagnóstico, SGSI, políticas e evidências. Fale com um especialista.',
  eb='ISO/IEC 27001:2022 · Implementação e certificação',
  h1='Apoiamos a sua empresa da implementação da ISO 27001 <b>até a certificação.</b>',
  lede='A Introduce apoia empresas em toda a jornada de implementação da ISO/IEC 27001:2022, desde o diagnóstico inicial até a auditoria de certificação, por meio de uma abordagem estruturada, estratégica e alinhada aos objetivos do negócio.',
  cta='Falar com um especialista em ISO 27001',
  wamsg='Olá! Vim pela página de ISO 27001 da Introduce e quero falar com um especialista.',
  hero=('equipe-stand.jpg','Time da Introduce no stand','Time Introduce · <b>ISO 27001 Lead Auditor no time</b>'),
  kpis=[('70','projetos de adequação à LGPD'),('50','planos estratégicos de segurança'),('150','certificações no time')],
  logos=['tesc','lojas-edmil','asun','redebrasil','hed','grupo-savar'],
  pain_h='Se alguma dessas cenas é sua, <b>vale a conversa.</b>',
  pain_p='Certificação e adequação começam por saber, com método, onde a empresa está.',
  pains=['Um cliente ou auditor pediu ISO 27001 ou LGPD e a empresa não sabe por onde começar.',
         'Ninguém consegue dizer o nível de maturidade da empresa de forma objetiva.',
         'A política de segurança existe, mas não conversa com a operação.',
         'O último pentest tem item aberto desde o ano passado.'],
  bridge='Com o SGSI em operação, atender cliente e auditor deixa de travar a venda.',
  ent_h='O que entra <b>na preparação.</b>',
  ent=[('Diagnóstico de aderência','Avaliação frente à ISO/IEC 27001:2022, com as lacunas priorizadas para a certificação.'),
       ('Testes de resiliência','Pentest e phishing simulado para medir o que a norma pede na prática.'),
       ('Implantação do SGSI','Sistema de gestão desenhado para a realidade da empresa, com responsáveis definidos.'),
       ('Políticas e procedimentos','Política de segurança e procedimentos que a operação consegue seguir.'),
       ('Plano estratégico de segurança','Roadmap com cronograma e orçamento para fechar cada achado.'),
       ('LGPD e ISO 27701','Adequação à LGPD e gestão de privacidade integradas ao SGSI.')],
  tags=('Normas',['ISO/IEC 27001:2022','ISO 27002','ISO 27701','LGPD']),
  case=None,
  case2=[dict(logo='tesc.png',name='TESC · maior terminal multipropósito do Brasil',h='Assessment ISO/IEC 27001:2022',items=['Testes black box na infraestrutura.','Assessment de conformidade já na versão 2022.','Plano de tratamento e políticas atualizadas, com o board envolvido.']),
         dict(logo='lojas-edmil.png',name='Lojas Edmil · 73 lojas interligadas',h='LGPD e comitê de privacidade',items=['Adequação à LGPD e políticas de segurança.','Comitê de segurança e privacidade estruturado.','Plano de continuidade de negócios em TI.']),
         dict(logo='asun.png',name='Asun',q='A Introduce conseguiu nos mostrar que LGPD é um encontro de pessoas, processos, tecnologia. Negócio, Segurança e Jurídico.',who='Asun')],
  steps=[('Conversa com um especialista','Você conta o objetivo: certificação, exigência de cliente ou adequação à LGPD.'),
         ('Diagnóstico pela norma','Avaliação de maturidade e testes que mostram as lacunas reais.'),
         ('SGSI e políticas','Implantação do sistema de gestão, políticas e planos com dono e prazo.'),
         ('Pronto para a auditoria','Evidências organizadas para o organismo certificador.')],
  lead=dict(img='dir-brayan.jpg',role='CISO',name='Brayan Poloni',p='Lidera a frente técnica de segurança da Introduce, com mais de uma década à frente de equipes de segurança.',link=None),
  auth_img=('equipe-caldeira.jpg','Time da Introduce no Campus Caldeira'),
  certs=['ISO 27001 Lead Auditor','ISO 27002','ISO 27005','ISO 20000 Lead Auditor','EXIN Privacy &amp; Data Protection','EXIN LGPD'],
  faq=[('A Introduce certifica a empresa na ISO 27001?','A certificação é emitida por um organismo acreditado. A Introduce prepara a empresa: diagnóstico, SGSI, políticas e evidências para a auditoria.'),
       ('O projeto segue a versão 2022 da norma?','Sim. O diagnóstico, o SGSI e as evidências já seguem a ISO/IEC 27001:2022, a versão vigente da norma.'),
       ('Precisamos de um time interno de segurança?','Não. O projeto foi desenhado para empresas com times em evolução, e um especialista acompanha cada etapa.'),
       ('Vocês atendem a minha região?','Atendemos empresas do Rio Grande do Sul e de Santa Catarina, com sede em Caxias do Sul.')],
  sel=['Certificação ISO 27001','Exigência de cliente ou auditor','Adequação à LGPD','Ainda não sei'],
  ph='Ex.: cliente pediu ISO 27001 no contrato, auditoria marcada, política desatualizada.',
  why=['Resposta de um especialista em até 5 minutos, no WhatsApp.','Atendimento para empresas do Rio Grande do Sul e de Santa Catarina.','Você sai com os próximos passos, contrate ou não.']),
]

NAMES={'grupo-savar':'Grupo Savar','hed':'Hospital Ernesto Dornelles','3s-corp':'Grupo 3S Corp','alfa-transportes':'Alfa Transportes','redebrasil':'Grupo Redebrasil','tesc':'TESC','lojas-edmil':'Lojas Edmil','tramontina':'Tramontina','asun':'Asun'}
def logo(slug):
    return f'<li><img src="media/logos/clientes/{slug}.png" alt="{NAMES[slug]}" loading="lazy"></li>'

def chip(lg,name):
    return f'<span class="ch-logo"><img src="media/logos/clientes/{lg}" alt="{name}"></span>' if lg else f'<span class="ch-logo"><span class="wm">{name}</span></span>'

def case2(c):
    if c.get('q'):
        body=f'<div><q>{c["q"]}</q><small>{c["who"]}</small></div>'
    else:
        body=f'<div><h3>{c["h"]}</h3><ul>{"".join(f"<li>{i}</li>" for i in c["items"])}</ul><small>{c["name"]}</small></div>'
    return f'<li>{chip(c["logo"],c["name"])}{body}</li>'

TEAM=[('Amanda','amanda'),('Ariagne','ariagne'),('Gabriel','gabriel'),('Maurício','mauricio')]
LP_JS='''
(function(){
  var T=%s,on=document.querySelector('.dg-on');
  if(on){var t=T[Math.floor(Math.random()*T.length)],im=on.querySelector('img');im.src=im.src.replace(/[a-z]+\\.(webp|jpg)$/,t[1]+'.$1');on.querySelector('b').textContent=t[0]}
  var q=new URLSearchParams(location.search);['utm_source','utm_medium','utm_campaign','utm_term','utm_content','gclid','fbclid'].forEach(function(k){var i=document.querySelector('input[name="'+k+'"]');if(i&&q.get(k))i.value=q.get(k)});
  window.dataLayer=window.dataLayer||[];
  document.querySelectorAll('a[href*="wa.me"]').forEach(function(a){a.addEventListener('click',function(){dataLayer.push({event:'lp_whatsapp',lp:'%s'})})});
  var bar=document.querySelector('.lp-bar'),hero=document.querySelector('.lph'),form=document.getElementById('contato');
  if(bar&&hero&&form){var hv=true,fv=false;function u(){bar.classList.toggle('on',!hv&&!fv)}
    new IntersectionObserver(function(e){hv=e[0].isIntersecting;u()}).observe(hero);
    new IntersectionObserver(function(e){fv=e[0].isIntersecting;u()},{threshold:.1}).observe(form);}
})();
'''

def page(L):
    L=dict(L); L['cta']=conv.CV[L['ck']][0]; CA=conv.attrs(L['ck'])
    css=BASE_CSS+LP_CSS
    w=wa(L['wamsg'])
    kpis=''.join(f'<li><div class="v"><sup>+</sup>{a}</div><span class="mono">{b}</span></li>' for a,b in L['kpis'])
    logos=''.join(logo(s) for s in L['logos'])
    pains=''.join(f'<li>{p}</li>' for p in L['pains'])
    ent=''.join(f'<li style="--c:{L["col"]}"><h3>{a}</h3><p>{b}</p></li>' for a,b in L['ent'])
    tg=L['tags']; tags=f'<div class="lpe-x"><span class="mono">{tg[0]}</span>'+''.join(f'<span class="t">{t}</span>' for t in tg[1])+'</div>'
    c=L['case']
    if c:
        v=c['video']
        facts=''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in c['facts'])
        casehtml=f'''<div class="lpc rv">
      <div class="st-media" data-src="media/{v[0]}">
        <img src="media/{v[1]}" alt="Vídeo do case {c['name']}" loading="lazy">
        <button class="st-play" aria-label="Assistir ao case {c['name']}, {v[2]}">{PLAY}<span class="mono">{v[2]}</span></button>
      </div>
      <div class="lpc-t">{chip(c['logo'],c['name'])}<h3 style="color:var(--white);font-size:1.3rem;font-weight:600;margin-bottom:18px">{c['h']}</h3>
        <blockquote>{c['q']}</blockquote><cite><b>{c['who'][0]}</b>{c['who'][1]}</cite>
        <ul class="lpc-f">{facts}</ul></div>
    </div>'''
    else: casehtml=''
    c2=''.join(case2(x) for x in L['case2'])
    steps=''.join(f'<li><span class="mono">0{i+1}</span><h3>{a}</h3><p>{b}</p></li>' for i,(a,b) in enumerate(L['steps']))
    ld=L['lead']
    link=f'<a class="lnk" href="{ld["link"][0]}" target="_blank" rel="noopener">{ld["link"][1]} <span aria-hidden="true">&#8599;</span></a>' if ld['link'] else ''
    certs=''.join(f'<span class="t">{x}</span>' for x in L['certs'])
    faq=''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in L['faq'])
    sel=''.join(f'<option>{o}</option>' for o in L['sel'])
    why=''.join(f'<li>{x}</li>' for x in L['why'])
    utm=''.join(f'<input type="hidden" name="{k}">' for k in ['utm_source','utm_medium','utm_campaign','utm_term','utm_content','gclid','fbclid'])
    js=LP_JS%(json.dumps(TEAM,ensure_ascii=False),L['key'])
    return f'''{HEAD.format(title=L['title']+' · Introduce',desc=L['desc'])}<style>{css}</style>

<header class="lp-h">
  <div class="wrap">
    <img src="media/logos/introduce-word-white.svg" alt="Introduce">
    <a {CA} class="btn btn-g">{L['cta']}</a>
  </div>
</header>

<main>
<section class="lph">
  <div class="wrap">
    <div class="lph-t">
      <span class="mono eb">{L['eb']}</span>
      <h1>{L['h1']}</h1>
      <p>{L['lede']}</p>
      <div class="acts">
        <a {CA} class="btn btn-g">{L['cta']} <span aria-hidden="true">&rarr;</span></a>
        <a href="{w}" class="btn btn-wa" target="_blank" rel="noopener">{WA_SVG}Chamar no WhatsApp</a>
      </div>
      <ul class="lpk">{kpis}</ul>
    </div>
    <figure class="lph-m"><img src="media/{L['hero'][0]}" alt="{L['hero'][1]}"><figcaption class="mono">{L['hero'][2]}</figcaption></figure>
  </div>
</section>

<section class="lpl" aria-label="Clientes">
  <div class="wrap"><span class="mono">Quem confia na Introduce</span><ul>{logos}</ul></div>
</section>

<section class="sec">
  <div class="wrap lpp">
    <div class="lpp-h rv"><span class="mono">O desafio</span><h2 style="margin-top:14px">{L['pain_h']}</h2><p>{L['pain_p']}</p></div>
    <ul class="rv">{pains}</ul>
    <p class="bridge rv">{L['bridge']}</p>
  </div>
</section>

<section class="sec" style="background:var(--paper-2)">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">As entregas</span><h2>{L['ent_h']}</h2></div>
    <ul class="lpe rv">{ent}</ul>
    {tags}
  </div>
</section>

<section class="sec dark">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Prova</span><h2>Contado por <b>quem viveu.</b></h2></div>
    {casehtml}
    <ul class="lpc2 rv"{' style="margin-top:0"' if not c else ''}>{c2}</ul>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Como funciona</span><h2>Do primeiro contato <b>à operação.</b></h2></div>
    <ol class="lps rv">{steps}</ol>
    <p class="rv" style="margin-top:32px"><a {CA} class="btn btn-k">{L['cta']} <span aria-hidden="true">&rarr;</span></a></p>
  </div>
</section>

<section class="sec" style="background:var(--paper-2)">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Quem conduz</span><h2>Especialistas <b>com nome e rosto.</b></h2></div>
    <div class="lpa rv">
      <div class="lpa-p"><img src="media/time/{ld['img']}" alt="{ld['name']}" width="240" height="240"><div><span class="mono">{ld['role']} · Introduce</span><h3>{ld['name']}</h3><p>{ld['p']}</p>{link}</div></div>
      <figure class="lpa-f"><img src="media/{L['auth_img'][0]}" alt="{L['auth_img'][1]}"><figcaption class="mono">{L['auth_img'][1]}</figcaption></figure>
      <div class="lpa-c"><span class="mono">+150 certificações no time</span>{certs}</div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Perguntas frequentes</span><h2>Antes de <b>conversar.</b></h2></div>
    <div class="lpq rv">{faq}</div>
  </div>
</section>

<section class="sec lpf" id="contato">
  <div class="wrap">
    <div class="lpf-l">
      <span class="mono eb">Fale com um especialista</span>
      <h2>Conte o que precisa resolver.<br><b>A gente indica o caminho.</b></h2>
      <p>Preencha os dados e o WhatsApp abre com a sua solicitação. Quem responde é um especialista da Introduce.</p>
      <ul>{why}</ul>
      <a href="{w}" class="btn btn-wa" target="_blank" rel="noopener">{WA_SVG}Chamar no WhatsApp</a>
    </div>
    {conv.form(L['ck'],'f')}
  </div>
</section>
</main>

<div class="lp-ft">
  <div class="wrap">
    <img src="media/logos/introduce-word-white.svg" alt="Introduce">
    <span>Av. Therezinha Pauletti San Vitto, 208, sala 809 · Caxias do Sul · RS · 54 3041 5254</span>
    <span>© 2026 Introduce · <a href="#">Privacidade</a></span>
  </div>
</div>

<div class="lp-bar" aria-hidden="false"><a {CA} class="btn btn-g">Falar com especialista</a><a href="{w}" class="btn btn-wa" target="_blank" rel="noopener" aria-label="Chamar no WhatsApp">{WA_SVG}</a></div>

<script>
{JS_COMMON}
{js}
</script>
'''
