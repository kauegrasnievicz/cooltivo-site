"""Gera as páginas de serviço em servicos/. Rodar: python3 _tools/build_servicos.py"""
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seo
import build_cases as bc  # reaproveita HEAD, FOOT, CASES e logo_html (e regera os cases)

e = html.escape
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'servicos')
os.makedirs(OUT, exist_ok=True)

SERRA = ('Vocês atendem empresas fora da Serra Gaúcha?',
         'Sim. A gente atende empresas de todo o Rio Grande do Sul e de outros estados. A Serra Gaúcha é a nossa casa.')
START = ('Por onde começar?',
         'Por uma reunião de diagnóstico de 30 minutos, para entender o momento da sua marca e os movimentos necessários.')

S = [
 dict(slug='posicionamento-de-marca', name='Posicionamento de marca', tipo='Projeto pontual', dur='6 a 8 semanas',
  seo_t='Posicionamento de marca para empresas · Cooltivo · Serra Gaúcha',
  seo_d='Projeto de 6 a 8 semanas para definir o lugar que a sua empresa ocupa na cabeça do cliente. Para empresas de Caxias do Sul, Bento Gonçalves e do RS.',
  h1='O lugar que a sua empresa ocupa na cabeça do cliente.',
  intro='Toda empresa que dura tem um motivo para ser escolhida. Muitas vezes, quem trabalha nela sabe esse motivo, mas ele não aparece no site, no catálogo nem na fala do vendedor. Posicionamento de marca é encontrar esse motivo, dizer em uma frase e fazer a empresa inteira contar a mesma história.',
  quando=['A empresa cresceu, mas a marca ficou com cara de quando começou.',
          'O cliente compara só preço, porque não enxerga a diferença.',
          'Cada vendedor explica a empresa de um jeito.',
          'Uma nova geração vai assumir o negócio e precisa de uma direção clara.',
          'A empresa entrou em um mercado novo e o nome antigo já não conta tudo o que ela faz.'],
  c3=['A gente conversa com os sócios, com o time e com clientes, e estuda os concorrentes e o mercado. É aqui que aparece o que a empresa tem de único.',
      'A gente reúne a liderança em um workshop de cocriação para decidir junto quem a empresa é, o que defende e como quer ser lembrada.',
      'A gente organiza tudo na plataforma de marca, um guia para o marketing, para o comercial e para quem chega na empresa.'],
  recebe=[('Posicionamento único', 'O lugar que a sua empresa ocupa na cabeça do cliente e que nenhum concorrente consegue ocupar. A resposta para a pergunta: por que escolher a sua empresa?'),
          ('Mensagem clara', 'A forma de dizer isso que qualquer pessoa entende de primeira: o cliente, o vendedor, o pessoal da produção e a próxima geração da família.'),
          ('Ecossistema estratégico', 'Todos os lugares onde a marca aparece contando a mesma história: site, Instagram, LinkedIn, catálogo, apresentação de vendas, feira e fachada.'),
          ('Identidade visual e brandbook', 'O posicionamento vira logo, cores, letras e imagens. O brandbook reúne as regras para o time e os fornecedores usarem a marca do jeito certo.'),
          ('Site e materiais', 'O site novo e as peças que a empresa usa para vender: apresentação comercial, catálogo, redes, feira e fachada. A lista é definida no projeto.'),
          ('Lançamento', 'O plano para apresentar a marca nova, primeiro ao time e depois ao mercado.')],
  cases=['neomot', 'soprano', 'vallontano'],
  faq=[('Quanto tempo leva um projeto de posicionamento?', 'De 6 a 8 semanas, do diagnóstico à entrega da plataforma de marca. Identidade visual, site e materiais têm prazo próprio, combinado na proposta.'),
       ('Posicionamento é a mesma coisa que logo novo?', 'Não. O posicionamento vem antes e define o que a marca precisa dizer. Logo, identidade visual, site e materiais vêm depois, a partir dessa direção, e a gente também conduz essas etapas até o lançamento.'),
       ('Quem da empresa precisa participar?', 'Os sócios e a liderança, principalmente no workshop. A gente também conversa com pessoas do time e com alguns clientes.'),
       SERRA, START]),
 dict(slug='gestao-de-marca', name='Gestão de marca', tipo='Contrato recorrente', dur='6 a 12 meses',
  seo_t='Gestão de marca para empresas da Serra Gaúcha · Cooltivo',
  seo_d='Gestão de marca mês a mês: direção criativa, produção de conteúdo e gestão de canais conectados ao posicionamento, para empresas da Serra Gaúcha e do RS.',
  h1='A sua marca cuidada todo mês, em cada canal.',
  intro='Muita empresa define um bom posicionamento e depois ele se perde no dia a dia: cada canal fala de um jeito, o conteúdo sai quando sobra tempo e a marca não mostra o tamanho que o negócio tem. Na gestão de marca, a Cooltivo cuida da sua marca mês a mês, com direção criativa, conteúdo e canais conectados ao posicionamento. É o ecossistema que faz a marca ser lembrada e durar mais.',
  quando=['A empresa posta quando sobra tempo.',
          'O Instagram não mostra a história e o tamanho da empresa.',
          'Cada canal fala de um jeito diferente.',
          'O time interno não dá conta de planejar, produzir e acompanhar.',
          'A marca acabou de ganhar um posicionamento novo e ele precisa chegar nas redes.'],
  c3=['A gente entende a marca, o cliente que vocês querem atrair e o que já funciona nos canais.',
      'A gente define junto com vocês os temas, a linha de conteúdo e o papel de cada canal.',
      'A gente produz, publica e acompanha todo mês, com fotos e vídeos reais da empresa e do seu pessoal.'],
  recebe=[('Planejamento e direção criativa', 'O plano do que a marca vai dizer, em quais canais e com qual frequência, com a direção criativa que mantém tudo coerente com o posicionamento.'),
          ('Produção de conteúdo', 'Roteiro, gravação, fotos, vídeos e textos com direção criativa da Cooltivo e dos parceiros do nosso ecossistema.'),
          ('Estratégia e gestão de canais', 'Publicação, acompanhamento dos números e ajustes mês a mês para o conteúdo trazer resultado.')],
  cases=['soprano', 'dsf-advogados', 'garbo'],
  faq=[('Quanto tempo dura o contrato?', 'Os contratos de gestão de marca são de 6 a 12 meses. É o tempo para a marca ganhar constância e para os resultados aparecerem.'),
       ('Vocês produzem as fotos e os vídeos?', 'Sim. A gente conduz as produções com direção criativa própria e com parceiros do nosso ecossistema, como a Vitral Filmes.'),
       ('Em quais canais vocês atuam?', 'Nos que fazem sentido para o seu cliente, como Instagram, LinkedIn, YouTube e site. Isso é definido no planejamento.'),
       SERRA, START]),
 dict(slug='direcao-criativa', name='Direção criativa', tipo='Por projeto ou mensal', dur='Formato flexível',
  seo_t='Direção criativa para empresas da Serra Gaúcha · Cooltivo',
  seo_d='Conceito, direção de arte e direção de foto e vídeo para campanhas, lançamentos e feiras. Para empresas da Serra Gaúcha e do RS, por projeto ou mensal.',
  h1='Uma ideia forte, dirigida do começo ao fim.',
  intro='Uma boa ideia perde força quando cada fornecedor entende de um jeito. A gente parte do que a marca precisa dizer, cria o conceito e dirige arte, foto e vídeo até a peça final.',
  quando=['A empresa vai lançar um produto, uma coleção ou uma campanha.',
          'Tem feira ou evento importante chegando.',
          'As fotos e os vídeos não mostram a qualidade do que a empresa faz.',
          'Existe um time ou uma produtora para executar, mas falta quem conduza a ideia.'],
  c3=['A gente entende a marca, o objetivo da peça e quem precisa ser tocado por ela.',
      'A gente apresenta o conceito e as referências e define com vocês o caminho criativo.',
      'A gente dirige a produção, com parceiros do nosso ecossistema ou com o time de vocês, e acompanha até a entrega.'],
  recebe=[('Conceito criativo', 'A ideia central da campanha, do lançamento ou da feira, ligada ao posicionamento da marca.'),
          ('Direção de arte', 'Como tudo vai parecer: referências, cores, cenário, figurino e enquadramento.'),
          ('Direção de foto e vídeo', 'Roteiro e acompanhamento da produção, para o resultado sair como foi pensado.')],
  cases=['zen-design-milao', 'patie', 'vallontano'],
  faq=[('Qual é a diferença para a gestão de marca?', 'A gestão de marca cuida do conteúdo e dos canais todo mês. A direção criativa cuida da ideia e da produção de uma entrega específica, ou acompanha um time que já executa.'),
       ('Vocês produzem as fotos e os vídeos?', 'A gente dirige. A produção é feita com parceiros do nosso ecossistema ou com a equipe que a empresa já tem.'),
       ('Dá para contratar por projeto?', 'Sim. Pode ser por projeto ou em um acompanhamento mensal, conforme a necessidade.'),
       SERRA, START]),
 dict(slug='consultoria-de-marketing', name='Consultoria de marketing', tipo='Pontual ou recorrente', dur='Formato flexível',
  seo_t='Consultoria de marketing com Kauê Grasnievicz · Cooltivo · Serra Gaúcha',
  seo_d='Consultoria de marketing com Kauê Grasnievicz: visão de brand advisor conectada ao marketing. Planejamento, diagnóstico de marca, posicionamento e plano de ações para empresas do RS.',
  h1='Visão de marca e de marketing na mesma mesa.',
  intro='A consultoria de marketing da Cooltivo é conduzida pessoalmente por Kauê Grasnievicz. O diferencial está na conexão de duas visões: a de brand advisor, que cuida do que a marca é e de como ela gera valor, e a de quem vive o marketing no dia a dia, com metas, canais e funis. Marca sem marketing não vende. Marketing sem marca vira só ação. Aqui, as duas trabalham juntas.',
  hero_video='capa',
  num2=('Marca + marketing', 'duas visões conectadas na mesma consultoria'),
  lead=dict(name='Kauê Grasnievicz', role='Cofundador e diretor de estratégia da Cooltivo', img='../img/historia/h2.jpg',
    alt='Kauê Grasnievicz conduzindo um workshop de estratégia',
    bio=['Kauê é estrategista, com mais de 10 anos de marketing e especialista em marca e comunicação. Antes de cofundar a Cooltivo, foi gerente de marketing de uma grande rede hoteleira e líder de digital de uma agência de comunicação que atendia grandes marcas gaúchas.',
         'Já trabalhou com marcas como Sicredi, Santa Clara, Soprano, Zen Design e Casa Valduga. Na consultoria, atua como brand advisor conectado ao marketing: olha para a marca como ativo do negócio e traduz essa visão em plano, metas e ações. Ocupa a cadeira de quem pensa o marketing junto com a liderança, participa das decisões, orienta o time e responde pelo plano.'],
    quote='A comunicação é uma das ferramentas mais poderosas para transformar pessoas, sociedade e negócios.',
    link='https://www.linkedin.com/in/kauegrasnievicz/'),
  quando=['A empresa não tem um líder de marketing.',
          'O time de marketing executa, mas falta direção.',
          'As decisões de marketing são tomadas no improviso.',
          'A empresa vive um momento de crescimento, sucessão ou mudança de mercado.'],
  c3=['Kauê faz uma imersão no negócio, nos números e no time, conversando com sócios, liderança e clientes.',
      'Kauê monta junto com a liderança o plano estratégico de marketing, com metas ligadas aos objetivos da empresa.',
      'Kauê acompanha toda semana, com o time e com os parceiros, para o plano sair do papel.'],
  recebe=[('Planejamento de marketing', 'O plano de marketing da empresa, com prioridades, metas e investimento, construído a partir dos objetivos do negócio.'),
          ('Diagnóstico e reestruturação de marca', 'Uma leitura honesta de como a marca está hoje, do que precisa mudar e do que precisa ser preservado, com o caminho para reestruturar.'),
          ('Posicionamento', 'O lugar que a empresa quer ocupar na cabeça do cliente, verdadeiro para você, diferente no mercado e relevante para quem compra.'),
          ('Cronograma de ações', 'As ações do ano organizadas no tempo, do primeiro contato com o cliente até a venda, e encontros recorrentes com Kauê para ajustar a rota.')],
  cases=['introduce', 'vino-verace'],
  faq=[('Quem conduz a consultoria?', 'Kauê Grasnievicz, cofundador e diretor de estratégia da Cooltivo, conduz pessoalmente cada consultoria, com o apoio do time do estúdio quando o plano pede execução.'),
       ('O que diferencia essa consultoria?', 'A conexão entre duas visões que costumam andar separadas: a de brand advisor, que pensa a marca como ativo e fonte de valor, e a de marketing, que transforma essa visão em plano, canais e resultado.'),
       ('A consultoria é pontual ou recorrente?', 'Os dois. A gente monta o formato com você: uma imersão pontual ou um acompanhamento contínuo.'),
       ('Para que tamanho de empresa faz sentido?', 'Para empresas médias e grandes que querem tratar o marketing como parte da estratégia do negócio.'),
       SERRA, START]),
]
import textos
for _s in S:
    _s.update(textos.SERV.get(_s['slug'], {}))
    _s['faq'] = [f for f in _s['faq'] if f is not START]  # repete o convite do fim da página
BY = {c['slug']: c for c in bc.CASES}


def card(c):
    a, b = c['nums'][0]
    return f'''
    <a class="cc" href="../cases/{c['slug']}.html">
      <span class="cc-img"><img src="../video/cases/{c['video']}.jpg" alt="Case {e(c['name'])}: {e(c['title'])}" loading="lazy"></span>
      <span class="cc-body">
        <span class="ch-brand">{bc.logo_html(c)}<span class="seg">{e(c['seg'])}</span></span>
        <span class="cc-t">{e(c['title'])}</span>
        <span class="cc-n"><b>{e(a)}</b><span>{e(b)}</span></span>
        <span class="cc-go">Ver case <svg><use href="#arr"/></svg></span>
      </span>
    </a>'''


def fix(t):
    t = t.replace('href="cases.css"', 'href="../cases/cases.css"')
    t = t.replace('<li><a href="./" aria-current="page">Cases</a></li>', '<li><a href="../cases/">Cases</a></li>')
    t = t.replace('<li><a href="../index.html#entregas">Serviços</a></li>', '<li><a href="../index.html#entregas" aria-current="page">Serviços</a></li>')
    t = t.replace('href="./"', 'href="../cases/"')
    return t


def page(s):
    others = ''.join(f'<a href="{o["slug"]}.html"><small>{e(o["tipo"])} · {e(o["dur"])}</small><b>{e(o["name"])}</b></a>' for o in S if o is not s)
    path = '/servicos/' + s['slug']
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in s['faq'])
    n2 = s.get('num2', ("3C's", 'Context, Concept e Craft'))
    L = s.get('lead')
    lead = ''
    if L:
        bio = ''.join(f'<p>{e(x)}</p>' for x in L['bio'])
        lead = f'''
<section class="lead-sec" aria-label="Quem conduz a consultoria">
  <div class="wrap lead-grid">
    <figure class="lead-img"><img src="{L['img']}" alt="{e(L['alt'])}" loading="lazy"></figure>
    <div class="lead-txt">
      <small>Quem conduz</small>
      <h2>{e(L['name'])}</h2>
      <p class="lead-role">{e(L['role'])}</p>
      {bio}
      <blockquote>“{e(L['quote'])}”</blockquote>
      <a class="lead-link" href="{L['link']}" target="_blank" rel="noopener">Conheça Kauê no LinkedIn <svg><use href="#arr"/></svg></a>
    </div>
  </div>
</section>'''
    hv, hv_cls = '', ' wide'
    if s.get('hero_video'):
        v = s['hero_video']
        hv_cls = ' sv-hero'
        hv = f'''
    <figure class="sv-vid"><video autoplay muted loop playsinline preload="metadata" poster="../video/{v}-poster.jpg" aria-hidden="true"><source src="../video/{v}.mp4" type="video/mp4"></video></figure>'''
    names = ['Context', 'Concept', 'Craft']
    etp = ['Entender antes de criar', 'Decidir junto', 'Executar com excelência']
    c3 = ''.join(f'<li class="tm-s"><button type="button" class="tm-n" aria-label="Etapa {i + 1}: {names[i]}">0{i + 1}</button><small>{etp[i]}</small><h3>{names[i]}</h3><p>{e(t)}</p></li>' for i, t in enumerate(s['c3']))
    c3 = f'<div class="tm" data-tm><div class="tm-line" aria-hidden="true"><i></i></div><ol class="tm-ol">{c3}</ol><button type="button" class="tm-re">Rever as etapas <span aria-hidden="true">↻</span></button></div>'
    rec = ''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in s['recebe'])
    quando = ''.join(f'<li>{e(q)}</li>' for q in s['quando'])
    cards = ''.join(card(BY[x]) for x in s['cases'])
    from urllib.parse import quote
    wa = 'https://wa.me/5554991000102?text=' + quote(f'Olá, Cooltivo! Quero conversar sobre {s["name"]}.')
    body = f'''
<header class="ch" id="topo">
  <svg class="bg-sym sym" aria-hidden="true"><use href="#sym"/></svg>
  <div class="wrap ch-grid{hv_cls}">
    <div class="ch-txt">
      <a class="back" href="../index.html#entregas"><svg style="transform:scaleX(-1)"><use href="#chev"/></svg>Todos os serviços</a>
      <div class="ch-brand"><span class="seg">{e(s['name'])} · {e(s['tipo'])}</span></div>
      <h1>{e(s['h1'])}</h1>
      <p class="sum">{e(s['intro'])}</p>
      <div class="btns sv-btns"><a class="btn btn-soft" href="../conversa.html">Agendar diagnóstico de 30 min <svg><use href="#arr"/></svg></a><a class="btn btn-line-inv" href="{wa}" target="_blank" rel="noopener">Falar no WhatsApp</a></div>
      <div class="nums"><div><b>{e(s['dur'])}</b><span>{e(s['tipo'])}</span></div><div><b>{e(n2[0])}</b><span>{e(n2[1])}</span></div></div>
    </div>{hv}
  </div>
</header>
{lead}
<main class="story wrap">
  <section class="st">
    <div class="st-lab"><i>01</i>Quando faz sentido</div>
    <div class="st-body"><ul class="did one">{quando}</ul></div>
  </section>
  <section class="st">
    <div class="st-lab"><i>02</i>Como a gente trabalha</div>
    <div class="st-body"><p class="big">Método 3C's: entender antes de criar, decidir junto e executar com excelência.</p>{c3}</div>
  </section>
  <section class="st">
    <div class="st-lab"><i>03</i>O que você recebe</div>
    <div class="st-body"><ul class="rcv">{rec}</ul></div>
  </section>
</main>
<script src="../assets/metodo.js" defer></script>

<section class="sv-cases">
  <div class="wrap">
    <div class="eyebrow"><svg class="sym"><use href="#sym"/></svg>Cases de {e(s['name'].lower())}</div>
    <h2>Marcas que já <span>cultivamos.</span></h2>
  </div>
  <div class="cgrid wrap">{cards}
  </div>
</section>

<section class="faq">
  <div class="wrap faq-grid">
    <h2><small>Perguntas frequentes</small>{e(s['name'])}</h2>
    <div class="faq-list">{faq}</div>
  </div>
</section>

<section class="sv-other">
  <div class="wrap"><small class="lab">Outros serviços</small><div class="sv-links">{others}</div></div>
</section>
'''
    service = {'@context': 'https://schema.org', '@type': 'Service', 'name': s['name'], 'serviceType': s['name'],
               'description': s['seo_d'], 'url': seo.BASE + path, 'provider': {'@id': seo.ORG_ID},
               'areaServed': [{'@type': 'City', 'name': 'Caxias do Sul'}, {'@type': 'City', 'name': 'Bento Gonçalves'},
                              {'@type': 'Place', 'name': 'Serra Gaúcha'}, {'@type': 'State', 'name': 'Rio Grande do Sul'}],
               'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'O que você recebe', 'itemListElement': [
                   {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': a, 'description': b}} for a, b in s['recebe']]}}
    if L:
        service['provider'] = [{'@id': seo.ORG_ID}, {'@type': 'Person', 'name': L['name'], 'jobTitle': L['role'], 'sameAs': [L['link']], 'worksFor': {'@id': seo.ORG_ID}}]
    faqld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in s['faq']]}
    sch = [service, faqld, seo.crumbs([('Cooltivo', '/'), ('Serviços', '/#entregas'), (s['name'], path)])]
    head = bc.HEAD.format(title=e(s['seo_t']), desc=e(s['seo_d']), seo=seo.head(path, s['seo_t'], s['seo_d'], s['slug'] + '.jpg', 'website', sch))
    return bc.footer_fab.apply(fix(head + body + bc.FOOT), '../', False)


for s in S:
    open(os.path.join(OUT, s['slug'] + '.html'), 'w', encoding='utf-8').write(page(s))
print('ok:', len(S), 'serviços')

# Endereço antigo: Estratégia de canais saiu do site; redireciona para os serviços da home
open(os.path.join(OUT, 'estrategia-de-canais.html'), 'w', encoding='utf-8').write('''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><title>Serviços · Cooltivo</title>
<meta name="robots" content="noindex"><link rel="canonical" href="https://cooltivo.com.br/#entregas">
<meta http-equiv="refresh" content="0; url=../index.html#entregas"></head>
<body><a href="../index.html#entregas">Serviços da Cooltivo</a></body></html>
''')
