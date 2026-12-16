"""Build com SEO: gera as páginas, aplica head/schema/imagens e escreve local (artefatos) e repo (site teste)."""
import sys, os, re, html
sys.path.insert(0, os.path.dirname(__file__))
import subprocess
# 1) gera o HTML bruto e atualiza a home com o build anterior
subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__),'build.py')], check=True, stdout=subprocess.DEVNULL)
from gen_common import *
import seo, gen_journey, gen_quem, gen_detail, gen_material
from gen_data import DATA
from seo import ORG, ld, crumbs, faq_schema, plain, finalize

REPO='/home/claude/cooltivo-site/introduce-v2'
B=' | Introduce'
HOME=('Início',H)
TJ={'escudo':'Firewall, endpoint e backup gerenciados 24×7','guardioes':'Conscientização em segurança e phishing',
    'pilares':'Consultoria ISO 27001 e LGPD','acao':'SOC 24×7, MDR e resposta a incidentes','corp':'vCISO e GRC: segurança no board'}
DJ={'acao':'SOC próprio monitorando 24×7, MDR, CSIRT com forense digital e pentest. Detecção e resposta a incidentes para empresas do RS e SC.',
    'corp':'vCISO, GRC, ISO 27001 e governança de IA para levar a segurança ao conselho, com política, plano e evidência. Para empresas do RS e SC.'}
TC={'grupo-savar':'SOC com Sophos MDR','hospital-ernesto-dornelles':'cibersegurança hospitalar','grupo-redebrasil':'GRC e vCISO',
    'clube-do-valor':'pentest e governança de IA','caderode':'gestão com Acronis RMM','grupo-3s-corp':'infraestrutura e SOC',
    'alfa-transportes':'firewall e SD-WAN','lojas-edmil':'adequação à LGPD','tesc':'segurança no setor portuário','asun':'adequação à LGPD','unyterra':'gestão de TI e continuidade',
    'tramontina-multi':'alta disponibilidade','terra-e-agua':'firewall, backup e gestão de TI'}
DC={'grupo-savar':'Como o Grupo Savar estruturou SOC com Sophos MDR e passou a responder ameaças 24×7: +3 mil ataques neutralizados nos primeiros 15 dias.',
    'clube-do-valor':'Como o Clube do Valor, empresa AI first, estruturou cibersegurança com pentest, governança de IA e riscos levados ao board.'}
TP={'como-ganhar-espaco-na-mesa-do-board-em-2026':'Como ganhar espaço na mesa do board em 2026',
    '7-encontro-guardioes-digitais-lideranca-e-ia':'7º Encontro Guardiões Digitais: liderança e IA',
    'savar-seguranca-diferencial-competitivo':'Savar: segurança como diferencial competitivo',
    'guardioes-digitais-board-room-challenge':'Board Room Challenge: cibersegurança no board',
    'hed-pilar-estrategico-de-ciberseguranca':'HED: pilar estratégico de cibersegurança',
    'hed-10-milhoes-em-tecnologia':'HED: R$ 10 milhões em tecnologia que salva vidas',
    'gestao-governanca-seguranca-resiliencia-2026':'Governança, IA e resiliência no ano de estresse',
    'resiliencia-organizacional-custo-de-oportunidade':'Resiliência e o custo da operação interrompida'}

def img_abs(f): return H+'media/'+f
def og_from_cover(cv):
    if cv[0]=='img': return cv[1]
    if cv[0]=='logo': return None
    return None
def page_url(slug): return H+(slug+'/' if slug else '')

from data_posts_esdras import TP_ESDRAS
TP.update(TP_ESDRAS)
pages=[]  # (local_file, repo_slug, meta)

# home
desc_home='Cibersegurança do front ao board para empresas do RS e SC: SOC 24×7, GRC, vCISO e ISO 27001. Fale com um especialista.'
pages.append(('v2.html','',dict(title='Cibersegurança: SOC, GRC e ISO 27001'+B,desc=desc_home,url=H,image='og-introduce.jpg',
  schema=ld(ORG,{"@type":"ProfessionalService","@id":H+"#local","name":"Introduce","url":H,"image":img_abs('og-introduce.jpg'),"telephone":"+55-54-3041-5254","address":seo.ADDRESS,"areaServed":["Rio Grande do Sul","Santa Catarina","Brasil"],"parentOrganization":{"@id":H+"#org"}},
            {"@type":"WebSite","@id":H+"#site","name":"Introduce","url":H,"inLanguage":"pt-BR","publisher":{"@id":H+"#org"}}))))

# jornadas
for k in ORDER:
    n=J[k][0]; u=url(k); d=DATA[k]
    desc=DJ.get(k,d['meta'])
    svc={"@type":"Service","name":n,"serviceType":TJ[k],"description":desc,"provider":{"@id":H+"#org"},"areaServed":["Rio Grande do Sul","Santa Catarina","Brasil"],"url":u}
    local='jornada-governanca.html' if k=='corp' else f'j-{SLUG[k]}.html'
    pages.append((local,SLUG[k],dict(title=TJ[k]+B,desc=desc,url=u,image='og-introduce.jpg',
      schema=ld(ORG,svc,faq_schema(d['faq']),crumbs([HOME,('Jornadas',H+'#jornadas'),(n,u)])))))

# quem somos
uq=url('quem')
pages.append(('quem-somos.html','quem-somos',dict(title='Empresa de cibersegurança em Caxias do Sul'+B,
  desc='Conheça a Introduce e o Grupo Introduce: cibersegurança com espírito consultivo, SOC próprio em Caxias do Sul, time certificado e vagas abertas.',
  url=uq,image='equipe-stand.jpg',schema=ld(ORG,{"@type":"AboutPage","name":"Quem somos","url":uq,"about":{"@id":H+"#org"}},crumbs([HOME,('Quem somos',uq)])))))


# tecnologia
import gen_tech
ut=url('tech')
pages.append(('tecnologia.html','tecnologia',dict(title='Parceiros de tecnologia: Sophos, Fortinet e mais'+B,
  desc='A Introduce trabalha com Sophos, Fortinet, Microsoft, Veeam, Acronis e outros fabricantes e conduz o projeto do diagnóstico à sustentação.',
  url=ut,image='og-introduce.jpg',schema=ld(ORG,{"@type":"WebPage","name":"Tecnologia e parceiros","url":ut,"about":{"@id":H+"#org"}},crumbs([HOME,('Tecnologia e parceiros',ut)])))))

# soluções, segmentos e páginas institucionais
import gen_sol
for local,slug,_h,m in gen_sol.pages():
    u=H+slug+'/'
    t=m['t']; t=t if len(t+B)<=62 else t
    objs=[ORG]
    if m.get('sol'):
        sv=m['sol']; objs.append({"@type":"Service","name":sv['name'],"description":m['d'],"provider":{"@id":H+"#org"},"areaServed":["Rio Grande do Sul","Santa Catarina","Brasil"],"url":u})
        objs.append(faq_schema(gen_sol.sol_faq(sv)))
    elif m.get('seg'):
        objs.append({"@type":"WebPage","name":m['t'],"url":u,"about":{"@type":"Thing","name":m['seg']['name']}})
    elif slug=='contato':
        objs.append({"@type":"ContactPage","name":"Contato","url":u})
    else:
        objs.append({"@type":"WebPage","name":m['t'],"url":u})
    objs.append(crumbs([HOME]+m['crumb']))
    pages.append((local,slug,dict(title=t+B,desc=m['d'],url=u,image='og-introduce.jpg',conv=m['conv'],schema=ld(*objs))))

# landing pages de mídia (fora do sitemap)
import gen_lp
for L in gen_lp.LPS:
    ul=H+'lp/'+L['slug']+'/'
    pages.append(('lp-'+L['slug']+'.html','lp/'+L['slug'],dict(title=L['title']+B,desc=L['desc'],url=ul,image='og-introduce.jpg',nosm=True,
      schema=ld(ORG,{"@type":"WebPage","name":L['title'],"url":ul,"about":{"@id":H+"#org"}}))))

# índices
uc=url('cases'); ub=url('blog')
pages.append(('cases.html','cases',dict(title='Cases de cibersegurança: SOC, GRC e LGPD'+B,
  desc='Histórias de clientes da Introduce: SOC com Sophos MDR, GRC e vCISO, LGPD, ISO 27001 e proteção gerenciada, com vídeos e resultados.',
  url=uc,image='v2-savar.jpg',schema=ld(ORG,{"@type":"CollectionPage","name":"Cases","url":uc},crumbs([HOME,('Cases',uc)])))))
pages.append(('blog.html','blog',dict(title='Blog de cibersegurança e governança'+B,
  desc='Artigos, cases, eventos e materiais gratuitos da Introduce sobre cibersegurança, governança e como levar a segurança ao board.',
  url=ub,image='time-palco.jpg',schema=ld(ORG,{"@type":"Blog","name":"Blog Introduce","url":ub,"publisher":{"@id":H+"#org"}},crumbs([HOME,('Blog',ub)])))))

# cases
for c in gen_detail.CASES:
    u=gen_detail.case_url(c['slug']); name=plain(c['name'])
    desc=DC.get(c['slug']) or plain(c['lede'])
    if len(desc)>155: desc=desc[:152].rsplit(' ',1)[0]+'…'
    m=c['media']; image=m[2] if m[0]=='video' else (m[1] if m[0]=='photo' else 'og-introduce.jpg')
    art={"@type":"Article","headline":plain(c['h1'])[:110],"description":desc,"image":img_abs(image),"author":{"@id":H+"#org"},"publisher":{"@id":H+"#org"},
         "about":{"@type":"Organization","name":name},"mainEntityOfPage":u,"inLanguage":"pt-BR"}
    vid=None
    if m[0]=='video':
        vid={"@type":"VideoObject","name":f"Case {name} · Introduce","description":desc,"thumbnailUrl":img_abs(m[2]),"contentUrl":H+'media/'+m[1]}
    elif m[0]=='yt':
        vid={"@type":"VideoObject","name":f"Case {name} · Introduce","description":desc,"thumbnailUrl":f"https://i.ytimg.com/vi/{m[1]}/hqdefault.jpg","embedUrl":f"https://www.youtube.com/embed/{m[1]}"}
    ct=f"Case {name}: {TC[c['slug']]}"
    if len(ct+B)>62: ct={'hospital-ernesto-dornelles':'Cibersegurança hospitalar: case HED'}.get(c['slug'],f"Case {name}")
    pages.append(('case-'+c['slug']+'.html','cases/'+c['slug'],dict(title=ct+B,desc=desc,url=u,image=image,ogtype='article',
      schema=ld(ORG,art,vid,crumbs([HOME,('Cases',uc),(name,u)])))))

# posts
for p in gen_detail.ALLPOSTS:
    u=gen_detail.post_url(p['slug']); src=gen_detail.ESC.get(p['slug'])
    image=og_from_cover(p['cover']) or 'og-introduce.jpg'
    author={"@type":"Person","name":p['author'],"jobTitle":p['role'],"worksFor":{"@id":H+"#org"}} if p['role'] else {"@id":H+"#org"}
    bp={"@type":"BlogPosting","headline":TP[p['slug']],"name":plain(p['title']),"description":p['excerpt'],"image":img_abs(image),"author":author,
        "publisher":{"@id":H+"#org"},"mainEntityOfPage":u,"inLanguage":"pt-BR"}
    if p['date']: bp["datePublished"]=p['date']
    if src: bp["isBasedOn"]=src
    pages.append(('post-'+p['slug']+'.html','blog/'+p['slug'],dict(title=TP[p['slug']]+B,desc=p['excerpt'],url=u,canonical=src,image=image,ogtype='article',
      schema=ld(ORG,bp,crumbs([HOME,('Blog',ub),(TP[p['slug']],u)])))))

# materiais
for m in gen_material.MATS:
    u=gen_detail.post_url(m['slug']); t=m['title']+(' grátis' if m['fields']=='canvas' else '')
    pages.append(('mat-'+m['slug']+'.html','blog/'+m['slug'],dict(title=t+B,desc=m['lede'][:155],url=u,image='og-introduce.jpg',
      schema=ld(ORG,{"@type":"WebPage","name":m['title'],"url":u,"description":m['lede'],"publisher":{"@id":H+"#org"}},faq_schema(m['faq']),crumbs([HOME,('Blog',ub),(m['title'],u)])))))

# grava
os.makedirs(SITE+'/assets',exist_ok=True); os.makedirs(REPO+'/assets',exist_ok=True)
css=seo.site_css()
seo.CSS_V=__import__('hashlib').md5(css.encode()).hexdigest()[:8]
for d in (SITE,REPO): open(d+'/assets/site.css','w',encoding='utf-8').write(css)
sitemap=[]
from data_posts_esdras import CONV_ESDRAS
# conversão por página
import gen_journey as _gj
CONVMAP={'tecnologia':'tech','lp/soc-24x7':'soc','lp/grc-vciso':'vciso','lp/iso-27001':'iso',
 'cases/grupo-savar':'soc','cases/hospital-ernesto-dornelles':'soc','cases/grupo-redebrasil':'leak','cases/tesc':'iso',
 'cases/clube-do-valor':'ia','cases/caderode':'rmm','cases/grupo-3s-corp':'soc','cases/alfa-transportes':'fw',
 'cases/lojas-edmil':'lgpd','cases/asun':'lgpd','cases/unyterra':'infra','cases/tramontina-multi':'infra','cases/terra-e-agua':'infra',
 'blog/como-ganhar-espaco-na-mesa-do-board-em-2026':'vciso','blog/7-encontro-guardioes-digitais-lideranca-e-ia':'aware',
 'blog/savar-seguranca-diferencial-competitivo':'soc','blog/guardioes-digitais-board-room-challenge':'vciso',
 'blog/hed-pilar-estrategico-de-ciberseguranca':'soc','blog/hed-10-milhoes-em-tecnologia':'soc',
 'blog/resiliencia-organizacional-custo-de-oportunidade':'pcn','blog/gestao-governanca-seguranca-resiliencia-2026':'vciso',
 'blog/canvas-de-seguranca-da-informacao':'canvas','blog/ebook-step-by-step-seguranca-da-informacao':'ebook'}
for k in ORDER: CONVMAP[SLUG[k]]=_gj.JCONV[k][0]
for _k,_v in CONV_ESDRAS.items(): CONVMAP['blog/'+_k]=_v
for _l,_s,_m in pages: _m.setdefault('conv',CONVMAP.get(_s,'gen'))
for local,slug,meta in pages:
    raw=open(os.path.join(SITE,local),encoding='utf-8').read()
    open(os.path.join(SITE,local),'w',encoding='utf-8').write(finalize(raw,meta,'local'))
    depth=slug.count('/')+1 if slug else 0
    d=os.path.join(REPO,slug) if slug else REPO; os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(finalize(raw,meta,'repo',depth))
    if not meta.get('canonical') and not meta.get('nosm'): sitemap.append(meta['url'])
    if len(meta['title'])>62 or len(meta['desc'])>158: print('AVISO',len(meta['title']),meta['title'],len(meta['desc']))
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{u}</loc></url>\n' for u in sitemap)+'</urlset>\n'
open(REPO+'/sitemap.xml','w',encoding='utf-8').write(sm)
open(REPO+'/robots.txt','w',encoding='utf-8').write(f'# Para usar na raiz do domínio final (ex.: introduce.com.br/robots.txt).\n# Enquanto o site estiver em teste, as páginas seguem com noindex.\nUser-agent: *\nAllow: /\n\nSitemap: {H}sitemap.xml\n')
print(len(pages),'páginas ·',len(sitemap),'no sitemap · site.css',len(css)//1024,'KB')
