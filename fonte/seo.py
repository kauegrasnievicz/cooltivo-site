"""Camada de SEO: monta o <head> final, CSS compartilhado, imagens e schema."""
import re, json, html, os
from PIL import Image
from gen_common import *
import gen_journey, gen_quem, gen_cases, gen_blog, gen_detail, gen_material

SITE_NAME='Introduce'
OG_DEFAULT='og-introduce.jpg'
ADDRESS={"@type":"PostalAddress","streetAddress":"Av. Therezinha Pauletti San Vitto, 208, sala 809","addressLocality":"Caxias do Sul","addressRegion":"RS","addressCountry":"BR"}
ORG={"@type":"Organization","@id":H+"#org","name":"Introduce","url":H,"logo":H+"media/logos/introduce-full.svg",
     "slogan":"Segurança é a base de tudo.","email":"introduce@introduce.com.br","telephone":"+55-54-3041-5254","address":ADDRESS,
     "parentOrganization":{"@type":"Organization","name":"Grupo Introduce"},
     "sameAs":["https://guardioesdigitais.com.br/","https://boardsafe.com.br/","https://www.supreme.inf.br/"]}

# ordem igual à composição das páginas, para o CSS compartilhado se comportar igual
MODULES=[BASE_CSS, JCSS, gen_journey.HOVER_CSS, gen_quem.Q_CSS, gen_cases.LIST_CSS, gen_blog.BLOG_CSS,
         gen_detail.DETAIL_CSS, gen_detail.IDX_CSS, gen_material.MAT_CSS, gen_material.AUTH_CSS, NAV_CSS]
GLOBAL_EXTRA='\n/* imagens com width/height: altura proporcional */\nimg{height:auto}\n/* KV: canto cortado nos botões de diagnóstico */\n.btn-g,.btn-k{clip-path:polygon(0 0,100% 0,100% calc(100% - 12px),calc(100% - 12px) 100%,0 100%)}\n/* setas clicáveis inclinadas para cima, verdes no hover */\n:root{--arw-h:var(--green-ink)}\n.dark,header,footer,.jh,.ch,.lh,.mh,.qh,.hero,.bq,.acase,.nl,.fp,.ct-stat,.p-main,.oj,.techb,.cs-dark{--arw-h:var(--green)}\n.arw,.d-go{display:inline-block;transform:rotate(-35deg);transition:transform .25s,color .2s}\n.arw-x{display:inline-block;transition:transform .25s,color .2s}\na:hover .arw,a:hover .arw-x,button:hover .arw,a:hover .d-go{color:var(--arw-h)}\na:hover .arw,button:hover .arw{transform:rotate(-35deg) translate(2px,0)}\na:hover .arw-x{transform:translate(2px,-2px)}\n.tens-r a:hover .d-go{transform:rotate(-35deg) translateX(4px)}\n.lnk{transition:gap .25s,border-color .2s}\na.lnk:hover,a:hover .lnk,.links a:hover,.cside dd a:hover{border-bottom-color:var(--arw-h)}\n.btn-g:hover .arw,.btn-g:hover .arw-x{color:inherit}\n.btn-k:hover .arw,.btn-k:hover .arw-x{color:var(--green)}\n/* essencial: só as linhas que separam */\n.sec-head{border-bottom:0!important;padding-bottom:0!important;margin-bottom:48px}\n.lh-kpis div div,.why-nums div div{border:0!important;padding:0!important}\n.dl-g li:last-child{border-bottom:0}\n.step .take{border-top:0!important;padding-top:6px}\n.cblk li:last-child{border-bottom:0}\n.pains li:last-child{border-bottom:0}\n.cv-h img,.book img{width:auto;flex:none;max-width:none;object-fit:contain}\n.dg-f input,.dg-f select{min-width:0;width:100%}.dg-f .row>label{min-width:0}\n'
import conv as _cvm
GLOBAL_EXTRA+=_cvm.CSS
import gen_sol as _gs
GLOBAL_EXTRA+=_gs.MENU_CSS+_gs.FOOT_CSS
GLOBAL_EXTRA+='\n.f-brand{grid-column:1/3}\n.f-brand img{height:32px}\n.f-brand p{font-size:16px;margin-top:18px;color:rgba(255,255,255,.7);max-width:none}\n'
GLOBAL_EXTRA+='\n.dg-rot{font-size:clamp(1.15rem,1.6vw,1.4rem);line-height:1.45;color:var(--ink-2,#555);max-width:30ch}\n.dg-pain{position:relative;display:block;overflow:hidden;height:2.9em;margin:6px 0;padding-left:14px;border-left:3px solid var(--green)}\n.dg-pain>span{position:absolute;left:14px;right:0;top:0;color:var(--ink);font-weight:600;transition:transform .55s cubic-bezier(.2,.7,.2,1),opacity .45s}\n.dg-pain>span.in{transform:translateY(100%);opacity:0}\n.dg-pain>span.out{transform:translateY(-100%);opacity:0}\n.dg-on{display:flex;align-items:center;gap:10px;margin:16px 0 0;font-size:14px;color:var(--ink)}\n.dg-av{position:relative;flex:none;width:32px;height:32px}\n.dg-av img{width:32px;height:32px;border-radius:50%;object-fit:cover;display:block}\n.dg-av i{position:absolute;right:-1px;bottom:-1px;width:10px;height:10px;border-radius:50%;background:#22c55e;box-shadow:0 0 0 2px var(--white,#fff)}\n.dg-av i::after{content:"";position:absolute;inset:0;border-radius:50%;background:#22c55e;animation:dgp 2s ease-out infinite}\n@keyframes dgp{0%{transform:scale(1);opacity:.7}100%{transform:scale(2.6);opacity:0}}\n.dg-on+.note{margin-top:6px}\n@media (prefers-reduced-motion:reduce){.dg-av i::after{animation:none}}\n@media (max-width:560px){.dg-rot{max-width:none}.dg-pain{height:4.35em}}\n'
import hashlib
CSS_V=''
def site_css():
    seen=[];out=[]
    for m in MODULES:
        if m not in seen: seen.append(m); out.append(m)
    return '\n'.join(out)+GLOBAL_EXTRA

def residual(css):
    for m in sorted(MODULES,key=len,reverse=True): css=css.replace(m,'')
    return css.replace(GLOBAL_EXTRA,'').replace('.dg-f input,.dg-f select{min-width:0;width:100%}.dg-f .row>label{min-width:0}','').strip()

def plain(s): return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',s))).strip()

def img_size(path):
    try:
        if path.endswith('.svg'):
            t=open(path,encoding='utf-8').read(2000)
            m=re.search(r'viewBox="[\d.\-]+ [\d.\-]+ ([\d.]+) ([\d.]+)"',t)
            if m: return round(float(m.group(1))),round(float(m.group(2)))
            w=re.search(r'width="([\d.]+)',t); h=re.search(r'height="([\d.]+)',t)
            return (round(float(w.group(1))),round(float(h.group(1)))) if w and h else None
        return Image.open(path).size
    except Exception: return None

def fix_imgs(body):
    def f(m):
        tag=m.group(0); src=re.search(r'src="(media/[^"]+)"',tag)
        if not src: return tag
        s=src.group(1)
        if s.endswith('.jpg') and os.path.exists(os.path.join(SITE,s[:-4]+'.webp')):
            tag=tag.replace(f'src="{s}"',f'src="{s[:-4]}.webp"'); s=s[:-4]+'.webp'
        if 'width=' not in tag:
            sz=img_size(os.path.join(SITE,s))
            if sz: tag=tag.replace('<img ',f'<img width="{sz[0]}" height="{sz[1]}" ',1)
        if 'decoding=' not in tag: tag=tag.replace('<img ','<img decoding="async" ',1)
        return tag
    return re.sub(r'<img\b[^>]*>',f,body)

MENU_JS="""<script id="menu-js">(function(){var h=document.querySelector('header'),n=h&&h.querySelector('nav'),b=h&&h.querySelector('.nav-tg');if(!b)return;
function set(o){h.classList.toggle('open',o);b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Fechar menu':'Abrir menu');document.documentElement.style.overflow=o?'hidden':''}
b.addEventListener('click',function(){set(!h.classList.contains('open'))});
n.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){set(false)})});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&h.classList.contains('open')){set(false);b.focus()}});
window.addEventListener('resize',function(){if(innerWidth>900)set(false)});})();</script>"""
def add_menu(body):
    if 'class="nav-tg"' in body or '<header>' not in body: return body
    hb=body[body.index('<header>'):body.index('</header>')]
    m=re.search(r'<a href="([^"]+)" class="btn btn-g">([^<]+)</a>',hb)
    cta=f'<li class="nav-cta"><a href="{m.group(1)}" class="btn btn-g">{m.group(2).strip()}</a></li>' if m else ''
    nhb=hb.replace('<nav aria-label="Principal">','<button class="nav-tg" type="button" aria-expanded="false" aria-controls="menu-principal" aria-label="Abrir menu"><span></span></button>\n    <nav aria-label="Principal" id="menu-principal">',1)
    nhb=re.sub(r'</ul>(\s*)</nav>',cta+r'</ul>\1</nav>',nhb,count=1)
    body=body.replace(hb,nhb,1)
    return body+'\n'+MENU_JS if 'id="menu-js"' not in body else body

def ld(*objs):
    g=[o for o in objs if o]
    return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False)+'</script>'

def crumbs(items):
    return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(items)]}

def faq_schema(qas):
    if not qas: return None
    return {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":plain(q),"acceptedAnswer":{"@type":"Answer","text":plain(a)}} for q,a in qas]}

def head(meta, css_res, mode):
    """mode: 'repo' (documento completo) ou 'local' (fragmento para artefato)."""
    t=html.escape(meta['title'],quote=True); d=html.escape(meta['desc'],quote=True)
    img=meta.get('image') or OG_DEFAULT
    ogimg=img if img.startswith('http') else H+'media/'+img
    canon=meta.get('canonical') or meta['url']
    h=[f'<title>{t}</title>',f'<meta name="description" content="{d}">',f'<link rel="canonical" href="{canon}">',
       f'<meta property="og:type" content="{meta.get("ogtype","website")}">',f'<meta property="og:site_name" content="{SITE_NAME}">',
       '<meta property="og:locale" content="pt_BR">',f'<meta property="og:title" content="{t}">',f'<meta property="og:description" content="{d}">',
       f'<meta property="og:url" content="{meta["url"]}">',f'<meta property="og:image" content="{ogimg}">',
       '<meta name="twitter:card" content="summary_large_image">',f'<meta name="twitter:title" content="{t}">',f'<meta name="twitter:description" content="{d}">',f'<meta name="twitter:image" content="{ogimg}">',
       '<link rel="icon" href="media/logos/favicon.svg" type="image/svg+xml">','<link rel="icon" href="media/logos/favicon-32.png" sizes="32x32" type="image/png">','<link rel="apple-touch-icon" href="media/logos/apple-touch-icon.png">',
       '<meta name="theme-color" content="#1E1E1E">',
       '<link rel="preconnect" href="https://fonts.googleapis.com">','<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
       '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Sora:wght@300;400;600;700&display=swap" rel="stylesheet">',
       '<link rel="stylesheet" href="assets/site.css?v='+CSS_V+'">']
    if css_res: h.append(f'<style>{css_res}</style>')
    h.append(meta['schema'])
    h.append('<!--/head-->')
    if mode=='local': h.insert(2,'<meta name="claude:viewport-fit-sides" content="cover">')
    return '\n'.join(h)


DG_PAINS=[
 'recebe alertas demais e não sabe quais importam,',
 'não tem ninguém de olho na rede às 3h da manhã,',
 'só descobre um incidente quando o estrago já está feito,',
 'tem um cliente cobrando a ISO 27001,',
 'precisa passar por uma auditoria de segurança,',
 'não sabe quanto risco a sua empresa corre de verdade,',
 'quer levar a segurança para a pauta do board,',
 'não tem certeza se está em dia com a LGPD,',
 'não tem um plano se um ransomware parar tudo amanhã,',
 'não sabe quantos equipamentos estão sem proteção,',
 'tem um time que ainda clica em qualquer link,',
]
DG_TEAM=[('Amanda','amanda'),('Ariagne','ariagne'),('Gabriel','gabriel'),('Maurício','mauricio')]
DG_JS="""<script id="dg-js">(function(){
var P=%s,T=%s,r=matchMedia('(prefers-reduced-motion: reduce)').matches;
function pick(a,not){var x;do{x=a[Math.floor(Math.random()*a.length)]}while(a.length>1&&x===not);return x}
var on=document.querySelector('.dg-on');if(on){var t=pick(T),im=on.querySelector('img');im.src=im.src.replace(/[a-z]+\\.(webp|jpg)$/,t[1]+'.$1');on.querySelector('b').textContent=t[0];}
var w=document.querySelector('.dg-pain');if(!w)return;var cur=w.querySelector('span');cur.textContent=pick(P);if(r)return;
var paused=false;w.closest('.dg-rot').addEventListener('mouseenter',function(){paused=true});w.closest('.dg-rot').addEventListener('mouseleave',function(){paused=false});
setInterval(function(){if(paused||document.hidden)return;var n=document.createElement('span');n.textContent=pick(P,cur.textContent);n.className='in';w.appendChild(n);
cur.className='out';var o=cur;setTimeout(function(){o.remove()},600);requestAnimationFrame(function(){requestAnimationFrame(function(){n.className=''})});cur=n},3400);
})();</script>"""
def dg_enhance(body):
    if 'class="dg-l' not in body or 'id="dg-js"' in body: return body
    import json
    body=re.sub(r'(<div class="dg-l rv">.*?</h2>\s*)<p>[^<]*</p>',
        lambda m:m.group(1)+'<p class="dg-rot">Se você <span class="dg-pain"><span>'+DG_PAINS[0]+'</span></span> nós podemos te ajudar.</p>',body,count=1,flags=re.S)
    body=body.replace('<p class="note">Resposta em até 1 dia útil.</p>',
        '<p class="dg-on"><span class="dg-av"><img src="media/time/amanda.webp" alt="" width="32" height="32"><i aria-hidden="true"></i></span><span><b>Amanda</b> está disponível para lhe atender.</span></p>\n        <p class="note">Resposta em até 1 dia útil.</p>',1)
    return body+'\n'+DG_JS%(json.dumps(DG_PAINS,ensure_ascii=False),json.dumps(DG_TEAM,ensure_ascii=False))
TECH_URL='https://cooltivo.com.br/introduce-v2/tecnologia/'
def finalize(raw, meta, mode, depth=0):
    if '<!--/head-->' in raw:
        i=raw.index('<!--/head-->')+len('<!--/head-->'); hp=raw[:i]
        m=re.search(r'<style>(.*?)</style>',hp,re.S); css=m.group(1) if m else ''
    else:
        i=raw.index('</style>')+8
        css=raw[raw.index('<style>')+7:raw.index('</style>')]
    body=raw[i:].lstrip('\n')
    body=fix_imgs(body)
    body=add_menu(body)
    body=_gs.add_mega(body, meta.get('url','').startswith(_gs.HUB) or '/segmentos/' in meta.get('url',''))
    body=_gs.fix_footer(body)
    body=dg_enhance(body)
    import conv as _cv
    body=_cv.transform(body, meta.get('conv','gen'))
    if 'id="f-solucoes"' not in body and '<span class="mono">Empresa</span>' in body:
        L='https://cooltivo.com.br/introduce-v2/lp/'
        col=('<div class="f-col" id="f-solucoes"><span class="mono">Soluções</span><ul>\n'
             f'        <li><a href="{L}soc-24x7/">SOC 24×7 e MDR</a></li>\n'
             f'        <li><a href="{L}grc-vciso/">GRC e vCISO</a></li>\n'
             f'        <li><a href="{L}iso-27001/">ISO 27001 e LGPD</a></li></ul></div>\n      ')
        body=body.replace('<div class="f-col"><span class="mono">Empresa</span>',col+'<div class="f-col"><span class="mono">Empresa</span>',1)
    body=re.sub(r'(<li><a href="[^"]*/blog/">Blog</a></li>)(<li><a href="https://guardioesdigitais)',lambda m:m.group(1)+'<li><a href="'+TECH_URL+'">Tecnologia e parceiros</a></li>'+m.group(2),body,count=1) if 'Tecnologia e parceiros</a></li>' not in body else body
    body=body.replace('<span aria-hidden="true">&rarr;</span>','<span class="arw" aria-hidden="true">&rarr;</span>')
    body=body.replace('<span aria-hidden="true">&#8599;</span>','<span class="arw-x" aria-hidden="true">&#8599;</span>')
    hd=head(meta,residual(css),mode)
    if mode=='local':
        return hd+'\n'+body
    out=('<!doctype html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
         '<meta name="robots" content="noindex, nofollow">\n'+hd+'\n</head>\n<body>\n'+body+'\n</body>\n</html>\n')
    pre='../'*depth
    out=re.sub(r'(src|poster|data-src|href)="(media|assets)/',lambda m:f'{m.group(1)}="{pre}{m.group(2)}/',out)
    return out
