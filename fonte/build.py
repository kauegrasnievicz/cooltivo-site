import sys, re, os
sys.path.insert(0, os.path.dirname(__file__))
from gen_common import *
import gen_journey, gen_quem, gen_cases, gen_blog, gen_detail
from gen_data import DATA

REPO='/home/claude/cooltivo-site/introduce-v2'
WRAP='<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow">'
def repo_write(slug, html):
    d=os.path.join(REPO,slug); os.makedirs(d,exist_ok=True)
    pre='../'*(slug.count('/')+1)
    h=re.sub(r'(src|poster|data-src)="media/',r'\1="'+pre+'media/',html)
    open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(WRAP+h+'</html>')

out={}
for k in ORDER:
    html=gen_journey.page(k,DATA[k])
    name='jornada-governanca.html' if k=='corp' else f'j-{SLUG[k]}.html'
    open(os.path.join(SITE,name),'w',encoding='utf-8').write(html)
    repo_write(SLUG[k],html); out[k]=name
for nm,fn in (('cases',gen_detail.cases_index),('blog',gen_detail.blog_index)):
    h=fn(); open(os.path.join(SITE,nm+'.html'),'w',encoding='utf-8').write(h); repo_write(nm,h)
for c in gen_detail.CASES:
    h=gen_detail.case_page(c); open(os.path.join(SITE,'case-'+c['slug']+'.html'),'w',encoding='utf-8').write(h); repo_write('cases/'+c['slug'],h)
for p in gen_detail.ALLPOSTS:
    h=gen_detail.post_page(p); open(os.path.join(SITE,'post-'+p['slug']+'.html'),'w',encoding='utf-8').write(h); repo_write('blog/'+p['slug'],h)
import gen_material
for m in gen_material.MATS:
    h=gen_material.page(m); open(os.path.join(SITE,'mat-'+m['slug']+'.html'),'w',encoding='utf-8').write(h); repo_write('blog/'+m['slug'],h)
q=gen_quem.page()
open(os.path.join(SITE,'quem-somos.html'),'w',encoding='utf-8').write(q); repo_write('quem-somos',q)
import gen_tech
t=gen_tech.page()
open(os.path.join(SITE,'tecnologia.html'),'w',encoding='utf-8').write(t); repo_write('tecnologia',t)
import gen_lp
for L in gen_lp.LPS:
    t=gen_lp.page(L); open(os.path.join(SITE,'lp-'+L['slug']+'.html'),'w',encoding='utf-8').write(t); repo_write('lp/'+L['slug'],t)

import gen_sol
for local,slug,h,_m in gen_sol.pages():
    open(os.path.join(SITE,local),'w',encoding='utf-8').write(h); repo_write(slug,h)

# home v2: links to the new pages
v=open(SITE+'/v2.html',encoding='utf-8').read()
for k in ORDER:
    v=v.replace(f'<a href="#jornadas" data-front-link="{k}" style=',f'<a href="{url(k)}" style=')
    v=v.replace(f'<li><a href="#jornadas" data-front-link="{k}">',f'<li><a href="{url(k)}">')
    i=re.search(r'<div class="jp[^"]*" data-front="'+k+'"',v).start(); j=v.index('class="lnk">Conhecer a jornada',i)
    a=v.rindex('<a href="',i,j)
    v=v[:a]+f'<a href="{url(k)}" '+v[v.index('class="lnk">Conhecer a jornada',a):]
hdr_i=v.index('<header>'); hdr_j=v.index('</header>')
hdr=v[hdr_i:hdr_j]
if 'Trabalhe conosco' not in hdr:
    hdr=hdr.replace('<li><a href="#quem">Quem somos</a></li>',f'<li><a href="{url("quem")}">Quem somos</a></li><li><a href="{url("quem")}#faca-parte" class="nav-fp">Trabalhe conosco</a></li>')
    v=v[:hdr_i]+hdr+v[hdr_j:]
fi=v.index('<footer>')
ft=v[fi:]
if 'Trabalhe conosco' not in ft:
    ft=ft.replace('<li><a href="#quem">Quem somos</a></li>',f'<li><a href="{url("quem")}">Quem somos</a></li><li><a href="{url("quem")}#faca-parte">Trabalhe conosco</a></li>',1)
    v=v[:fi]+ft
if 'Conhecer a Introduce e o grupo' not in v:
    anchor='<p>Primeiro entendemos o negócio, depois recomendamos tecnologia.</p>'
    assert v.count(anchor)==1
    v=v.replace(anchor,anchor+f'\n        <p style="margin-top:28px"><a href="{url("quem")}" class="lnk" style="color:var(--ink)">Conhecer a Introduce e o grupo <span aria-hidden="true">&rarr;</span></a></p>')
v=v.replace('<li><a href="#historias">Histórias</a></li>\n      <li><a href="#perspectivas">Perspectivas</a></li>',f'<li><a href="{url("cases")}">Cases</a></li>\n      <li><a href="{url("blog")}">Blog</a></li>')
v=v.replace('<li><a href="#historias">Histórias</a></li><li><a href="#perspectivas">Perspectivas</a></li>',f'<li><a href="{url("cases")}">Cases</a></li><li><a href="{url("blog")}">Blog</a></li>')
for sec,txt,u in (('historias','Ver todos os cases',url('cases')),('perspectivas','Ver todo o conteúdo do blog',url('blog'))):
    if txt not in v:
        i=v.index(f'id="{sec}"'); j=v.index('</section>',i); k=v.rindex('</div>',i,j)
        v=v[:k]+f'<p style="margin-top:48px"><a href="{u}" class="lnk">{txt} <span aria-hidden="true">&rarr;</span></a></p>\n  '+v[k:]
if 'header nav .nav-fp' not in v:
    v=v.replace('</style>',NAV_CSS+'</style>',1)
open(SITE+'/v2.html','w',encoding='utf-8').write(v)
open(REPO+'/index.html','w',encoding='utf-8').write(WRAP+v+'</html>')
print(out)
