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

# ---------- método e entrega ----------
# não importar build_servicos aqui: ele regrava cases/ e servicos/ no formato antigo
SV = [('posicionamento-de-marca', 'Posicionamento de marca', 'Projeto pontual, 6 a 8 semanas'), ('gestao-de-marca', 'Gestão de marca', 'Contrato recorrente, 6 a 12 meses'),
 ('direcao-criativa', 'Direção criativa', 'Por projeto ou mensal, formato flexível'), ('consultoria-de-marketing', 'Consultoria de marketing', 'Pontual ou recorrente, formato flexível')]
ENT = [  # resultado, o que a gente entrega, explicação, pergunta, vídeo, case
 ('Vale mais', 'Posicionamento único', 'O lugar que a sua empresa ocupa na cabeça do cliente e que nenhum concorrente consegue ocupar.', 'Por que escolher a sua empresa?', 'neomot', 'neomot', 'Neomot'),
 ('Vende melhor', 'Mensagem clara', 'A forma de dizer isso que qualquer pessoa entende de primeira: o cliente, o vendedor, o pessoal da produção e a próxima geração da família.', 'Como a sua empresa conta isso?', 'introduce', 'introduce', 'Introduce'),
 ('Dura mais', 'Ecossistema forte', 'Todos os lugares onde a marca aparece contando a mesma história: site, Instagram, LinkedIn, catálogo, apresentação de vendas, feira e fachada.', 'Onde o cliente encontra essa mensagem?', 'dsf', 'dsf-advogados', 'DSF Advogados')]
ent = ''.join(f'<article class="et"><div class="fr"><video class="fill" muted loop playsinline preload="none" poster="video/home/{v}.jpg" src="video/home/{v}.mp4" aria-hidden="true" data-auto></video></div><div class="tx"><h3>{r}</h3><div class="ex"><h4>{o}</h4><p>{t}</p><p class="qt">{q}</p><a class="go" href="cases/{s}.html">Ver o case {n}</a></div></div></article>' for r, o, t, q, v, s, n in ENT)
c3 = ''.join(f'<li><h3>{n}</h3><h4>{s}</h4><p>{t}</p></li>' for n, s, t in zip(['Context', 'Concept', 'Craft'], ['Entender antes de criar', 'Decidir junto', 'Executar com excelência'], ['Conversamos com sócios, time e clientes e estudamos o mercado.', 'A liderança decide, em um workshop, como a empresa quer ser lembrada.', 'Levamos a decisão para tudo o que o cliente vê e acompanhamos até a entrega.']))
ou = ''.join(f'<a href="servicos/{a}.html"><b>{b}</b><span>{c}</span></a>' for a, b, c in SV)
pagina('metodo.html', f"""<section class="hs" id="topo"><div class="w"><h1>Método e entrega.</h1><p class="lead">Entender antes de criar, decidir junto e executar com excelência, para a sua marca valer mais, vender melhor e durar mais.</p></div></section>
<section class="cs ent" id="entrega"><div class="w"><h2>O que a gente entrega</h2>{ent}</div></section>
<section class="cm mtd" id="metodo"><div class="w"><h2>Como a gente trabalha</h2><ol>{c3}</ol></div></section>
<section class="met" aria-label="Vídeo do nosso método"><video id="met" class="fill" playsinline preload="none" poster="video/metodo-3cs.jpg" src="video/metodo-3cs.mp4"></video><button id="play" type="button" aria-label="Assistir ao vídeo do método, 38 segundos"></button></section>
<nav class="ou q4" aria-label="Serviços">{ou}</nav>
<section class="fim cta" id="contato"><div class="w"><h2>Vamos cultivar uma marca forte juntos?</h2><div><p class="lead">Conte o momento do seu negócio. A gente começa entendendo o contexto.</p><a class="btn" href="./#contato">Falar com a Cooltivo {ARR}</a></div></div></section>""",
 '\n<link rel="stylesheet" href="assets/metodo.css?v=1">', 'metodo', """<script>document.getElementById('play').onclick=e=>{const v=document.getElementById('met');v.controls=true;v.play().catch(()=>{});e.currentTarget.hidden=true;v.focus()}</script>""")
