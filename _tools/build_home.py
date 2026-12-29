"""Gera index.html (home) a partir dos textos abaixo. CSS em assets/home.css, comportamento em assets/home.js.
Rodar antes de seo_static.py, que aplica título, descrição e dados estruturados."""
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import footer_fab
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape
SYM = '<svg class="sym" aria-hidden="true"><use href="#sym"/></svg>'
ARR = '<svg aria-hidden="true"><use href="#arr"/></svg>'

LOGOS = [('sicredi','Sicredi'),('soprano','Soprano'),('santa-clara','Santa Clara'),('introduce','Introduce'),('zen','Zen Design'),('dsf','DSF Advogados'),('cinex','Cinex'),('souto-correa','Souto Correa Advogados'),('neomot','Neomot'),('obispa','Obispa'),('planeta-agua','Planeta Água'),('mrp','MRP Construtora'),('comabe','Comabe'),('ampf','AMPF'),('garbo','Garbo Enologia Criativa'),('vallontano','Vallontano'),('tramarin','Tramarin'),('tubastico','Tubástico')]

# resultado, situação do empresário, o que a gente constrói, explicação, vídeo
TRIADE = [
 ('Vale mais', 'A empresa cresceu, mas parece com todas as outras e acaba disputando por preço.', 'Posicionamento único', 'A gente define o lugar que só a sua empresa pode ocupar na cabeça do cliente. Quem é escolhido pelo que representa tem mais força para defender o preço.', 'neomot'),
 ('Vende melhor', 'Tenho a melhor entrega, mas não consigo explicar isso ao mercado.', 'Mensagem clara', 'O que você faz, para quem e por que importa, em palavras que o cliente entende de primeira e que o vendedor consegue repetir.', 'introduce'),
 ('Dura mais', 'O marketing faz muita coisa, mas cada canal fala de um jeito e nada fica na memória.', 'Ecossistema forte', 'Site, redes, feira, catálogo e equipe de vendas contando a mesma história, ano após ano. É assim que a marca fica na memória.', 'vallontano')]

SERVICOS = [
 ('Posicionamento', 'posicionamento-de-marca', 'Plataforma de marca em 6 a 8 semanas', 'Para a empresa que precisa decidir quem é, o que defende e por que deve ser escolhida. Começa na plataforma de marca e pode seguir até a marca nova chegar ao mercado.', ['Diagnóstico e workshop','Plataforma de marca','Identidade visual','Brandbook','Site','Materiais','Lançamento'], 'h6'),
 ('Gestão de marca', 'gestao-de-marca', 'Contratos de 6 a 12 meses', 'Para a empresa que já sabe quem é e precisa mostrar isso todos os dias. A gente cuida da direção criativa, do conteúdo e dos canais, mês a mês.', ['Planejamento e direção criativa','Produção de conteúdo','Gestão de canais'], 'h1'),
 ('Direção criativa', 'direcao-criativa', 'Por projeto ou mensal', 'Para a empresa que tem uma campanha, um lançamento ou uma feira pela frente e precisa de uma ideia forte, bem executada. A gente cria o conceito e dirige a produção até o fim.', ['Conceito criativo','Direção de arte','Direção de foto e vídeo'], 'h3'),
 ('Consultoria de marketing', 'consultoria-de-marketing', 'Formato flexível', 'Para a liderança que quer experiência ao lado na hora de decidir. Kauê Grasnievicz conduz de perto, com visão de marca e de negócio.', ['Planejamento estratégico','Encontros semanais','Imersões com a liderança'], 'h2')]

P, G, C, D = 'Posicionamento', 'Gestão de marca', 'Consultoria', 'Direção criativa'
CASES = [
 ('introduce','Introduce','Cibersegurança B2B','Recorde de faturamento e a maior comunidade de cibersegurança do Brasil.',[('2 anos','seguidos de recorde de faturamento'),('1.500+','membros na Guardiões Digitais')],'introduce',[C,G]),
 ('soprano','Soprano','Indústria','Uma gigante da indústria com as pessoas à frente dos produtos.',[('+456%','de engajamento no Instagram'),('50 mil','seguidores no Instagram')],'soprano',[P,G]),
 ('dsf-advogados','DSF Advogados','Advocacia','Quase cinco décadas de reputação, agora também no digital.',[('Top 3','entre os escritórios mais lembrados do RS'),('Recorde','de contatos gerados no digital')],'dsf',[P,G]),
 ('neomot','Neomot','Prédios inteligentes','Muito além do elevador.',[('Imersão','diagnóstico e workshop com a liderança'),('Plano','para levar a nova marca ao mercado')],'neomot',[P]),
 ('zen-design-milao','Zen Design','Design para a casa','Uma marca brasileira no Salone del Mobile de Milão.',[('1ª vez','da marca em Milão'),('2025','lançamento da Zen Pet Collection')],'zen-milao',[D]),
 ('patie','Patiê','Sobremesas autorais','A mensagem que apresenta a Patiê a investidores e ao varejo.',[('Clareza','na mensagem central da marca'),('Pitch deck','para investidores e varejo')],'patie',[D]),
 ('ampf','AMPF','Associação','Força que não recua.',[('Onça-pintada','símbolo de força, garra e resistência'),('Brandbook','e sistema de marca completo')],'ampf',[P]),
 ('vino-verace','Vino Verace','Vinhos premium','De R$ 20 mil para R$ 672 mil no mês.',[('33,6x','de crescimento, no recorde de Black Friday'),('1.000+','rótulos de 30 países')],'vino-verace',[C,G]),
 ('garbo','Garbo','Vinícola','Um clube de vinhos que virou comunidade de marca.',[('R$ 700 mil+','de receita anual gerada pelo clube'),('Comunidade','de clientes apaixonados pela marca')],'garbo',[G]),
 ('valento','Valento','Cosméticos e educação','A alavanca do barbeiro profissional.',[('4','submarcas sob uma mesma marca'),('Rebranding','com plataforma visual e brandbook')],'valento',[P]),
 ('farol','Farol','Gestão de barbearias','Dados que iluminam decisões.',[('Referência','em gestão de barbearias'),('Brandbook','e identidade visual')],'farol',[P]),
 ('vallontano','Vallontano','Vinícola','Uma imagem à altura do vinho.',[('Direção criativa','com posicionamento claro e verdadeiro')],'vallontano',[P,G,D]),
 ('santa-clara','Santa Clara','Cooperativa','1º Concurso de Sustentabilidade Criativa.',[('58','projetos inscritos'),('R$ 35 mil','em prêmios para alunos e professores')],'santa-clara',[D])]

PESSOAS = [('Esdras Moreira','Consultor de negócios','esdras-moreira'),('Mauricio Gimenes','Consultor de vendas','mauricio-gimenes'),('Rodolfo da Costa','Inteligência estratégica','rodolfo-da-costa'),('Marcius Dal Bó','Conselheiro de marketing','marcius-dal-bo'),('Marlon Vieira','Gestão de marketing','marlon-vieira'),('Luis Fernando Menti','Growth e negócios digitais','luis-fernando-menti'),('Ghost ID Studio','Ariel de Carli, branding','ghost-id'),('Studio Mateus Araújo','Comunicação visual','studio-mateus-araujo'),('Tainan Ferrari','Caligrafia e lettering','tainan-ferrari'),('Jonas Schmitt','Estratégia e design de marca','jonas-schmitt'),('Alexandre Brusa','Redação publicitária','alexandre-brusa'),('Claudia Schroeder','Estratégia criativa e redação','estrategia-criativa'),('Lucas Miotto','Desenvolvimento web','lucas-miotto')]

VALORES = [
 ('1 milha a mais', 'A gente vai além do combinado. É sobre fazer com excelência, de todo o coração.'),
 ('Não tememos a verdade', 'Ela é a substância insubstituível da comunicação.'),
 ('Primeiro quem, depois o quê', 'As pessoas vêm primeiro. O foco é o cliente, e o nosso trabalho é servir.'),
 ('Nada grande é feito sozinho', 'Cada pessoa no seu lugar de potência, unida às outras pelo mesmo objetivo.')]
valores = ''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in VALORES)

def vid(v, cls='fill'):
    return f'<video class="{cls}" muted loop playsinline preload="none" poster="video/home/{v}.jpg" src="video/home/{v}.mp4" data-auto></video>'
def j(it): return ''.join(it)

old = open(os.path.join(ROOT, 'servicos', 'posicionamento-de-marca.html'), encoding='utf-8').read()
import re
defs = {k: re.search(r'<symbol id="%s".*?</symbol>' % k, old, re.S).group(0) for k in ('sym', 'arr')}

clientes = j(f'<li><img src="logos/faixa/{a}.png" alt="{e(n)}" loading="lazy"></li>' for a, n in LOGOS)
tri_h = j(f'<button type="button"{" class=on" if i == 0 else ""}>{t[0]}</button>' for i, t in enumerate(TRIADE))
tri_c = j(f'<div{" class=on" if i == 0 else ""}><p>{t[1]}</p><div><h3>{t[2]}</h3><p>{t[3]}</p></div></div>' for i, t in enumerate(TRIADE))
tri_v = j(vid(t[4], 'fill on' if i == 0 else 'fill') for i, t in enumerate(TRIADE))
serv = j(f'''<article{" class=on" if i == 0 else ""}><img class="fill" src="img/historia/{s[5]}.jpg" alt="" loading="lazy"><div class="c"><h3><button type="button">{s[0]}</button></h3><div class="in"><p>{s[3]}</p><p class="tm">{s[2]}</p><ul>{j(f"<li>{x}</li>" for x in s[4])}</ul><a class="go" href="servicos/{s[1]}.html">Conhecer o serviço</a></div></div></article>
''' for i, s in enumerate(SERVICOS))
filt = j(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}">{f}</button>' for i, f in enumerate(['Todos', P, G, C, D]))
cases = j(f'''<li data-f="{'|'.join(c[6])}"{" class=on" if i == 0 else ""}><button type="button" aria-expanded="{"true" if i == 0 else "false"}">{e(c[1])}<small>{c[2]}</small></button><div class="m"><div class="view"><div class="fr">{vid(c[5])}</div><h3>{c[3]}</h3><div class="kp">{j(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in c[4])}</div><a class="go" href="cases/{c[0]}.html">Ver o case {e(c[1])}</a></div></div></li>
''' for i, c in enumerate(CASES))
gente = j(f'<li><img class="fill" src="img/eco/{a}.jpg" alt="" loading="lazy"><span><b>{n}</b>{p}</span></li>' for n, p, a in PESSOAS)
def campo(i, n, lab, attrs, erro, tipo='text'):
    return f'<label class="f"><span>{lab}</span><input id="{i}" name="{n}" type="{tipo}" required {attrs} aria-describedby="{i}-e"><small id="{i}-e" class="er" hidden>{erro}</small></label>'
def sel(i, n, lab, ops, erro, req=True):
    return f'<label class="f"><span>{lab}</span><select id="{i}" name="{n}"{" required" if req else ""} aria-describedby="{i}-e"><option value=""{" disabled" if req else ""} selected>Selecione</option>{j(f"<option>{o}</option>" for o in ops)}</select><small id="{i}-e" class="er" hidden>{erro}</small></label>'
form = (campo('f-nome','nome','Seu nome','autocomplete="name"','Escreva seu nome.') + campo('f-empresa','empresa','Empresa','autocomplete="organization"','Escreva o nome da empresa.')
  + campo('f-cargo','cargo','Cargo','autocomplete="organization-title"','Escreva seu cargo.') + campo('f-email','email','E-mail','autocomplete="email" inputmode="email"','Confira o e-mail. Exemplo: voce@empresa.com.br','email')
  + sel('f-fat','faturamento','Faturamento anual (opcional)',['Até R$ 1 milhão','De R$ 1 a 5 milhões','De R$ 5 a 20 milhões','De R$ 20 a 100 milhões','Acima de R$ 100 milhões'],'Escolha uma faixa de faturamento.', False)
  + sel('f-int','interesse','O que está na sua mesa hoje?',['O cliente só fala em preço','O mercado ainda nos vê como éramos','A próxima geração vai assumir a empresa','Vamos entrar em um mercado novo','Temos mais de uma marca para organizar','Outro assunto, prefiro conversar'],'Escolha uma opção.')
  + '<label class="f full"><span>Em que momento a empresa está? (opcional)</span><textarea id="f-msg" name="mensagem" rows="3"></textarea></label>')

HTML = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cooltivo</title>
<meta name="description" content="">
<link rel="icon" href="img/favicon.svg">
<link rel="preload" as="image" href="video/capa-2-poster.jpg">
<link rel="stylesheet" href="assets/home.css?v=12">
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>{defs['sym']}{defs['arr']}</defs></svg>
<header class="nav" id="nav"><a class="logo" href="#topo" aria-label="Cooltivo, início">{SYM}cooltivo<small>estúdio</small></a><button id="mb" type="button" aria-expanded="false" aria-controls="menu">Menu</button><ul id="menu"><li><a href="#entregas">Serviços</a></li><li><a href="#cases">Cases</a></li><li><a href="#rede">Ecossistema</a></li><li><a href="#historia">Nossa história</a></li><li><a href="#contato">Contato</a></li></ul></header>
<main>
<section class="open" id="topo"><div class="stage" id="stage"><svg class="par l" viewBox="205 295 170 488" aria-hidden="true"><path fill="currentColor" d="M298 781C245 727 219 667 210 594 207 573 206 531 208 509 214 426 244 352 290 306L300 297H372C334 346 316 377 300 419 291 442 284 472 280 499 278 516 278 562 280 578 289 654 316 715 368 781Z"/></svg><div class="film"><video class="fill" id="capa" muted loop playsinline autoplay poster="video/capa-2-poster.jpg" src="video/capa-2.mp4" data-auto></video></div><svg class="par r" viewBox="705 295 170 488" aria-hidden="true"><path fill="currentColor" d="M782 781C835 727 861 667 870 594 873 573 874 531 872 509 866 426 836 352 790 306L780 297H708C746 346 764 377 780 419 789 442 796 472 800 499 802 516 802 562 800 578 791 654 764 715 712 781Z"/></svg><div class="tit"><h1>Cultivamos marcas que resistem ao tempo.</h1></div><div class="q"><p>Para seu negócio <span>valer mais,</span> <span>vender melhor</span> <span>e durar mais.</span></p></div><div class="sub"><p class="dep">Marketing &amp; Marca.</p><a class="btn" href="#contato">Fazer diagnóstico de marca {ARR}</a></div></div></section>

<section class="cli" id="clientes"><h2>+ de 100 cases já passaram pela Cooltivo</h2><ul>{clientes}</ul></section>

<section class="trs" id="trs" aria-label="Marca que vale mais, vende melhor e dura mais"><div class="pin"><div class="l"><h2 id="th">{tri_h}</h2><div class="cx" id="cx">{tri_c}</div></div><div class="r" id="tr">{tri_v}</div></div></section>

<section class="srv" id="entregas"><div class="w"><h2>Como podemos trabalhar juntos.</h2><p class="lead"><b>Marca e marketing na mesma mesa.</b><br>Projetos com começo e fim para tomar decisões importantes. Contratos contínuos para sustentar o que foi decidido.</p><div class="pn" id="pn">{serv}</div></div></section>

<section class="work" id="cases"><div class="w"><div class="top"><h2>O que mudou em cada empresa.</h2><div class="fil" id="fil" role="group" aria-label="Filtrar por serviço">{filt}</div></div><div class="idx"><div><ul id="idx">{cases}</ul><a class="go" href="cases/">Ver todos os cases</a></div><div class="view dsk" id="view" aria-live="polite"></div></div></div></section>

<section class="red" id="rede"><div class="w"><h2>Nada grande é feito sozinho.</h2><p class="lead"><b>Ecossistema de soluções integradas para negócios.<br>Montamos o time ideal para o projeto.</b></p><p class="lead">São 20 parceiros de confiança em negócios, criação, tecnologia e mídia. A Cooltivo entende o que o projeto precisa resolver, escolhe quem deve estar na mesa e responde pela entrega.</p><ul class="fc">{gente}<li class="al"><a href="comunidade/"><strong>20</strong>Conheça os parceiros</a></li></ul><p class="ot">Também com a gente: Alba Arte, Vitral Filmes, Balsa Produtora, Fabu Design, Triacca, Impulse Company e Dinâmica.</p></div></section>

<section class="his" id="historia"><div class="w g"><div class="ph car" id="car" role="group" aria-label="Fotos do dia a dia da Cooltivo"><img class="fill on" src="img/time.jpg" alt="Time da Cooltivo trabalhando no jardim" style="object-position:55% 50%" loading="lazy"><img class="fill" src="img/historia/car-camera.jpg" alt="Kauê e parceiros conferem a gravação na câmera" style="object-position:50% 0" loading="lazy"><img class="fill" src="img/historia/car-mesa.jpg" alt="Post-its sobre o mapa de alternativas em um workshop" style="object-position:50% 50%" loading="lazy"><img class="fill" src="img/historia/car-fala.jpg" alt="Kauê apresenta a pesquisa para clientes" style="object-position:50% 0" loading="lazy"><div class="pt"><button type="button" aria-label="Ver foto 1 de 4" aria-current=true><i></i></button><button type="button" aria-label="Ver foto 2 de 4"><i></i></button><button type="button" aria-label="Ver foto 3 de 4"><i></i></button><button type="button" aria-label="Ver foto 4 de 4"><i></i></button></div></div><div class="tx"><p class="tm">Nosso propósito</p><h2 class="pr">Cultivar e guardar marcas que resistem ao tempo, para que deem fruto às pessoas, aos negócios e à sociedade.</h2><p>Tudo começa por saber quem a empresa é. Daí saem um posicionamento único, uma mensagem clara e um ecossistema forte. Escolher uma posição e sustentá-la, mesmo quando ela ainda parece estranha, é o que mantém a marca viva quando as tendências passam.</p><p>Por isso unimos dois olhares que quase sempre trabalham separados: o de marca, que define quem o negócio é e por que ele importa, e o de marketing, que transforma isso em venda, margem e crescimento.</p><div class="nu"><p><b>+100</b>projetos</p><p><b>20</b>parceiros no ecossistema</p></div></div></div>
<div class="w au"><blockquote>“A comunicação é uma das ferramentas mais poderosas para transformar pessoas, sociedade e negócios.”</blockquote><div><h3>Kauê Grasnievicz</h3><p>Cofundador e diretor da Cooltivo. Estrategista com mais de 10 anos de marketing, especialista em marca e comunicação. Foi gerente de marketing de uma grande rede hoteleira e líder de digital de uma agência que atendia grandes marcas gaúchas.</p><a class="go" href="https://www.linkedin.com/in/kauegrasnievicz/" target="_blank" rel="noopener">Ver no LinkedIn</a></div></div></section>

<section class="vlr" id="valores"><div class="w"><h2>Nossos valores.</h2><ol>{valores}</ol></div></section>

<section class="met" id="metodo" aria-label="Nosso método"><video id="met" class="fill" playsinline preload="none" poster="video/metodo-3cs.jpg" src="video/metodo-3cs.mp4"></video><button id="play" type="button" aria-label="Assistir ao vídeo do método, 38 segundos"></button></section>

<section class="end cta" id="contato"><div class="w"><div class="fg"><div class="ch"><h2>Vamos cultivar uma marca forte juntos?</h2><p class="lead">Conte em que momento a empresa está e agende uma conversa de 30 minutos com o nosso diretor. Ele analisa o cenário atual com você e apresenta um primeiro diagnóstico da sua marca.</p><ul><li><span>WhatsApp</span><a href="https://wa.me/5554991000102" target="_blank" rel="noopener">(54) 9.9100-0102</a></li><li><span>E-mail</span><a href="mailto:kaue@cooltivo.com.br">kaue@cooltivo.com.br</a></li></ul></div>
<form id="leadForm" novalidate>{form}<div class="full"><button class="btn fsend" type="submit"><span>Pedir diagnóstico de marca</span> {ARR}</button><p class="fnote">Suas respostas vão direto para a equipe da Cooltivo. A gente responde em até 1 dia útil.</p><p class="ferr" id="fErr" role="alert" hidden></p></div></form></div></div></section>
</main>
<footer class="ft"><div class="w"><div class="cols"><a class="logo" href="#topo" aria-label="Cooltivo, início">{SYM}cooltivo<small>estúdio</small></a><div><h2>Serviços</h2><a href="servicos/posicionamento-de-marca.html">Posicionamento</a><a href="servicos/gestao-de-marca.html">Gestão de marca</a><a href="servicos/direcao-criativa.html">Direção criativa</a><a href="servicos/consultoria-de-marketing.html">Consultoria de marketing</a></div><div><h2>Cooltivo</h2><a href="cases/">Cases</a><a href="tese.html">Nossa tese</a><a href="comunidade/">Ecossistema</a><a href="talentos/">Talentos</a></div><div><h2>Acompanhe</h2><a href="https://www.instagram.com/cooltivoestudio/" target="_blank" rel="noopener">Instagram</a><a href="https://www.linkedin.com/in/kauegrasnievicz/" target="_blank" rel="noopener">LinkedIn</a></div></div><div class="bs"><span>Nothing great is made alone</span><span>Made in Rio Grande do Sul</span><span>© 2027 Cooltivo</span></div></div></footer>
{footer_fab.FAB('')}
<script src="assets/home.js?v=8" defer></script>
</body>
</html>
'''
open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(HTML)
print('ok index.html')
