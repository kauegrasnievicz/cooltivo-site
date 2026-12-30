"""Gera conversa.html e refaz a moldura (menu, capa, chamada final, rodapé) de tese.html no padrão do site.
O artigo da tese mora no próprio tese.html, dentro de <div class="layout">. Rodar depois de build_internas e antes de seo_static."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = lambda f: os.path.join(ROOT, f)
rd = lambda f: open(R(f), encoding='utf-8').read()
home = rd('index.html')
NAV = re.search(r'<header class="nav".*?</header>', home, re.S).group(0).replace('href="#topo"', 'href="./"').replace('<a href="#', '<a href="./#')
FT = re.search(r'<footer class="ft">.*?</footer>', home, re.S).group(0).replace('href="#topo"', 'href="./"')
CLI = re.search(r'<section class="cli".*?<ul>(.*?)</ul>', home, re.S).group(1)
CSS = re.findall(r'<link rel="stylesheet" href="assets/(?:home|movimento|paleta)\.css[^>]*>', home); assert len(CSS) == 3
JS = re.search(r'<script src="assets/movimento\.js[^>]*></script>', home).group(0)
MV = re.search(r'<script>document\.documentElement\.classList\.add\("mv"\).*?</script>', home).group(0)
V = 16
ARR = '<svg aria-hidden="true"><use href="#arr"/></svg>'
tese = rd('tese.html')
DEFS = re.search(r'<svg width="0" height="0".*?</svg>', re.sub(r'</symbol>\s*', '</symbol>', tese), re.S)
DEFS = tese[tese.index('<svg width="0" height="0"'):tese.index('</defs>') + 7] + '\n</svg>'

def pagina(f, corpo, extra='', cls='', js=''):
    nav = NAV.replace(f'href="{f}"', f'href="{f}" aria-current="page"')
    css = CSS[0] + f'\n<link rel="stylesheet" href="assets/interna.css?v={V}">\n' + CSS[1] + '\n' + CSS[2] + extra
    h = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cooltivo</title>
<meta name="description" content="">
<link rel="icon" href="img/favicon.svg">
{css}
{MV}
</head>
<body class="{cls}">
{DEFS}
{nav}
<main>
{corpo}
</main>
{FT}
<script src="assets/interna.js?v={V}" defer></script>
{JS}
{js}
</body>
</html>
"""
    open(R(f), 'w', encoding='utf-8').write(h); print('ok', f)

# ---------- tese ----------
art = re.search(r'<div class="layout">.*?</article>\s*</div>', tese, re.S).group(0)
pagina('tese.html', f"""<div class="progress" id="progress" aria-hidden="true"></div>
<section class="hs" id="topo"><div class="w"><h1>Marcas que resistem ao tempo.</h1><p class="lead">Por que algumas marcas atravessam gerações enquanto outras somem na próxima trend. A tese da Cooltivo, explicada com os livros, as pesquisas e os cases que a sustentam.</p></div></section>
<section class="num"><div class="w"><p><b>34 min</b>de leitura</p><p><b>13</b>capítulos</p><p><b>26</b>livros comentados</p><p><b>25+</b>marcas analisadas</p></div></section>
{art}
<section class="fim cta" id="contato"><div class="w"><h2>Qual marca vamos cultivar juntos?</h2><div><p class="lead">Conte o momento do seu negócio. A gente começa entendendo o contexto.</p><a class="btn" href="./#contato">Falar com a Cooltivo {ARR}</a></div></div></section>""",
 '\n<link rel="stylesheet" href="assets/tese.css?v=1">', 'tese', """<script>
/* Barra de leitura e capítulo atual no sumário */
(function(){
  const bar=document.getElementById('progress'),art=document.querySelector('article');let busy=false;
  const upd=()=>{busy=false;const r=art.getBoundingClientRect(),p=Math.min(1,Math.max(0,(innerHeight*.5-r.top)/r.height));bar.style.transform=`scaleX(${p.toFixed(4)})`};
  upd();addEventListener('scroll',()=>{if(!busy){busy=true;requestAnimationFrame(upd)}},{passive:true});addEventListener('resize',upd);
  const links=[...document.querySelectorAll('.toc a')],map=new Map(links.map(a=>[a.getAttribute('href').slice(1),a]));
  const io=new IntersectionObserver(es=>es.forEach(e=>{const a=map.get(e.target.id);if(e.isIntersecting&&a){links.forEach(x=>x.classList.remove('on'));a.classList.add('on')}}),{rootMargin:'-35% 0px -60% 0px'});
  document.querySelectorAll('article > section[id]').forEach(s=>io.observe(s));
  document.querySelectorAll('.toc-m a').forEach(a=>a.addEventListener('click',()=>a.closest('details').open=false));
})();
</script>""")

# ---------- conversa ----------
def campo(i, lab, attrs, erro): return f'<label class="f"><span>{lab}</span><input id="{i}" required {attrs} aria-describedby="{i}-e"><small id="{i}-e" class="er" hidden>{erro}</small></label>'
def sel(i, lab, ops, full=''): return f'<label class="f{full}"><span>{lab}</span><select id="{i}" required aria-describedby="{i}-e"><option value="" disabled selected>Selecione</option>{"".join(f"<option>{o}</option>" for o in ops)}</select><small id="{i}-e" class="er" hidden>Escolha uma opção.</small></label>'
form = (campo('l-nome', 'Nome', 'autocomplete="name"', 'Escreva seu nome.') + campo('l-whats', 'WhatsApp', 'type="tel" autocomplete="tel"', 'Escreva o número com DDD.')
 + campo('l-email', 'E-mail', 'type="email" autocomplete="email"', 'Confira o e-mail. Exemplo: voce@empresa.com.br') + campo('l-empresa', 'Empresa', 'autocomplete="organization"', 'Escreva o nome da empresa.')
 + sel('l-fat', 'Faturamento anual', ['Até R$ 1 milhão', 'De R$ 1 a 5 milhões', 'De R$ 5 a 10 milhões', 'De R$ 10 a 25 milhões', 'Acima de R$ 25 milhões'])
 + sel('l-seg', 'Segmento', ['Indústria', 'Agronegócio', 'Varejo e e-commerce', 'Vinícola, alimentos e bebidas', 'Serviços B2B', 'Outro'])
 + sel('l-int', 'O que você procura?', ['Posicionamento e branding', 'Comunicação digital e conteúdo', 'Os dois', 'Ainda não sei, quero conversar'], ' full'))
def linha(slug, v, nome, n, t):
    return f'<a class="ln" href="cases/{slug}.html"><span class="fr"><video class="fill" muted loop playsinline preload="none" poster="video/home/{v}.jpg" src="video/home/{v}.mp4" data-auto></video></span><span class="tx"><small>{nome}</small><b>{n}</b><i>{t}</i></span></a>'
pagina('conversa.html', f"""<section class="hc wd" id="topo"><div class="t"><h1>Sua marca pode vender melhor, valer mais e durar mais.</h1><div><p class="lead">Marca e marketing no mesmo plano, para a empresa que quer crescer sem disputar só por preço.</p><a class="btn" href="#form">Agendar diagnóstico de 30 min {ARR}</a></div></div><div class="md"><video class="fill" autoplay muted loop playsinline preload="metadata" poster="video/capa-poster.jpg" src="video/capa.mp4" aria-hidden="true" data-auto></video></div></section>
<section class="num"><div class="w"><p><b>100+</b>projetos</p><p><b>20</b>parceiros no ecossistema</p></div></section>
<section class="cli" aria-label="Marcas que já cultivamos"><h2>Marcas que já cultivamos</h2><ul>{CLI}</ul></section>
<section class="cm"><div class="w"><h2>Quem tem marca não briga por preço.</h2><ol><li><h3>Diferenciação</h3><p>Um posicionamento claro faz o cliente escolher a sua empresa pelo valor, e não pela etiqueta.</p></li><li><h3>Reconhecimento</h3><p>Uma mensagem consistente faz a sua marca ser lembrada na hora em que o cliente precisa.</p></li><li><h3>Fidelização</h3><p>Conteúdo e relacionamento transformam clientes em defensores da marca e geram boca a boca.</p></li></ol></div></section>
<section class="cs res" aria-label="Resultados"><div class="w">{linha('soprano', 'soprano', 'Soprano', '+456%', 'de crescimento no engajamento de uma gigante da indústria')}{linha('dsf-advogados', 'dsf', 'DSF Advogados', 'Recorde', 'em geração de leads para um dos escritórios mais admirados do RS')}{linha('introduce', 'introduce', 'Introduce', '2 anos', 'seguidos de recorde de faturamento em cibersegurança B2B')}</div></section>
<section class="end cta cvs" id="form"><div class="w"><div class="fg"><div class="ch"><h2>Agende um diagnóstico da sua marca.</h2><p class="lead">Uma reunião de diagnóstico de <b>30 minutos</b> para entender o momento atual da sua marca e os movimentos necessários para ela crescer.</p><ol><li>Você preenche o formulário e a conversa abre no nosso WhatsApp.</li><li>Marcamos a reunião de diagnóstico, de 30 minutos, com o Kauê, estrategista e cofundador.</li><li>Entendemos o momento atual da sua marca e mostramos os movimentos necessários.</li></ol><p class="mp">Quer chegar à reunião com tudo mapeado? <a href="diagnostico-de-marca.html">Responda o diagnóstico completo (cerca de 10 min)</a>.</p></div>
<form id="lpForm" novalidate>{form}<div class="full"><button class="btn fsend" type="submit"><span>Agendar meu diagnóstico</span> {ARR}</button><p class="fnote">Ao enviar, a conversa abre no WhatsApp para combinarmos o melhor horário.</p></div></form></div></div></section>""",
 js="""<script>
(function(){
  const f=document.getElementById('lpForm'),$=id=>document.getElementById(id),ids=['l-nome','l-whats','l-email','l-empresa','l-fat','l-seg','l-int'],g=id=>$(id).value.trim();
  const okay=id=>{const v=g(id);return !!v&&($(id).type!=='email'||/^\\S+@\\S+\\.\\S+$/.test(v))};
  const mark=id=>{const o=okay(id);$(id).classList.toggle('bad',!o);$(id).setAttribute('aria-invalid',!o);$(id+'-e').hidden=o;return o};
  ids.forEach(id=>{$(id).addEventListener('change',()=>mark(id));$(id).addEventListener('input',()=>{if($(id).classList.contains('bad')&&okay(id))mark(id)})});
  f.addEventListener('submit',e=>{
    e.preventDefault();const bad=ids.filter(id=>!mark(id));if(bad.length){$(bad[0]).focus();return}
    const t=`Olá, Cooltivo! Quero agendar a reunião de diagnóstico de 30 minutos.\\n\\n*Nome:* ${g('l-nome')}\\n*WhatsApp:* ${g('l-whats')}\\n*E-mail:* ${g('l-email')}\\n*Empresa:* ${g('l-empresa')}\\n*Faturamento anual:* ${g('l-fat')}\\n*Segmento:* ${g('l-seg')}\\n*Procuro:* ${g('l-int')}`;
    const url='https://wa.me/5554991000102?text='+encodeURIComponent(t);
    const w=window.open(url,'_blank');if(w){try{w.opener=null}catch(_){}}else location.href=url;
  });
})();
</script>""")

# ---------- tríade de valor ----------
# não importar build_servicos aqui: ele regrava cases/ e servicos/ no formato antigo
# dados: tese.html (referências 18, 72, 73, 8) e palestra de 14/11/2026 "Por que eu devo escolher a tua marca?"
SV = [('posicionamento-de-marca', 'Posicionamento de marca', 'Projeto pontual, 6 a 8 semanas'), ('gestao-de-marca', 'Gestão de marca', 'Contrato recorrente, 6 a 12 meses'),
 ('direcao-criativa', 'Direção criativa', 'Por projeto ou mensal, formato flexível'), ('consultoria-de-marketing', 'Consultoria de marketing', 'Pontual ou recorrente, formato flexível')]
TRI = [
 dict(r='Vale mais', o='Posicionamento único', q='Por que escolher a sua empresa?',
  t='O lugar que a sua empresa ocupa na cabeça do cliente e que nenhum concorrente consegue ocupar. Para ficar de pé, ele passa por três testes ao mesmo tempo.',
  d=[('Verdadeiro', 'Para você: o que a marca e o negócio nasceram para ser.'), ('Diferente', 'Para o mercado: um jeito seu de jogar o jogo que a categoria inteira joga.'), ('Relevante', 'Para o cliente: o problema que você resolve, na razão e na emoção.')],
  n=[('+37%', 'é quanto a mais paga por uma marca vista como diferente quem escolhe pela marca. Entre quem escolhe pelo preço, ainda são 14% a mais.')],
  f=('Kantar', 'https://www.kantar.com/north-america/inspiration/brands/why-and-how-should-you-measure-brand-equity')),
 dict(r='Vende melhor', o='Mensagem clara', q='Como a sua empresa conta isso?',
  t='A forma de dizer isso que qualquer pessoa entende de primeira: o cliente, o vendedor, o pessoal da produção e a próxima geração da família. O herói da história é o cliente. A marca é o guia.',
  d=[('Clara', 'Cabe em uma frase e qualquer pessoa consegue repetir.'), ('Relevante', 'Fala direto com quem precisa ouvir, com as palavras dele.'), ('Atraente', 'Mostra por que você é a melhor escolha para aquela pessoa.')],
  n=[('+86%', 'de chance de compra para as marcas que mais simplificam a decisão do cliente. A chance de indicação é 115% maior.')],
  f=('CEB, na Harvard Business Review, 2012', 'https://hbr.org/2012/05/to-keep-your-customers-keep-it-simple')),
 dict(r='Dura mais', o='Ecossistema forte', q='Onde o cliente encontra essa mensagem?',
  t='Todos os lugares onde a marca aparece contando a mesma história, ano após ano. É a parte mais difícil de copiar, porque o que se constrói ali é relação.',
  d=[('Canais', 'Site, Instagram, LinkedIn, catálogo, apresentação de vendas, feira e fachada.'), ('Conteúdo', 'Histórias que têm valor por si só, com gente de verdade.'), ('Comunidade', 'Clientes que se sentem parte, compram de novo e indicam.')],
  n=[('95%', 'dos compradores de empresas não estão comprando agora. Quando chegar a hora, eles vão atrás de quem já conhecem.')],
  f=('John Dawes, Ehrenberg-Bass Institute, 2021', 'https://www.marketingweek.com/peter-weinberg-jon-lombardo-95-5-rule'))]
FONTE = lambda f: f'<small class="fo">Fonte: <a href="{f[1]}" target="_blank" rel="noopener">{f[0]}</a></small>'
pn = ''.join(f"""<article class="pn" id="frente-{i}" data-i="{i}"><h2>{x['r']}</h2><div class="cp"><h3>{x['o']}</h3><p>{x['t']}</p><dl>{''.join(f'<div><dt>{a}</dt><dd>{c}</dd></div>' for a, c in x['d'])}</dl><p class="qt">{x['q']}</p><div class="dd"><b>{x['n'][0][0]}</b><p>{x['n'][0][1]}{FONTE(x['f'])}</p></div></div></article>""" for i, x in enumerate(TRI, 1))
V3 = [(300, 128, 300, 48, 82), (112, 454, 128, 510, 544), (488, 454, 472, 510, 544)]
svg = '<svg class="tg" viewBox="0 0 600 566" role="group" aria-label="Triângulo da tríade de valor, com a marca no centro">' + '<path class="ed" pathLength="1" d="M300 128L112 454L488 454Z"/>' + ''.join(
 f'<a class="vx" href="#frente-{i}" data-i="{i}"><title>{x["r"]}: {x["o"].lower()}</title><path class="ra" d="M{v[0]} {v[1]}L300 345"/><rect x="{v[2]-128}" y="{v[3]-34}" width="256" height="{100 if i==1 else 98}" fill="transparent"/><circle class="ha" cx="{v[0]}" cy="{v[1]}" r="20"/><circle class="dt" cx="{v[0]}" cy="{v[1]}" r="9"/><text class="a" x="{v[2]}" y="{v[3]}">{x["r"]}</text><text class="b" x="{v[2]}" y="{v[4] if i>1 else v[4]-4}">{x["o"]}</text></a>' for i, (x, v) in enumerate(zip(TRI, V3), 1)) + '<g class="mi"><circle cx="300" cy="345" r="62"/><text class="m" x="300" y="344">Marca</text><text class="g" x="300" y="368">gera valor</text></g></svg>'
def lin(slug, v, nome, res, n, t):
    return f'<a class="ln" href="cases/{slug}.html"><span class="fr"><video class="fill" muted loop playsinline preload="none" poster="video/home/{v}.jpg" src="video/home/{v}.mp4" data-auto></video></span><span class="tx"><small>{res}: {nome}</small><b>{n}</b><i>{t}</i></span></a>'
c3 = ''.join(f'<li><h3>{n}</h3><h4>{s}</h4><p>{t}</p></li>' for n, s, t in [('Context', 'Entender antes de criar', 'Conversamos com sócios, time e clientes e estudamos o mercado.'), ('Concept', 'Decidir junto', 'A liderança decide, em um workshop, como a empresa quer ser lembrada.'), ('Craft', 'Executar com excelência', 'Levamos a decisão para tudo o que o cliente vê e acompanhamos até a entrega.')])
ou = ''.join(f'<a href="servicos/{a}.html"><b>{n}</b><span>{c}</span></a>' for a, n, c in SV)
pagina('triade-de-valor.html', f"""<section class="tv" id="topo"><div class="fx"><h1>Tríade de Valor</h1>{svg}</div><div class="sd"><div class="pn in0" data-i="0"><p class="ab">Toda marca forte resolve três questões: que posição ocupa, o que diz e onde vive.</p><div class="cp"><p>Quando as três trabalham juntas, a marca gera valor para o negócio. Quando não trabalham, sobra disputar preço.</p><div class="dd"><b>14%</b><p>dos compradores de empresas veem diferença entre os fornecedores a ponto de pagar mais por ela. Os outros 86% não veem.{FONTE(('CEB e Google, From Promotion to Emotion, 2013', 'https://www.marketingweek.com/b2b-branding-where-is-the-love/'))}</p></div></div></div>{pn}</div></section>
<section class="cm ft3"><div class="w"><h2>Quando falta um dos três</h2><ol><li><h3>Sem posicionamento</h3><p>A empresa aparece bastante e parece igual às concorrentes. A conversa volta para o preço.</p></li><li><h3>Sem mensagem</h3><p>A empresa é boa, mas ninguém entende por quê. Cada vendedor conta uma história.</p></li><li><h3>Sem ecossistema</h3><p>A ideia está certa e ninguém fica sabendo. O cliente esquece antes da hora de comprar.</p></li></ol></div></section>
<section class="iv"><div class="w"><div><h2>Marca e venda no mesmo plano</h2><p class="lead">Venda traz resultado rápido, que passa. Marca leva meses para aparecer, e fica. As empresas que mais crescem investem nas duas.</p></div><div><div class="sp" role="img" aria-label="46% do investimento em marca e 54% em vendas"><p style="flex:46"><b>46%</b>em construção de marca</p><p style="flex:54"><b>54%</b>em ações de venda</p></div><p class="nt">Divisão do investimento de marketing que mais gerou crescimento em empresas que vendem para empresas.{FONTE(('Les Binet e Peter Field, B2B Institute, 2019', 'https://business.linkedin.com/en-uk/marketing-solutions/blog/posts/B2B-Marketing/2019/How-B2B-marketing-really-drives-growth'))}</p></div></div></section>
<section class="cs"><div class="w"><h2>A tríade na prática</h2>{lin('neomot', 'neomot', 'Neomot', 'Vale mais', 'Muito além do elevador.', 'Uma marca conhecida por elevadores passou a ser apresentada como tecnologia para prédios inteligentes.')}{lin('vino-verace', 'vino-verace', 'Vino Verace', 'Vende melhor', 'De R$ 20 mil para R$ 672 mil no mês.', '33,6 vezes de crescimento, no recorde de Black Friday.')}{lin('introduce', 'introduce', 'Introduce', 'Dura mais', 'Mais de 1.500 membros na comunidade.', 'A Guardiões Digitais ajudou a empresa a bater a meta por dois anos seguidos.')}</div></section>
<section class="cm mtd" id="metodo"><div class="w"><h2>Como a gente chega lá</h2><ol>{c3}</ol></div></section>
<section class="met" aria-label="Vídeo do nosso método"><video id="met" class="fill" playsinline preload="none" poster="video/metodo-3cs.jpg" src="video/metodo-3cs.mp4"></video><button id="play" type="button" aria-label="Assistir ao vídeo do método, 38 segundos"></button></section>
<nav class="ou q4" aria-label="Serviços">{ou}</nav>
<section class="fim cta" id="contato"><div class="w"><h2>Qual das três está faltando na sua empresa?</h2><div><p class="lead">Conte o momento do seu negócio. A gente começa entendendo o contexto.</p><a class="btn" href="./#contato">Falar com a Cooltivo {ARR}</a></div></div></section>""",
 '\n<link rel="stylesheet" href="assets/triade.css?v=1">', 'triade', '<script src="assets/triade.js?v=1" defer></script>')
# endereço antigo da página: leva para o novo
open(R('metodo.html'), 'w', encoding='utf-8').write('<!doctype html>\n<html lang="pt-BR"><head><meta charset="utf-8"><title>Tríade de Valor · Cooltivo Estúdio</title><meta name="robots" content="noindex"><link rel="canonical" href="https://cooltivo.com.br/triade-de-valor"><meta http-equiv="refresh" content="0; url=triade-de-valor.html"></head><body><a href="triade-de-valor.html">Tríade de Valor</a></body></html>\n')
