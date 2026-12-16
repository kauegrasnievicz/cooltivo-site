from gen_common import *
import conv

T_CSS='''
/* ===== tecnologia e parceiros ===== */
.th{background:var(--dark-3);color:var(--white)}
.th .wrap{padding-top:clamp(56px,8vw,112px);padding-bottom:clamp(64px,8vw,112px)}
.th .eb{color:var(--green);display:block;margin-bottom:26px}
.th-g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:end}
.th h1{grid-column:1/9;font-size:clamp(2.4rem,5.4vw,4.8rem);max-width:17ch}
.th h1 b{color:var(--green)}
.th-r{grid-column:9/13}
.th-r p{font-size:18px;color:rgba(255,255,255,.84)}
.th-r .btn{margin-top:28px}
.tsteps{list-style:none;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:2px solid var(--ink)}
.tsteps li{padding:28px 24px 8px 0}
.tsteps li+li{padding-left:24px;border-left:1px solid var(--rule)}
.tsteps .mono{color:var(--green-ink)}
.tsteps h3{font-size:1.3rem;font-weight:600;letter-spacing:-.02em;margin:10px 0 10px}
.tsteps p{color:var(--ink-2);font-size:16px;line-height:1.6}
.tsteps a{color:var(--ink);text-decoration:underline;text-decoration-color:var(--green-ink);text-underline-offset:3px}
.tgrp{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;padding:48px 0;border-top:1px solid var(--rule-d)}
.tgrp:first-of-type{border-top:0;padding-top:8px}
.tgrp-h{grid-column:1/5}
.tgrp-h .mono{color:rgba(255,255,255,.55)}
.tgrp-h h3{font-size:clamp(1.5rem,2.3vw,2rem);font-weight:600;letter-spacing:-.02em;margin:10px 0 12px;color:var(--white)}
.tgrp-h p{color:rgba(255,255,255,.7);font-size:16px;line-height:1.6}
.tj{display:inline-flex;align-items:center;gap:8px;margin-top:18px;font-size:13px;color:rgba(255,255,255,.6);transition:color .2s}
.tj i{width:8px;height:8px;border-radius:50%;background:var(--c);flex:none}
.tj:hover{color:var(--white)}
.tjs{display:flex;flex-direction:column;align-items:flex-start;gap:10px;margin-top:20px}
.tjs .tj{margin-top:0}
.tps{grid-column:6/13;list-style:none;display:grid;align-content:start;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.tp{background:var(--dark);border:1px solid var(--rule-d);padding:22px 22px 20px;display:flex;flex-direction:column;gap:14px;min-height:150px;position:relative}
.tp-l{height:34px;display:flex;align-items:center}
.tp-l img{max-height:26px;max-width:132px;width:auto;height:auto;object-fit:contain}
.tp-l .wm{color:var(--white);font-weight:600;font-size:19px;letter-spacing:-.02em}
.tp p{color:rgba(255,255,255,.72);font-size:15px;line-height:1.5}
.tp .tag{position:absolute;top:18px;right:18px;font-size:10.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--dark);background:var(--green);padding:3px 8px;clip-path:polygon(0 0,100% 0,100% calc(100% - 5px),calc(100% - 5px) 100%,0 100%)}
.tp .tag.g{background:transparent;color:var(--green);border:1px solid var(--green);clip-path:none}
.tp .lnk{color:var(--white);font-size:14px;align-self:flex-start}
.tp-c{list-style:none;display:flex;flex-wrap:wrap;gap:6px}
.tp-c li{font-size:11.5px;line-height:1.2;color:rgba(255,255,255,.78);border:1px solid rgba(255,255,255,.18);padding:4px 7px}
.tp-a{display:flex;flex-direction:column;align-items:flex-start;gap:10px;margin-top:auto}
.tp-case{font-size:11px;color:rgba(255,255,255,.6);letter-spacing:.06em;text-transform:uppercase}
.tp-case:hover{color:var(--green)}
.tnote{margin-top:40px;color:rgba(255,255,255,.6);font-size:15px;max-width:62ch}
@media (max-width:900px){
  .th-g,.tgrp{grid-template-columns:1fr}
  .th-g>*,.tgrp>*{grid-column:1/-1!important}
  .th-r{margin-top:8px}
  .tsteps{grid-template-columns:1fr 1fr}
  .tsteps li:nth-child(3){padding-left:0;border-left:0}
  .tps{margin-top:16px}
}
@media (max-width:560px){
  .tsteps{grid-template-columns:1fr}
  .tsteps li,.tsteps li+li{padding:24px 0 8px;border-left:0}
  .tsteps li+li{border-top:1px solid var(--rule)}
  .tps{grid-template-columns:1fr}
  .tp{min-height:0}
}
'''

SPEC='Especialidade'
AX='DRP · CTI · Monitoramento e proteção de marca · Vazamento de dados · Vazamento de credenciais · Monitoramento de fornecedores · Supply chain · Superfície de ataque · Dark e Deep Web · Pirataria · Takedown · Phishing · EASM · VIPs · Perfis falsos'
AC='RMM · Análise de vulnerabilidades · Gestão de patches · Task IA · Automação de tarefas · Monitoramento remoto · Monitoramento NOC · Inventário de hardware e software · Gestão de ativos · Acesso remoto · Hardening'
FT='Firewall · ZTNA · WAF · SASE · IA Defense'
SO='Firewall · Endpoint · EDR · XDR · DLP · MDR · NDR · WAF · Seguro cibernético · vCISO · Workspace · ZTNA · IA Defense'
JC='MDM · IAM · PAM · Cofre de senhas'
# (logo, nome, texto, tag, case, chips, cta)
GROUPS=[
 dict(id='deteccao',k='Detecção e resposta',h='Ver e conter um ataque a qualquer hora.',
      p='Monitoramento contínuo, caça a vulnerabilidades e resposta quando algo acontece, com o SOC da Introduce na operação.',
      j=['acao'],
      ps=[('sophos-mdr.png','Sophos MDR','SOC e resposta gerenciada 24×7, operados com o time da Introduce.',None,('grupo-savar','Case Savar'),'MDR · XDR · NDR · EDR','soc'),
          ('axur.png','Axur','Proteção externa: marca, vazamentos e superfície de ataque na internet.',None,('grupo-redebrasil','Case Redebrasil'),AX,'leak'),
          ('acronis.png','Acronis RMM','Gestão remota, vulnerabilidades e patches de todo o parque.',None,('caderode','Case Caderode'),AC,'vuln'),
          ('vicarius.png','Vicarius','Gestão e correção contínua de vulnerabilidades.',None,None,'','vuln')]),
 dict(id='infraestrutura',k='Proteção da infraestrutura',h='Firewall, endpoint e acesso em dia.',
      p='As camadas que seguram o ataque na porta, implantadas por especialistas e sustentadas com preventivas e NOC 24×7.',
      j=['escudo'],
      ps=[('sophos.png','Sophos','Firewall, endpoint e resposta, do perímetro ao usuário.',None,('alfa-transportes','Case Alfa Transportes'),SO,'fw'),
          ('fortinet.png','Fortinet','Firewall de nova geração e segurança de rede.',None,None,FT,'fw'),
          ('cloudflare.png','Cloudflare','WAF e proteção de sites e aplicações web.',None,None,'','waf')]),
 dict(id='continuidade',k='Backup e continuidade',h='A operação volta rápido depois de uma falha.',
      p='Backup testado e plano de recuperação para que um incidente não vire dias de operação parada.',
      j=['escudo','pilares'],
      ps=[('veeam.png','Veeam','Backup e recuperação de ambientes físicos, virtuais e em nuvem.',None,None,'','backup'),
          ('acronis.png','Acronis','Backup e Disaster Recovery em nuvem.',None,None,'','backup'),
          ('arcserve.png','arcserve','Backup e Disaster Recovery.',None,None,'','backup')]),
 dict(id='identidade',k='Identidade e acesso',h='Cada pessoa com o acesso certo.',
      p='MFA, cofre de senhas e controle de acesso privilegiado para que uma senha vazada não abra a empresa inteira.',
      j=['escudo'],
      ps=[('jumpcloud.svg','JumpCloud','Identidade, dispositivos e acessos em uma plataforma só.',None,None,JC,'iam'),
          ('microsoft.png','Microsoft','Identidade, MFA e segurança do ambiente Microsoft.',None,None,'','iam'),
          ('google.png','Google','Segurança do Google Workspace e do Google Cloud.',None,None,'','iam')]),
 dict(id='governanca',k='Governança',h='Política, risco e evidência organizados.',
      p='Ferramentas que sustentam o SGSI, a LGPD e o reporte ao conselho, com o vCISO da Introduce conduzindo.',
      j=['corp','pilares'],
      ps=[('../grupo/boardsafe.png','BoardSafe','Plataforma de governança com IA para políticas, riscos e evidências.','Grupo Introduce',None,'','board'),
          (None,'Privally','Gestão de privacidade e adequação à LGPD.',None,None,'','lgpd')]),
 dict(id='cultura',k='Cultura e risco humano',h='O time como primeira linha de defesa.',
      p='Conscientização contínua, phishing simulado e indicadores de risco humano para reportar.',
      j=['guardioes'],
      ps=[('../grupo/guardioes-digitais.png','Guardiões Digitais','Ecossistema de educação com comunidade, encontros e conteúdo.','Grupo Introduce',None,'','aware'),
          (None,'Hacker Rangers','Plataforma gamificada de conscientização em segurança.',None,None,'','phish')]),
]

def tp(x):
    logo,n,p,tag,case,chips,cta=x
    l=f'<img src="media/logos/parceiros/{logo}" alt="{n}" loading="lazy">' if logo else f'<span class="wm">{n}</span>'
    t=f'<span class="tag g">{tag}</span>' if tag else ''
    ch=f'<ul class="tp-c">{"".join(f"<li>{c}</li>" for c in chips.split(" · "))}</ul>' if chips else ''
    a=f'<a {conv.attrs(cta)} class="lnk">{conv.CV[cta][0]} <span aria-hidden="true">&rarr;</span></a>'
    c=f'<a class="tp-case mono" href="{H}cases/{case[0]}/">{case[1]} <span aria-hidden="true">&rarr;</span></a>' if case else ''
    return f'<li class="tp">{t}<div class="tp-l">{l}</div><p>{p}</p>{ch}<div class="tp-a">{a}{c}</div></li>'

def tj(k):
    return f'<a class="tj" href="{url(k)}" style="--c:{J[k][2]}"><i></i>Jornada {J[k][1]} · {J[k][0]}</a>'

def grp(g):
    return f'''<div class="tgrp rv" id="{g['id']}">
      <div class="tgrp-h"><span class="mono">{g['k']}</span><h3>{g['h']}</h3><p>{g['p']}</p><div class="tjs">{''.join(tj(k) for k in g['j'])}</div></div>
      <ul class="tps">{''.join(tp(x) for x in g['ps'])}</ul>
    </div>'''

def page():
    css=BASE_CSS+NAV_CSS+T_CSS
    groups='\n    '.join(grp(g) for g in GROUPS)
    return f'''{HEAD.format(title="Tecnologia e parceiros · Introduce",desc="Os fabricantes com que a Introduce trabalha, organizados por desafio.")}<style>{css}</style>

{header('tech', H+'#diagnostico')}

<nav class="crumb mono" aria-label="Você está em"><div class="wrap"><a href="{H}">Início</a><span>/</span><b>Tecnologia e parceiros</b></div></nav>

<section class="th">
  <div class="wrap">
    <span class="mono eb">Tecnologia e parceiros</span>
    <div class="th-g">
      <h1>Escolhemos a tecnologia pelo seu cenário <b>e cuidamos do projeto inteiro.</b></h1>
      <div class="th-r">
        <p>Trabalhamos com os principais fabricantes de segurança e somos especialistas nos que mais aparecem nos nossos projetos. Seja qual for a tecnologia, quem conduz o projeto, do levantamento à sustentação, é o time da Introduce.</p>
        <a href="{H}#diagnostico" class="btn btn-g">Fazer meu diagnóstico <span aria-hidden="true">&rarr;</span></a>
      </div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Como conduzimos</span><h2>O mesmo método, <b>seja qual for o fabricante.</b></h2></div>
    <ol class="tsteps rv">
      <li><span class="mono">01</span><h3>Levantamento</h3><p>Entendemos o ambiente, os riscos e o que a operação precisa antes de falar em fabricante.</p></li>
      <li><span class="mono">02</span><h3>Curadoria</h3><p>Comparamos as opções e recomendamos o que resolve o seu caso. No <a href="{H}cases/grupo-savar/">Grupo Savar</a>, atuamos como advisor na RFP do SOC.</p></li>
      <li><span class="mono">03</span><h3>Implantação</h3><p>Gerente de projeto, cronograma e controle de cada mudança feita no ambiente.</p></li>
      <li><span class="mono">04</span><h3>Sustentação</h3><p>Preventivas, NOC e SOC 24×7 acompanhando o que foi implantado, com Customer Success olhando o resultado.</p></li>
    </ol>
  </div>
</section>

<section class="sec dark" id="parceiros">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">Parceiros por desafio</span><h2>Organizados pelo desafio <b>que resolvem.</b></h2></div>
    {groups}
    <p class="tnote rv">Já tem tecnologia instalada? O projeto parte do que existe no seu ambiente e é conduzido pela Introduce mesmo com tecnologias que não estão nesta lista.</p>
  </div>
</section>

<div class="endcta">
  <div class="wrap">
    <p>Conte o que precisa resolver.<br><b>A gente indica o caminho.</b></p>
    <a href="{H}#diagnostico" class="btn btn-k">Fazer meu diagnóstico <span aria-hidden="true">&rarr;</span></a>
  </div>
</div>

{FOOTER}

<script>
{JS_COMMON}
</script>
'''
