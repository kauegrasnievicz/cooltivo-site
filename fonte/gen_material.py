from gen_common import *
import conv
from gen_cases import LIST_CSS
from gen_detail import DETAIL_CSS, post_url

SLUG='canvas-de-seguranca-da-informacao'
ORIG='https://conteudo.introduce.com.br/primeiro-canvas-de-seguranca-da-informacao-do-mercado'
BLOCKS=[('Ameaças e riscos','Identificação e avaliação.'),
 ('Ativos de informação','Classificação e controle.'),
 ('Controles de segurança','Ferramentas e políticas de segurança.'),
 ('Compliance e normas','Adequação à LGPD, GDPR e ISO 27001.'),
 ('Gerenciamento de incidentes','Planos de resposta e recuperação.'),
 ('Educação e treinamento','Programas de conscientização.'),
 ('Governança','Estrutura e procedimentos.'),
 ('Monitoramento e auditoria','Ferramentas de SIEM e auditorias.'),
 ('Parcerias e terceiros','Avaliação e contratos de segurança.')]
BENEF=['Melhor gestão de riscos e ameaças.','Conformidade facilitada com normas como LGPD e ISO 27001.','Comunicação mais eficiente entre equipes de segurança e governança.','Monitoramento contínuo e auditorias simplificadas.','Melhoria na preparação para respostas a incidentes.']
FAQ=[('Como o Canvas pode ser adaptado para empresas de diferentes portes?','O Canvas é flexível e se adapta a qualquer organização. Empresas menores podem focar nas áreas mais críticas de segurança, enquanto empresas maiores podem usá-lo para gerenciar riscos em escala mais ampla, incluindo compliance e parcerias com terceiros.'),
 ('O Canvas é aplicável a setores específicos?','Sim. Ele se aplica a diversos setores, como finanças, saúde e tecnologia, e pode ser ajustado às regulamentações de cada um, como a LGPD para dados pessoais no Brasil ou a HIPAA para o setor de saúde nos EUA.'),
 ('Posso personalizar o Canvas para a minha empresa?','Sim. O Canvas foi criado para ser personalizado de acordo com os ativos de informação, os riscos e as políticas de segurança de cada empresa. Ele é uma base sólida para refletir o ambiente de segurança da sua organização.'),
 ('A Introduce oferece suporte na implementação do Canvas?','Sim. Nossos especialistas em segurança da informação podem guiar você em todas as etapas, da personalização à implementação prática.'),
 ('Como o Canvas ajuda a cumprir LGPD e ISO 27001?','Ele dá uma visão clara das políticas, controles e procedimentos que precisam ser implementados, ajuda a identificar gaps e a organizar a documentação necessária para auditorias e avaliações de conformidade.')]

MAT_CSS='''
/* ===== material: canvas ===== */
.mh{background:var(--dark-3);color:var(--white)}
.mh .wrap{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:center;padding-block:clamp(56px,8vw,104px)}
.mh-l{grid-column:1/7}
.mh-l .eb{color:var(--green);display:block;margin-bottom:22px}
.mh h1{font-size:clamp(2.4rem,5vw,4.4rem);max-width:14ch}
.mh h1 b{color:var(--green)}
.mh .lede{margin-top:24px;font-size:19px;color:rgba(255,255,255,.84);max-width:48ch}
.mh .acts{display:flex;gap:12px;flex-wrap:wrap;margin-top:34px}
.mh-r{grid-column:8/13}
.cv{background:#fff;color:var(--ink);padding:14px;box-shadow:0 30px 80px rgba(0,0,0,.45);transform:rotate(-2deg);transition:transform .6s cubic-bezier(.2,.7,.3,1)}
.cv:hover{transform:rotate(0)}
.cv-h{display:flex;justify-content:space-between;align-items:center;padding:4px 4px 12px;border-bottom:2px solid var(--ink)}
.cv-h b{font-size:13px;font-weight:700;letter-spacing:-.01em}
.cv-h img{height:14px}
.cv-g{display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(3,92px);gap:6px;margin-top:10px}
.cv-g div{border:1px solid var(--rule);padding:8px;display:flex;flex-direction:column;justify-content:space-between;font-size:10px;line-height:1.2;transition:background .3s}
.cv-g div span{font-family:var(--mono);font-size:9px;color:var(--ink-3)}
.cv-g div b{font-weight:600}
.cv-g div:nth-child(5){background:var(--green);border-color:var(--green)}
.cv-g div:nth-child(1){grid-row:span 1}
.mb{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:start}
.mb-l{grid-column:1/7}
.mb-l .mono{color:var(--green-ink)}
.mb-l h2{margin-top:16px}
.mb-l p{margin-top:18px;font-size:18px;color:var(--ink-2);max-width:52ch}
.mb-l ul{list-style:none;margin-top:28px;border-top:1px solid var(--rule)}
.mb-l li{padding:14px 0 14px 32px;border-bottom:1px solid var(--rule);position:relative;font-size:17px}
.mb-l li::before{content:"✓";position:absolute;left:0;top:13px;color:var(--green-ink);font-weight:700}
.mform{grid-column:8/13;position:sticky;top:110px}
.mform .dg-f{border-top:3px solid var(--green)}
.mform h3{font-size:24px;font-weight:300;letter-spacing:-.02em;line-height:1.2;margin-bottom:22px}
.mform h3 b{font-weight:600}
.dg-f .chk{flex-direction:row;align-items:flex-start;gap:10px;text-transform:none;letter-spacing:0;font-family:var(--sans);font-size:14px;color:var(--ink-2)}
.dg-f .chk input{min-height:0;width:18px;height:18px;margin-top:2px;accent-color:var(--ink)}
.steps9{list-style:none;display:grid;grid-template-columns:repeat(var(--c9,3),minmax(0,1fr));border-top:2px solid var(--ink);border-left:1px solid var(--rule)}
.steps9 li{padding:26px 22px 28px;border-right:1px solid var(--rule);border-bottom:1px solid var(--rule);transition:background .35s,color .35s}
.steps9 .n{font-family:var(--mono);font-size:12px;color:var(--green-ink);transition:color .35s}
.steps9 h3{font-size:21px;font-weight:600;letter-spacing:-.02em;margin-top:12px}
.steps9 p{margin-top:8px;font-size:15px;color:var(--ink-2);transition:color .35s}
.steps9 li:hover{background:var(--green);color:var(--dark-3)}
.steps9 li:hover .n,.steps9 li:hover p{color:inherit}
@media (max-width:900px){
  .mh .wrap,.mb{grid-template-columns:1fr}
  .mh .wrap>*,.mb>*{grid-column:1/-1!important}
  .mh-r{margin-top:24px;max-width:460px}
  .mform{position:static;margin-top:40px}
  .steps9{grid-template-columns:1fr 1fr}
}
@media (max-width:560px){
  .steps9{grid-template-columns:1fr}
  .mh .acts .btn{width:100%}
  .cv-g{grid-template-rows:repeat(3,78px)}
}
@media (hover:none){.steps9 li:hover{background:none;color:inherit}.steps9 li:hover .n{color:var(--green-ink)}}
'''


EBOOK_CH=[('Pilares de segurança da informação','Os fundamentos para proteger seus dados e operações.'),
 ('Ameaças e ataques','Como identificar e prevenir os principais riscos cibernéticos.'),
 ('Perímetro de segurança','Como definir e proteger sua infraestrutura digital.'),
 ('Ações para mitigação','Soluções práticas para reduzir vulnerabilidades.'),
 ('Plano de segurança','Um plano estratégico para prevenir, monitorar e responder a incidentes.')]

MATS=[
dict(slug='canvas-de-seguranca-da-informacao',orig=ORIG,kind='Canvas',
 title='Canvas de Segurança da Informação',
 h1='O primeiro Canvas de Segurança da Informação <b>do mercado.</b>',
 lede='Uma ferramenta visual, prática e intuitiva para estruturar ameaças, controles, conformidade e incidentes em uma única página.',
 cta='Baixar o Canvas grátis',why_h='Estratégia de segurança <b>que cabe em uma página.</b>',
 why_p='O Canvas da Introduce é a primeira ferramenta visual que permite às empresas estruturar e otimizar suas estratégias de segurança de forma clara e abrangente. Desenvolvido pelos nossos especialistas, ele dá uma abordagem prática para gerenciar ameaças, conformidade, incidentes e muito mais.',
 ben=BENEF,blocks=BLOCKS,blocks_h='Nove blocos, <b>do risco à governança.</b>',blocks_l='O que o Canvas cobre',
 conv='Materiais - Download do Canvas de Segurança da Informação',fields='canvas',form_h='Preencha e baixe <b>o Canvas agora.</b>',btn='Baixar agora',faq=FAQ,author=None,
 excerpt='Uma ferramenta visual para estruturar riscos, controles, compliance e incidentes em uma página.'),
dict(slug='ebook-step-by-step-seguranca-da-informacao',orig='https://conteudo.introduce.com.br/ebook-step-by-step-jornada-de-seguranca-da-informacao',kind='E-book',
 title='E-book Step by Step da Segurança da Informação',
 h1='Step by step <b>da segurança da informação.</b>',
 lede='O guia prático para construir, manter e otimizar a base da segurança cibernética da sua empresa.',
 cta='Quero baixar o e-book',why_h='Segurança é a base <b>para crescer.</b>',
 why_p='A segurança da informação é mais do que proteção: é a base para o crescimento sustentável do negócio. Este material foi criado para ajudar você a tomar medidas práticas que fortalecem a sua organização de maneira acessível e eficaz.',
 ben=['<b>Criado por especialistas:</b> autores com décadas de experiência em segurança da informação, que já protegeram empresas de diversos setores.','<b>Metodologia prática:</b> aplicável a empresas de qualquer porte, com dicas claras para implementar rápido.','<b>Compromisso com privacidade:</b> seus dados ficam protegidos, como garante a nossa política de privacidade.'],
 blocks=EBOOK_CH,blocks_h='Cinco capítulos, <b>do conceito à prática.</b>',blocks_l='O que você vai aprender',
 conv='Materiais - Download do e-book Step by Step',fields='ebook',form_h='Dê o próximo passo <b>e acesse o e-book.</b>',btn='Acessar e-book',faq=[],
 author=('Brayan Poloni','CISO da Introduce','Segurança da informação é o meu propósito e paixão. Trabalho como CISO da Introduce protegendo empresas contra as crescentes ameaças cibernéticas, e tenho mais de uma década liderando equipes de elite e impulsionando a cultura de segurança digital.'),
 excerpt='Pilares, ameaças, perímetro, mitigação e plano de segurança em cinco capítulos práticos.'),
]

AUTH_CSS='''
.auth{display:grid;grid-template-columns:auto minmax(0,1fr);gap:28px;align-items:center;border-top:2px solid var(--ink);padding-top:32px}
.auth .av2{width:120px;height:120px;border-radius:50%;background:var(--dark-3);display:grid;place-items:center;color:var(--green);font-size:40px;font-weight:600;letter-spacing:-.04em}
.auth .mono{color:var(--green-ink)}
.auth h3{font-size:28px;font-weight:600;letter-spacing:-.02em;margin-top:8px}
.auth .role{color:var(--ink-3);font-size:15px}
.auth blockquote{margin-top:14px;font-size:19px;line-height:1.5;max-width:62ch}
.book{width:min(320px,80%);margin:0 auto;aspect-ratio:3/4;background:linear-gradient(160deg,#262626,#111);color:#fff;padding:28px;display:flex;flex-direction:column;justify-content:space-between;box-shadow:0 30px 80px rgba(0,0,0,.5),inset 6px 0 0 #9EFF00;transform:rotate(-3deg);transition:transform .6s cubic-bezier(.2,.7,.3,1)}
.book:hover{transform:rotate(0)}
.book .mono{color:#9EFF00;font-size:10px}
.book b{font-size:34px;font-weight:600;letter-spacing:-.04em;line-height:1}
.book b span{color:#9EFF00}
.book ol{list-style:none;font-size:11px;color:rgba(255,255,255,.7);display:grid;gap:4px}
.book img{height:16px;align-self:flex-start}
@media (max-width:560px){.auth{grid-template-columns:1fr}.auth .av2{width:84px;height:84px;font-size:28px}}
'''

def visual_mat(m):
    if m['fields']=='canvas':
        cells=''.join(f'<div><span>{i+1:02d}</span><b>{t}</b></div>' for i,(t,_) in enumerate(m['blocks']))
        return f'<div class="cv"><div class="cv-h"><b>Canvas de Segurança da Informação</b><img src="media/logos/introduce-word.svg" alt=""></div><div class="cv-g">{cells}</div></div>'
    ch=''.join(f'<li>{i+1:02d} · {t}</li>' for i,(t,_) in enumerate(m['blocks']))
    return f'<div class="book"><span class="mono">E-book · Introduce</span><b>Step by step da <span>segurança da informação</span></b><ol>{ch}</ol><img src="media/logos/introduce-word-white.svg" alt=""></div>'

def fields(m):
    if m['fields']=='canvas':
        opts=''.join(f'<option>{o}</option>' for o in ['Selecione','1','2-10','11-20','21-50','51-250','251-500','Mais de 500'])
        return f'''<label for="f-nome">Nome<input id="f-nome" autocomplete="name" placeholder="Maria Silva"></label>
        <label for="f-email">E-mail corporativo<input id="f-email" type="email" autocomplete="email" placeholder="maria@empresa.com.br"></label>
        <div class="row"><label for="f-empresa">Empresa<input id="f-empresa" autocomplete="organization" placeholder="Nome da empresa"></label><label for="f-cargo">Cargo<input id="f-cargo" autocomplete="organization-title" placeholder="CIO, CISO, gerente de TI"></label></div>
        <label for="f-func">Número de funcionários<select id="f-func">{opts}</select></label>'''
    return '''<label for="f-nome">Nome<input id="f-nome" autocomplete="name" placeholder="Maria Silva"></label>
        <div class="row"><label for="f-email">E-mail<input id="f-email" type="email" autocomplete="email" placeholder="maria@empresa.com.br"></label><label for="f-tel">Telefone<input id="f-tel" type="tel" autocomplete="tel" placeholder="(54) 99999-9999"></label></div>
        <div class="row"><label for="f-empresa">Empresa<input id="f-empresa" autocomplete="organization" placeholder="Nome da empresa"></label><label for="f-cidade">Cidade<input id="f-cidade" autocomplete="address-level2" placeholder="Caxias do Sul"></label></div>
        <label for="f-cargo">Cargo<input id="f-cargo" autocomplete="organization-title" placeholder="CIO, CISO, gerente de TI"></label>'''

def page(m):
    css=BASE_CSS+JCSS+LIST_CSS+DETAIL_CSS+MAT_CSS+AUTH_CSS+NAV_CSS+'.dg-f input,.dg-f select{min-width:0;width:100%}.dg-f .row>label{min-width:0}'
    steps=''.join(f'<li><span class="n">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></li>' for i,(t,d) in enumerate(m['blocks']))
    ben=''.join(f'<li>{b}</li>' for b in m['ben'])
    faqh=''
    if m['faq']:
        faq=''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in m['faq'])
        faqh=f'''<section class="sec"><div class="wrap faq"><div class="faq-l rv"><span class="mono">Principais perguntas</span><h2>Antes de <b>baixar.</b></h2></div><dl class="rv">{faq}</dl></div></section>'''
    auth=''
    if m['author']:
        n,r,t=m['author']; ini=''.join(w[0] for w in n.split()[:2])
        auth=f'''<section class="sec"><div class="wrap"><div class="auth rv"><span class="av2" aria-hidden="true">{ini}</span><div><span class="mono">Conheça o especialista autor</span><h3>{n}</h3><span class="role">{r}</span><blockquote>{t}</blockquote></div></div></div></section>'''
    g3=' style="--c9:5"' if len(m['blocks'])==5 else ''
    return f'''{HEAD.format(title=m['title']+" · Introduce",desc=m['lede'])}<style>{css}</style>

{header('blog', H+'#diagnostico')}
<nav class="crumb mono" aria-label="Você está em"><div class="wrap"><a href="{H}">Início</a><span>/</span><a href="{url('blog')}">Blog</a><span>/</span><b>Material gratuito</b></div></nav>

<section class="mh">
  <div class="wrap">
    <div class="mh-l">
      <span class="mono eb">Material gratuito · {m['kind']}</span>
      <h1>{m['h1']}</h1>
      <p class="lede">{m['lede']}</p>
      <div class="acts">
        <a href="#baixar" class="btn btn-g">{m['cta']} <span aria-hidden="true">&darr;</span></a>
        <a href="#cobre" class="btn btn-o">{m['blocks_l']}</a>
      </div>
    </div>
    <div class="mh-r" aria-hidden="true">{visual_mat(m)}</div>
  </div>
</section>

<section class="sec" id="baixar">
  <div class="wrap mb">
    <div class="mb-l rv">
      <span class="mono">Por que baixar</span>
      <h2>{m['why_h']}</h2>
      <p>{m['why_p']}</p>
      <ul>{ben}</ul>
    </div>
    <div class="mform rv">
      <form class="dg-f cv-form" data-conv="{m['conv']}" novalidate>
        <h3>{m['form_h']}</h3>
        {conv.FIELDS.format(p='f')}
        <label class="chk" for="f-ok"><input type="checkbox" id="f-ok"> Eu concordo em receber comunicações da Introduce.</label>
        <p class="err" hidden></p>
        <button type="submit" class="btn btn-k">{m['btn']} <span aria-hidden="true">&darr;</span></button>
        {conv.AVAIL}
        <p class="note">O WhatsApp abre com o seu pedido e um especialista envia o material em até 5 min. <a href="https://introduce.com.br/privacy/" target="_blank" rel="noopener" style="text-decoration:underline">Política de privacidade</a>.</p>
      </form>
    </div>
  </div>
</section>

<section class="sec" id="cobre" style="background:var(--white)">
  <div class="wrap">
    <div class="sec-head rv"><span class="mono">{m['blocks_l']}</span><h2>{m['blocks_h']}</h2></div>
    <ol class="steps9 rv"{g3}>{steps}</ol>
  </div>
</section>

{auth}
{faqh}

<div class="endcta">
  <div class="wrap">
    <p>Quer ajuda para aplicar isso na sua realidade? <b>Fale com um especialista.</b></p>
    <a href="{H}#diagnostico" class="btn btn-k">Fazer meu diagnóstico <span aria-hidden="true">&rarr;</span></a>
  </div>
</div>

{FOOTER}

<script>
{JS_COMMON}
</script>
'''
