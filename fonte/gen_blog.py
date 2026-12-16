from gen_common import *
from gen_cases import LIST_CSS, FILTER_JS

BLOG_CSS='''
/* ===== blog ===== */
.bf{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:center;padding-bottom:64px;margin-bottom:56px;border-bottom:1px solid var(--rule)}
.bf-img{grid-column:1/8;aspect-ratio:16/9;overflow:hidden;background:var(--dark-3)}
.bf-img img{width:100%;height:100%;object-fit:cover;transition:transform .8s cubic-bezier(.2,.7,.3,1)}
.bf:hover .bf-img img{transform:scale(1.03)}
.bf-b{grid-column:8/13}
.bf-b .mono{color:var(--green-ink)}
.bf-b h2{font-size:clamp(1.8rem,3vw,2.6rem);margin-top:14px}
.bf-b p{margin-top:14px;color:var(--ink-2)}
.bf-b .lnk{margin-top:22px}
.meta{display:flex;gap:10px;flex-wrap:wrap;align-items:center;font-family:var(--mono);font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-3)}
.meta b{font-weight:500;color:var(--ink)}
.pgrid2{list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:40px 24px}
.pc{display:flex;flex-direction:column;gap:14px;height:100%}
.pc-img{aspect-ratio:16/10;overflow:hidden;position:relative;background:var(--c,var(--dark-3))}
.pc-img img{width:100%;height:100%;object-fit:cover;transition:transform .8s cubic-bezier(.2,.7,.3,1)}
.pc:hover .pc-img img{transform:scale(1.04)}
.pc-img .tile{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:space-between;padding:20px;color:var(--co,#fff)}
.pc-img .tile .mono{opacity:.8}
.pc-img .tile b{font-size:clamp(1.6rem,2.4vw,2.2rem);font-weight:300;letter-spacing:-.04em;line-height:1.05}
.pc-img .tile svg{width:34px;height:34px}
.pc-img .tile img.lg{width:auto;height:auto;max-width:60%;max-height:60px;object-fit:contain;background:#fff;padding:10px 14px;align-self:flex-start}
.pc h3{font-size:20px;font-weight:600;letter-spacing:-.02em;line-height:1.25;transition:color .2s}
.pc:hover h3{color:var(--green-ink)}
.pc p{font-size:15px;color:var(--ink-2)}
.pc .src{margin-top:auto;font-family:var(--mono);font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-3)}
.nl{background:var(--dark-3);color:var(--white)}
.nl .wrap{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:center}
.nl-l{grid-column:1/7}
.nl-l .mono{color:var(--green)}
.nl-l h2{margin-top:16px}
.nl-l h2 b{color:var(--green)}
.nl-l p{margin-top:16px;color:rgba(255,255,255,.75);max-width:44ch}
.nl form{grid-column:8/13;display:flex;flex-direction:column;gap:12px}
.nl label{font-family:var(--mono);font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:rgba(255,255,255,.6);display:flex;flex-direction:column;gap:8px}
.nl input{font:inherit;font-size:16px;color:var(--white);background:transparent;border:0;border-bottom:1px solid rgba(255,255,255,.4);padding:12px 0;min-height:48px;text-transform:none;letter-spacing:0}
.nl input:focus{outline:none;border-bottom:2px solid var(--green)}
.nl .note{font-size:13px;color:rgba(255,255,255,.5)}
.nl .ok2{color:var(--green);font-weight:600}
@media (max-width:900px){
  .bf,.nl .wrap{grid-template-columns:1fr}
  .bf>*,.nl .wrap>*{grid-column:1/-1!important}
  .bf-b{margin-top:20px}
  .pgrid2{grid-template-columns:1fr 1fr}
  .nl form{margin-top:24px}
}
@media (max-width:560px){.pgrid2{grid-template-columns:1fr}}
'''
ES='Economia SC'
# cat, date, title, excerpt, url, source, visual
POSTS=[
 ('eventos','18/09/2026','7º Encontro Guardiões Digitais vai debater liderança e cibersegurança na era de transformação acelerada pela IA','O que esperar do próximo encontro da comunidade, com a IA no centro da pauta das lideranças.','https://economiasc.com/2026/09/18/7o-encontro-guardioes-digitais-vai-debater-lideranca-e-ciberseguranca-na-era-de-transformacao-acelerada-pela-ia/',ES,('img','equipe-caldeira.jpg','Time da Introduce comemorando no Campus Caldeira','50% 30%')),
 ('imprensa','24/09/2026','Grupo Savar estrutura SOC com Introduce','SOC com MDR Sophos para monitoramento e resposta 24×7 em um dos maiores grupos de concessionárias do Sul.','https://www.baguete.com.br/noticias/grupo-savar-estrutura-soc-com-introduce','Baguete',('img','soc-sala.jpg','SOC da Introduce','50% 30%')),
 ('cases','01/09/2026','Segurança da informação se torna diferencial competitivo e impulsiona maturidade digital do Grupo Savar','Como a segurança passou a sustentar as exigências de montadoras e parceiros comerciais.','https://economiasc.com/2026/09/01/seguranca-da-informacao-se-torna-diferencial-competitivo-e-impulsiona-maturidade-digital-do-grupo-savar/',ES,('img','v2-savar.jpg','Gustavo Filomena, gerente de TI do Grupo Savar','50% 40%')),
 ('eventos','13/07/2026','Mais do que tecnologia: evento dos Guardiões Digitais leva discussão sobre cibersegurança à mesa do board','Os bastidores do encontro que colocou o board no centro da conversa sobre segurança.','https://economiasc.com/2026/07/13/mais-do-que-tecnologia-evento-dos-guardioes-digitais-leva-discussao-sobre-ciberseguranca-a-mesa-do-board/',ES,('img','time-guardioes.jpg','Time da Introduce no palco do 6º Encontro dos Guardiões Digitais','50% 35%')),
 ('cases','18/05/2026','Como a Introduce se tornou o pilar estratégico de cibersegurança do Hospital Ernesto Dornelles','Da TI reativa à segurança como pilar da governança hospitalar.','https://economiasc.com/2026/05/18/como-a-introduce-se-tornou-o-pilar-estrategico-de-ciberseguranca-do-hospital-ernesto-dornelles/',ES,('logo','hed.png','#005BFF','#fff','Case · Saúde')),
 ('artigos','05/02/2026','Gestão, governança, segurança e a resiliência estratégica no ano de estresse brasileiro','Por que governança e segurança andam juntas quando o ano aperta.','https://economiasc.com/2026/02/05/gestao-governanca-seguranca-e-a-resiliencia-estrategica-no-ano-de-estresse-brasileiro/',ES,('tile','Resiliência estratégica','#FF7C00','#1E1E1E','Artigo')),
 ('artigos','29/01/2026','Resiliência organizacional: o custo de oportunidade por trás das interrupções do negócio','Quanto custa a operação parada e por que a continuidade é decisão de negócio.','https://economiasc.com/2026/01/29/resiliencia-organizacional-o-custo-de-oportunidade-por-tras-das-interrupcoes-do-negocio/',ES,('tile','O custo da operação parada','#00E6B4','#06231C','Artigo')),
 ('cases','30/07/2025','Alfa Transportes fortalece segurança digital com parceria estratégica com a Introduce','Escudo Digital com Sophos, SD-WAN e monitoramento 24×7 para a operação não parar.','https://economiasc.com/2025/07/30/alfa-transportes-fortalece-seguranca-digital-com-parceria-estrategica-com-a-introduce/',ES,('logo','alfa-transportes.png','#A8A8A8','#1E1E1E','Case · Logística')),
 ('video','','Alfabetização em IA para executivos: governança sem travar a inovação','Episódio do podcast Guardiões Digitais com o Café com Bytes.','https://www.youtube.com/watch?v=71Xv7KDSPSo','YouTube',('icon','mic','#8400FF','#fff','Podcast')),
]
def _k(p):
    d=p[1]
    return (d[6:]+d[3:5]+d[:2]) if d else '0'
POSTS.sort(key=_k,reverse=True)
FEAT=('artigos','08/04/2026','Como ganhar espaço na mesa do board em 2026','O que o líder de segurança precisa levar ao conselho para deixar de ser custo e virar decisão.','https://economiasc.com/2026/04/08/como-ganhar-espaco-na-mesa-do-board-em-2026/',ES)
CATS=[('all','Todos'),('artigos','Artigos'),('cases','Cases'),('eventos','Eventos'),('imprensa','Imprensa'),('video','Podcast e vídeo')]
CATN=dict(CATS)

def visual(v):
    if v[0]=='img':
        return f'<div class="pc-img"><img src="media/{v[1]}" alt="{v[2]}" loading="lazy" style="object-position:{v[3]}"></div>'
    if v[0]=='logo':
        return f'<div class="pc-img" style="--c:{v[2]};--co:{v[3]}"><div class="tile"><span class="mono">{v[4]}</span><img class="lg" src="media/logos/clientes/{v[1]}" alt=""></div></div>'
    if v[0]=='tile':
        return f'<div class="pc-img" style="--c:{v[2]};--co:{v[3]}"><div class="tile"><span class="mono">{v[4]}</span><b>{v[1]}</b></div></div>'
    ic=MIC if v[1]=='mic' else PLAY
    return f'<div class="pc-img" style="--c:{v[2]};--co:{v[3]}"><div class="tile"><span class="mono">{v[4]}</span>{ic}</div></div>'

def page():
    css=BASE_CSS+LIST_CSS+BLOG_CSS+NAV_CSS
    allc=[p[0] for p in POSTS]+[FEAT[0]]
    chips=''.join(f'<button class="chip" data-k="{k}" aria-pressed="{"true" if k=="all" else "false"}">{n}'+(f'<span class="chip-n">{allc.count(k)}</span>' if k!='all' else '')+'</button>' for k,n in CATS)
    cards=''
    for cat,d,t,ex,u,src,v in POSTS:
        ext='cooltivo' not in u
        tgt=' target="_blank" rel="noopener"' if ext else ''
        date=f'<span>{d}</span>' if d else ''
        cards+=f'<li data-f="{cat}"><a class="pc" href="{u}"{tgt}>{visual(v)}<div class="meta"><b>{CATN[cat]}</b>{date}</div><h3>{t}</h3><p>{ex}</p><span class="src">{src}{" &#8599;" if ext else " &rarr;"}</span></a></li>'
    fc,fd,ft,fe,fu,fs=FEAT
    return f'''{HEAD.format(title="Blog · Introduce",desc="Artigos, cases, eventos e vídeos da Introduce sobre cibersegurança, governança e o caminho do front ao board.")}<style>{css}</style>

{header('blog', H+'#diagnostico')}

<section class="lh">
  <div class="wrap">
    <span class="mono eb">Blog · Perspectivas</span>
    <h1>Cibersegurança na <b>língua do negócio.</b></h1>
    <p class="lede">Artigos, cases, eventos e vídeos para quem leva a segurança da operação ao conselho.</p>
  </div>
</section>

<section class="sec" style="padding-top:clamp(56px,7vw,96px)">
  <div class="wrap">
    <a class="bf rv" href="{fu}" target="_blank" rel="noopener" data-f="{fc}">
      <div class="bf-img"><img src="media/time-palco.jpg" alt="Palestra no 6º Encontro dos Guardiões Digitais" style="object-position:50% 40%"></div>
      <div class="bf-b">
        <div class="meta"><b>Em destaque · Artigo</b><span>{fd}</span></div>
        <h2>{ft}</h2>
        <p>{fe}</p>
        <span class="lnk">Ler na {fs} <span aria-hidden="true">&#8599;</span></span>
      </div>
    </a>
    <div class="chips rv" role="group" aria-label="Filtrar conteúdos por tipo">{chips}</div>
    <ul class="pgrid2 rv">{cards}</ul>
    <p class="empty" id="empty" hidden>Nenhum conteúdo nesta categoria por enquanto.</p>
  </div>
</section>

<section class="sec nl">
  <div class="wrap">
    <div class="nl-l rv">
      <span class="mono">Newsletter</span>
      <h2>O que importa em cyber, <b>uma vez por mês.</b></h2>
      <p>Tendências, dados e histórias da linha de frente, escritos para quem decide.</p>
    </div>
    <form class="rv" id="nlf" novalidate>
      <label for="nl-email">E-mail corporativo<input id="nl-email" type="email" autocomplete="email" placeholder="maria@empresa.com.br"></label>
      <button type="submit" class="btn btn-g">Quero receber <span aria-hidden="true">&rarr;</span></button>
      <p class="note" id="nlnote">Sem spam. Cancele quando quiser.</p>
    </form>
  </div>
</section>

<div class="endcta">
  <div class="wrap">
    <p>Faça parte da comunidade com mais de 1.500 especialistas, <b>linha de frente na cibersegurança brasileira.</b></p>
    <a href="https://guardioesdigitais.com.br/" target="_blank" rel="noopener" class="btn btn-k">Conhecer os Guardiões Digitais <span aria-hidden="true">&#8599;</span></a>
  </div>
</div>

{FOOTER}

<script>
{JS_COMMON}
{FILTER_JS}
(function(){{var f=document.getElementById('nlf'),i=document.getElementById('nl-email'),n=document.getElementById('nlnote');f.addEventListener('submit',function(e){{e.preventDefault();if(!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(i.value.trim())){{i.setAttribute('aria-invalid','true');n.textContent='Digite um e-mail válido.';return}}n.textContent='Inscrição recebida. Protótipo: nenhum dado foi enviado.';n.className='note ok2'}})}})();
</script>
'''
