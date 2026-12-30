"""Redesenha cases/, servicos/, comunidade/ e talentos/ no padrão da home.
Os geradores antigos continuam cuidando dos dados e do <head> (SEO); este troca o corpo e o CSS. Rodar depois deles."""
import os, re, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_cases as bc, build_servicos as bs, build_ecossistema as be, build_talentos as bt, build_home as bh
ROOT = bh.ROOT; e = html.escape; ARR = bh.ARR; SYM = bh.SYM
R = lambda *p: os.path.join(ROOT, *p)
V = 17
MV = 10  # assets/movimento.css e .js, comuns com a home
MVH = '<script>document.documentElement.classList.add("mv");setTimeout(function(){var h=document.documentElement;if(!h.classList.contains("pronto"))h.classList.remove("mv")},3000)</script>'
DEFS = f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>{bh.defs["sym"]}{bh.defs["arr"]}</defs></svg>'
CLIP = {'soprano-digital': 'soprano', 'zen-ana-hickmann': 'zen-expo'}
clip = lambda c: CLIP.get(c['video'], c['video'])
nm = lambda c: c['name'] + (' ' + c['extra'] if c.get('extra') else '')
FIL = {c[0]: c[6] for c in bh.CASES}; FIL['zen-design-expo-revestir'] = [bh.P, bh.D]; FIL['tazza'] = [bh.P, bh.D]  # só na página de cases

def vid(v): return f'<video class="fill" muted loop playsinline preload="none" poster="../video/home/{v}.jpg" src="../video/home/{v}.mp4" data-auto></video>'
def nav(cur):
    L = [('../#entregas', 'Serviços', 's'), ('../triade-de-valor.html', 'Tríade de Valor', 'm'), ('../cases/', 'Cases', 'c'), ('../comunidade/', 'Ecossistema', 'e'), ('../#historia', 'Nossa história', ''), ('../#contato', 'Contato', '')]
    li = ''.join(f'<li><a href="{h}"{" aria-current=page" if k and k == cur else ""}>{t}</a></li>' for h, t, k in L)
    return f'<header class="nav" id="nav"><a class="logo" href="../" aria-label="Cooltivo, página inicial">{SYM}cooltivo<small>estúdio</small></a><button id="mb" type="button" aria-expanded="false" aria-controls="menu" aria-label="Abrir menu"><i></i><i></i><i></i></button><ul id="menu">{li}</ul></header>'
home = open(R('index.html'), encoding='utf-8').read()
FT = re.search(r'<footer class="ft">.*?</footer>', home, re.S).group(0)
FT = FT.replace('href="#topo"', 'href="../"'); FT = re.sub(r'href="(servicos|triade|cases|tese|comunidade|talentos)', r'href="../\1', FT)
def cta(t='Vamos cultivar uma marca forte juntos?', x='Conte o que está na sua mesa e converse 30 minutos com o nosso diretor.'):
    return f'<section class="fim cta"><div class="w"><h2>{t}</h2><div><p class="lead">{x}</p><a class="btn" href="../#contato">Fazer diagnóstico de marca {ARR}</a></div></div></section>'

def save(path, cur, body, cls=''):
    f = R(path); s = open(f, encoding='utf-8').read()
    h = s[:s.index('</head>')]
    h = re.sub(r'<link rel="stylesheet"[^>]*>(<!-- motion -->)?\n?', '', h)
    h = h.replace(MVH + '\n', '')
    h += f'<link rel="stylesheet" href="../assets/home.css?v={V}">\n<link rel="stylesheet" href="../assets/interna.css?v={V}">\n<link rel="stylesheet" href="../assets/movimento.css?v={MV}">\n<link rel="stylesheet" href="../assets/paleta.css?v={MV}">\n{MVH}\n</head>\n'
    open(f, 'w', encoding='utf-8').write(h + f'<body class="{cls}">\n{DEFS}\n{nav(cur)}\n<main>\n{body}\n</main>\n{FT}\n<script src="../assets/interna.js?v={V}" defer></script>\n<script src="../assets/movimento.js?v={MV}" defer></script>\n</body>\n</html>\n')
    print('ok', path)

SEG = {c[0]: c[2] for c in bh.CASES}
# cases em que o parágrafo repetia a lista de entregas
SO_LISTA = {'soprano', 'patie', 'neomot', 'zen-design-expo-revestir', 'dsf-advogados', 'garbo', 'vallontano', 'vino-verace'}
def linha(c):
    a, b = c['nums'][0]; sg = SEG[c['slug']]
    return f'<a class="ln" href="../cases/{c["slug"]}.html"><span class="fr">{vid(clip(c))}</span><span class="tx"><small>{e(nm(c))}, {e(sg[0].lower() + sg[1:])}</small><b>{e(c["title"])}</b><i><strong>{e(a)}</strong> {e(b)}</i></span></a>'

# ---------- cases ----------
for i, c in enumerate(bc.CASES):
    n = bc.CASES[(i + 1) % len(bc.CASES)]; w = c.get('wide')
    som = '' if c.get('nosound') else f'<button class="som" type="button" data-src="../video/cases/{c["video"]}.mp4">Assistir com som</button>'
    gal = [f'../img/cases/{c["slug"]}-{k}.jpg' for k in range(1, 7) if os.path.exists(R('img', 'cases', f'{c["slug"]}-{k}.jpg'))]
    small = c['slug'] in ('garbo', 'vino-verace')
    key = f'<img class="key" src="../img/cases/{c["slug"]}-key.jpg" alt="{e(c["name"])}" loading="lazy">' if os.path.exists(R('img', 'cases', f'{c["slug"]}-key.jpg')) else ''
    g = f'<section class="gal {"h" if w else "v"}{" sm" if small else ""}" aria-label="Imagens do projeto">{key}<div>{"".join(f"<img src={chr(34)}{x}{chr(34)} alt={chr(34)}{chr(34)} loading={chr(34)}lazy{chr(34)}>" for x in gal)}</div></section>' if gal else ''
    col = f'<div><dt>Com</dt><dd>{e(c["collab"].replace(" · ", ", "))}</dd></div>' if c.get('collab') else ''
    aw = f'<div><dt>Reconhecimento</dt><dd>{e(c["award"])}</dd></div>' if c.get('award') else ''
    ab = bc.ABOUT.get(c['slug'], '')
    ig = f'<a class="go" href="{c["ig"]}" target="_blank" rel="noopener">Ver no Instagram</a>' if c.get('ig') else ''
    save(f'cases/{c["slug"]}.html', 'c', f'''<section class="hc {"wd" if w else ""}" id="topo"><div class="t"><p class="mig"><a href="./">Cases</a><span>{e(nm(c))}</span></p><h1>{e(c["title"])}</h1></div><div class="md">{vid(clip(c))}{som}</div></section>
<section class="num"><div class="w">{"".join(f"<p><b>{e(a)}</b>{e(b)}</p>" for a, b in c["nums"])}</div></section>
<section class="his2"><div class="w"><aside><h2>{e(nm(c))}</h2><p>{e(ab)}</p><dl><div><dt>Trabalho</dt><dd>{e(", ".join(c["chips"]))}</dd></div>{col}{aw}</dl>{ig}</aside><div class="cap"><section><h2>O que travava</h2><p>{e(c["desafio"])}</p></section><section><h2>O que a gente fez</h2>{"" if c["slug"] in SO_LISTA else "<p>" + e(c["estrategia"]) + "</p>"}<ul>{"".join(f"<li>{e(x)}</li>" for x in c["fizemos"])}</ul></section><section><h2>O que mudou</h2><p>{e(c["resultado"])}</p></section></div></div></section>
{g}
<a class="prox" href="{n["slug"]}.html"><span class="md">{vid(clip(n))}</span><span class="t"><small>Próximo case: {e(nm(n))}</small><b>{e(n["title"])}</b></span></a>
{cta()}''')

fil = ''.join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}">{f}</button>' for i, f in enumerate(['Todos', bh.P, bh.G, bh.C, bh.D]))
grade = ''.join(f'<li data-f="{"|".join(FIL[c["slug"]])}"><a href="{c["slug"]}.html"><span class="fr">{vid(clip(c))}</span><small>{e(nm(c))}</small><b>{e(c["title"])}</b><i><strong>{e(c["nums"][0][0])}</strong> {e(c["nums"][0][1])}</i></a></li>' for c in bc.CASES)
save('cases/index.html', 'c', f'''<section class="hs" id="topo"><div class="w"><h1>Marcas que resistem ao tempo.</h1><p class="lead">Indústria, tecnologia, vinho, advocacia, alimentos. Em cada case, o que travava, o que a gente fez e o que mudou.</p><div class="fil" id="fil" role="group" aria-label="Filtrar por serviço">{fil}</div></div></section>
<section class="grd"><ul class="w" id="grade">{grade}</ul></section>{cta()}''')

# ---------- serviços ----------
IMG = {'posicionamento-de-marca': 'h6', 'gestao-de-marca': 'h1', 'consultoria-de-marketing': 'h4', 'direcao-criativa': 'h3'}
for s in bs.S:
    L = s.get('lead'); quem = ''
    if L:
        quem = f'''<section class="qm"><div class="w"><img src="{L["img"]}" alt="{e(L["alt"])}" loading="lazy"><div><h2>Quem conduz: {e(L["name"])}</h2><p>Estrategista com mais de 10 anos de marketing, especialista em marca e comunicação. Foi gerente de marketing de uma grande rede hoteleira e líder de digital de uma agência que atendia grandes marcas gaúchas. Já trabalhou com Sicredi, Santa Clara, Soprano, Zen Design e Casa Valduga.</p><p>Na consultoria, ele ocupa a cadeira de quem pensa o marketing junto com a liderança: participa das decisões, orienta o time e responde pelo plano.</p><a class="go" href="{L["link"]}" target="_blank" rel="noopener">Ver no LinkedIn</a></div></div></section>'''
    passos = ''.join(f'<li><h3>{t}</h3><p>{e(x)}</p></li>' for t, x in zip(['Entender antes de criar', 'Decidir junto', 'Executar bem'], s['c3']))
    outros = ''.join(f'<a href="{o["slug"]}.html"><b>{e(o["name"])}</b><span>{e(o["tipo"])}, {e(o["dur"].lower())}</span></a>' for o in bs.S if o is not s)
    save(f'servicos/{s["slug"]}.html', 's', f'''<section class="hc sv" id="topo"><div class="t"><p class="mig"><a href="../#entregas">Serviços</a><span>{e(s["name"])}</span></p><h1>{e(s["h1"])}</h1><div><p class="lead">{e(s["intro"])}</p><p class="tm">{e(s["tipo"])}, {e(s["dur"].lower())}</p><a class="btn" href="../#contato">Fazer diagnóstico de marca {ARR}</a></div></div><div class="md"><img class="fill" src="../img/historia/{IMG[s["slug"]]}.jpg" alt=""></div></section>
<section class="qd"><div class="w"><h2>Quando faz sentido</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in s["quando"])}</ul></div></section>
{quem}
<section class="cm"><div class="w"><h2>Como a gente trabalha</h2><ol>{passos}</ol></div></section>
<section class="rc"><div class="w"><h2>O que você recebe</h2><dl>{"".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in s["recebe"])}</dl></div></section>
<section class="cs"><div class="w"><h2>Quem já fez esse trabalho com a gente</h2>{"".join(linha(bs.BY[x]) for x in s["cases"])}</div></section>
<section class="pf"><div class="w"><h2>Perguntas frequentes</h2><div>{"".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in s["faq"])}</div></div></section>
<nav class="ou" aria-label="Outros serviços">{outros}</nav>
{cta()}''')

# ---------- ecossistema ----------
def parc(p):
    t, f, bg = be.MEDIA[p['nome']]
    m = f'<span class="im {t}"{f" style={chr(34)}background:{bg.split(chr(59))[0]}{chr(34)}" if bg else ""}><img src="../img/eco/{f}" alt="" loading="lazy"></span>'
    cs = ', '.join(f'<a href="../cases/{x}.html">{e(bs.BY[x]["name"].replace(" Enologia Criativa", ""))}</a>' for x in p['cases'])
    st = f'<a class="go" href="{p["site"]}" target="_blank" rel="noopener">Conhecer {e(p["nome"])}</a>' if p.get('site') else ''
    return f'<li data-f="{be.CATS[p["cat"]][0]}">{m}<h3>{e(p["nome"])}</h3><p class="pp">{e(p["papel"].replace(" · ", ", "))}</p>{f"<p class={chr(34)}cc2{chr(34)}>Com a gente em {cs}</p>" if cs else ""}{st}</li>'
cats = ''.join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}">{f}</button>' for i, f in enumerate(['Todos'] + [c[0] for c in be.CATS]))
save('comunidade/index.html', 'e', f'''<section class="hc sv" id="topo"><div class="t"><p class="mig"><span>Ecossistema</span></p><h1>Nada grande é feito sozinho.</h1><div><p class="lead">Ecossistema de soluções integradas para negócios. São 20 parceiros de confiança, reunidos ao longo de 10 anos. A gente entende o que o projeto precisa resolver e monta o time ideal.</p><a class="btn" href="#parceiros">Conhecer os parceiros {ARR}</a></div></div><div class="md"><img class="fill" src="../img/historia/h3.jpg" alt="Gravação em um vinhedo da Serra Gaúcha"></div></section>
<section class="pc" id="parceiros"><div class="w"><h2>Quem senta à mesa com a gente</h2><div class="fil cl" id="fil" role="group" aria-label="Filtrar por especialidade">{cats}</div><ul id="grade">{"".join(parc(p) for p in be.P)}</ul></div></section>
<section class="rc" id="metodo"><div class="w"><h2>Como a gente trabalha</h2><dl><div><dt>Context</dt><dd><b>Entender antes de criar.</b> Conversamos com sócios, time e clientes e estudamos o mercado.</dd></div><div><dt>Concept</dt><dd><b>Decidir junto.</b> A liderança decide, em um workshop, como a empresa quer ser lembrada.</dd></div><div><dt>Craft</dt><dd><b>Executar com excelência.</b> Levamos a decisão para tudo o que o cliente vê e acompanhamos até a entrega.</dd></div></dl></div></section>
<section class="cv"><div class="w"><h2>Quer fazer parte?</h2><div><p class="lead">Se você é referência no que faz e acredita em coragem, clareza e criatividade, vamos conversar.</p><a class="btn" href="https://wa.me/5554991000102?text=Ol%C3%A1%2C%20Cooltivo%21%20Quero%20conversar%20sobre%20fazer%20parte%20do%20ecossistema." target="_blank" rel="noopener">Quero fazer parte {ARR}</a></div></div></section>
{cta()}''')

# ---------- talentos ----------
tal = open(R('talentos', 'index.html'), encoding='utf-8').read()
sc = re.search(r"<script>\s*\(function\(\)\{\s*var sel=document.getElementById\('t-vaga'\).*?</script>", tal, re.S).group(0)
sc = sc.replace("el.classList.toggle('bad',bad);", "el.classList.toggle('bad',bad);el.setAttribute('aria-invalid',bad);document.getElementById(id+'-e').hidden=!bad;")
def vaga(v):
    return f'''<article id="{v["id"]}"><div class="vt"><h3>{e(v["name"])}</h3><p class="tm">{e(v["fmt"])}, remuneração a conversar</p><a class="btn vaga-go" href="#candidatura" data-vaga="{e(v["name"])}">Me candidatar {ARR}</a></div><div><p class="lead">{e(v["lead"])}</p><h4>O que você vai fazer</h4><ul>{"".join(f"<li>{e(x)}</li>" for x in v["faz"])}</ul><h4>Quem a gente procura</h4><ul>{"".join(f"<li>{e(x)}</li>" for x in v["quem"])}</ul></div></article>'''
def fld(i, lab, er, tag='input', attr=''):
    x = f'<textarea id="{i}" rows="3" required></textarea>' if tag == 'ta' else f'<input id="{i}" {attr}>'
    return f'<label class="f{" full" if tag == "ta" else ""}"><span>{lab}</span>{x}' + (f'<small class="er" id="{i}-e" hidden>{er}</small>' if er else '') + '</label>'
save('talentos/index.html', '', f'''<section class="hc wd tl" id="topo"><div class="t"><p class="mig"><span>Talentos</span></p><h1>Gente acima da média, com valores, visão de mundo e um querer.</h1><div><p class="lead">A Cooltivo cresce com quem gosta de pessoas, de comunicação e de criar. Se você quer fazer marcas que resistem ao tempo, a gente quer te conhecer.</p><a class="btn" href="#vagas">Ver a vaga aberta {ARR}</a></div></div><div class="md"><img class="fill" src="../img/time.jpg" alt="Time da Cooltivo trabalhando no jardim"></div></section>
<section class="cm val" id="valores"><div class="w"><h2>Nossos valores</h2><ol>{bh.valores}</ol><p class="lead">Nosso jeito de fazer: clareza, coragem e criatividade.</p></div></section>
<section class="gal v" aria-label="Dia a dia da Cooltivo"><div><img src="../img/historia/h1.jpg" alt="" loading="lazy"><img src="../img/historia/h6.jpg" alt="" loading="lazy"><img src="../img/historia/h3.jpg" alt="" loading="lazy"></div></section>
<section class="vg" id="vagas"><div class="w"><h2>Vaga aberta</h2>{"".join(vaga(v) for v in bt.VAGAS)}</div></section>
<section class="end" id="candidatura"><div class="w"><div class="fg"><div class="ch"><h2>Vamos conversar?</h2><p class="lead">Conte quem você é e mostre o seu trabalho. Se esta vaga não for para você, escolha banco de talentos.</p></div><form id="tlForm" novalidate><label class="f full"><span>Vaga</span><select id="t-vaga" required><option value="" disabled selected>Selecione</option>{"".join(f"<option>{e(v['name'])}</option>" for v in bt.VAGAS)}<option>Banco de talentos</option></select><small class="er" id="t-vaga-e" hidden>Escolha uma opção.</small></label>{fld("t-nome", "Seu nome", "Escreva seu nome.", attr='required autocomplete="name"')}{fld("t-cidade", "Cidade (opcional)", "", attr='autocomplete="address-level2"')}<label class="f full"><span>Link do portfólio, Behance, Instagram ou LinkedIn</span><input id="t-link" required inputmode="url"><small class="er" id="t-link-e" hidden>Cole um link para a gente ver o seu trabalho.</small></label>{fld("t-por", "Por que você quer trabalhar na Cooltivo?", "Conte em uma ou duas frases.", 'ta')}<div class="full"><button class="btn fsend" type="submit">Enviar pelo WhatsApp {ARR}</button><p class="fnote">O WhatsApp abre com a sua mensagem pronta. É só tocar em enviar.</p></div></form></div></div></section>
{sc}''')
