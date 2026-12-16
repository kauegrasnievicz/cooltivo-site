"""Camada de conversão: CTAs específicos, modal de captura e envio para o WhatsApp comercial."""
import re, json

WA_COM='5554996328229'

CV={
 'gen':('Falar com um especialista',None),
 'soc':('Quero monitoramento 24×7','SOC - Solicitação de monitoramento 24×7'),
 'vuln':('Quero uma análise de vulnerabilidades','SOC - Solicitação de análise de vulnerabilidades'),
 'leak':('Quero uma análise de vazamento de dados','SOC - Solicitação de análise de vazamento de dados'),
 'pentest':('Quero um pentest','SOC - Solicitação de pentest'),
 'ready':('Quero avaliar a prontidão para incidentes','SOC - Avaliação de prontidão para incidentes'),
 'csirt':('Acionar o CSIRT agora','CSIRT - Incidente em andamento'),
 'infra':('Quero proteger a minha infraestrutura','Escudo Digital - Proteção da infraestrutura'),
 'fw':('Quero revisar o meu firewall','Escudo Digital - Revisão de firewall'),
 'rmm':('Quero gestão de patches e inventário','Escudo Digital - RMM e gestão de patches'),
 'backup':('Quero backup e recuperação testados','Escudo Digital - Backup e Disaster Recovery'),
 'iam':('Quero controlar identidades e acessos','Escudo Digital - Identidade e acesso'),
 'waf':('Quero proteger o meu site e aplicações','Escudo Digital - WAF e proteção de aplicações'),
 'phish':('Quero uma campanha de phishing simulado','Guardiões Digitais - Campanha de phishing simulado'),
 'cybersim':('Quero o CyberSim™ na minha empresa','Guardiões Digitais - CyberSim'),
 'aware':('Quero um programa de conscientização','Guardiões Digitais - Programa de conscientização'),
 'iso':('Quero implementar a ISO 27001','Pilares de Segurança - Implementação da ISO 27001'),
 'matur':('Quero medir a maturidade da empresa','Pilares de Segurança - Avaliação de maturidade'),
 'lgpd':('Quero adequar a empresa à LGPD','Pilares de Segurança - Adequação à LGPD'),
 'vciso':('Quero um vCISO na minha empresa','Governança - Solicitação de vCISO'),
 'audit':('Quero preparar a empresa para auditoria','Governança - Preparação para auditoria'),
 'ia':('Quero regras para o uso de IA','Governança - Governança de IA'),
 'dpo':('Quero um DPO as a service','Governança - DPO as a service'),
 'pcn':('Quero um plano de continuidade','Governança - Plano de continuidade de negócios'),
 'board':('Quero uma plataforma de governança','Governança - Plataforma BoardSafe'),
 'edr':('Quero proteger os endpoints','Escudo Digital - Endpoint, EDR e XDR'),
 'm365':('Quero Microsoft 365 com segurança','Nuvem - Microsoft 365 e Azure'),
 'gws':('Quero Google Workspace com segurança','Nuvem - Google Workspace'),
 'gcp':('Quero um projeto no Google Cloud','Nuvem - Google Cloud'),
 'tech':('Quero ajuda para escolher a tecnologia','Parceiros - Curadoria de tecnologia'),
 'canvas':('Quero ajuda para montar o meu canvas','Materiais - Canvas de Segurança da Informação'),
 'ebook':('Quero ajuda para estruturar a segurança','Materiais - E-book Step by Step'),
}
# opções do seletor quando a página não tem um tema único
SELECT=['soc','vuln','leak','infra','iso','lgpd','vciso','phish','csirt']

def attrs(key):
    label,conv=CV[key]
    return f'href="#conversao" data-conv="{conv or ""}" data-cv-title="{label}"'

def btn(key, cls='btn btn-k', label=None):
    l=label or CV[key][0]
    return f'<a {attrs(key)} class="{cls}">{l} <span aria-hidden="true">&rarr;</span></a>'

def select_html(name='conv', idp='cv'):
    opts=''.join(f'<option value="{CV[k][1]}">{CV[k][0].replace("Quero ","").capitalize() if False else CV[k][0]}</option>' for k in SELECT)
    return f'<label for="{idp}-sel">O que você quer resolver?<select id="{idp}-sel" name="{name}" required><option value="">Escolha uma opção</option>{opts}</select></label>'

FIELDS='''<div class="row">
          <label for="{p}-nome">Nome<input id="{p}-nome" name="nome" autocomplete="name" placeholder="Maria Silva" required></label>
          <label for="{p}-email">E-mail corporativo<input id="{p}-email" name="email" type="email" autocomplete="email" placeholder="maria@empresa.com.br" required></label>
        </div>
        <div class="row">
          <label for="{p}-whats">WhatsApp<input id="{p}-whats" name="whatsapp" type="tel" autocomplete="tel" inputmode="tel" placeholder="(54) 99999-9999" required></label>
          <label for="{p}-empresa">Empresa<input id="{p}-empresa" name="empresa" autocomplete="organization" placeholder="Nome da empresa" required></label>
        </div>
        <label for="{p}-cargo">Cargo<input id="{p}-cargo" name="cargo" autocomplete="organization-title" placeholder="CIO, CISO, gerente de TI" required></label>'''

AVAIL='<p class="dg-on"><span class="dg-av"><img src="media/time/amanda.webp" alt="" width="32" height="32"><i aria-hidden="true"></i></span><span><b>Amanda</b> está disponível para te atender.</span></p>'

def form(key, idp='f', button=None, with_select=False):
    """Formulário em linha (seções de contato)."""
    label,conv=CV[key]
    sel=select_html(idp=idp) if (with_select or not conv) else ''
    return f'''<form class="dg-f cv-form" data-conv="{conv or ''}" novalidate>
        {FIELDS.format(p=idp)}
        {sel}
        <p class="err" hidden></p>
        <button type="submit" class="btn btn-k">{button or label} <span aria-hidden="true">&rarr;</span></button>
        {AVAIL}
        <p class="note">Resposta em até 5 min, direto no WhatsApp.</p>
      </form>'''

MODAL='''<dialog class="cv-m" id="cv-modal" aria-labelledby="cv-t">
  <button type="button" class="cv-x" aria-label="Fechar">&times;</button>
  <span class="mono">Fale com um especialista</span>
  <h2 id="cv-t">Falar com um especialista</h2>
  <p class="cv-s">Preencha os dados e o WhatsApp abre com a sua solicitação.</p>
  <form class="dg-f cv-form" data-conv="" novalidate>
    ''' + FIELDS.format(p='m') + '''
    <div class="cv-selw">''' + select_html(idp='m') + '''</div>
    <p class="err" hidden></p>
    <button type="submit" class="btn btn-k">Enviar pelo WhatsApp <span aria-hidden="true">&rarr;</span></button>
    ''' + AVAIL + '''
    <p class="note">Resposta em até 5 min.</p>
  </form>
</dialog>'''

CSS='''
/* ===== conversão: modal e formulários ===== */
.cv-m{margin:auto;position:fixed;inset:0;height:fit-content;border:0;padding:clamp(24px,4vw,40px);width:min(560px,calc(100vw - 24px));max-height:calc(100vh - 24px);overflow:auto;background:var(--white);color:var(--ink);border-top:3px solid var(--green)}
.cv-m::backdrop{background:rgba(20,20,20,.72)}
.cv-m>.mono{color:var(--green-ink)}
.cv-m h2{font-size:clamp(1.5rem,3vw,2rem);font-weight:600;letter-spacing:-.02em;margin:8px 0 6px;padding-right:32px}
.cv-s{color:var(--ink-2);font-size:15px;margin-bottom:20px}
.cv-m .dg-f{padding:0;border:0;margin:0;background:none}
.cv-x{position:absolute;top:12px;right:14px;border:0;background:none;font-size:28px;line-height:1;cursor:pointer;color:var(--ink);width:44px;height:44px}
.cv-form .err{color:#8A0018;font-size:14px;margin-bottom:12px}
.cv-form select:invalid{color:var(--ink-3)}
.cv-ok{padding:8px 0}
.cv-ok strong{font-size:1.3rem;display:block;margin-bottom:8px}
.cv-ok a{text-decoration:underline}
.cv-asks{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px;align-items:center}
.cv-asks .mono{margin-right:6px;color:var(--ink-3)}
.cv-ask{display:inline-flex;align-items:center;gap:8px;border:1px solid var(--ink);padding:10px 14px;font-size:14px;font-weight:500;transition:background .2s,color .2s}
.cv-ask:hover{background:var(--ink);color:var(--white)}
.dark .cv-ask{border-color:rgba(255,255,255,.5);color:var(--white)}
.dark .cv-ask:hover{background:var(--green);border-color:var(--green);color:var(--dark)}
@media (max-width:560px){.cv-m .row{grid-template-columns:1fr;gap:0}}
/* logos de clientes com destaque no hover */
.logos{grid-template-columns:repeat(5,minmax(0,1fr))}
.logos li{position:relative;overflow:hidden;cursor:default;outline-offset:-3px}
.logos img{max-width:78%}
.lg-h{position:absolute;inset:0;background:#333333;color:#fff;display:flex;flex-direction:column;justify-content:center;padding:12px 16px;font-size:13px;line-height:1.35;opacity:0;transition:opacity .25s;text-align:left}
.lg-h b{color:var(--green);font-family:var(--mono);font-size:10.5px;letter-spacing:.06em;text-transform:uppercase;font-weight:500;margin-bottom:6px}
.logos li:hover .lg-h,.logos li:focus .lg-h,.logos li:focus-within .lg-h{opacity:1}
@media (max-width:900px){.logos{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:560px){.logos{grid-template-columns:repeat(2,minmax(0,1fr))}.logos li{aspect-ratio:3/2;padding:16px}.lg-h{font-size:12px;padding:10px 12px}}
.mq{display:grid;grid-template-columns:112px 1fr;gap:28px;align-items:start;margin-top:56px;padding-top:40px;border-top:2px solid var(--ink);max-width:960px}
.mq img{width:112px;height:112px;object-fit:cover;clip-path:polygon(0 0,100% 0,100% calc(100% - 14px),calc(100% - 14px) 100%,0 100%)}
.mq blockquote{font-size:clamp(1.25rem,2vw,1.6rem);line-height:1.35;letter-spacing:-.02em;font-weight:300}
.mq blockquote::before{content:"“";color:var(--green-ink);font-weight:600}
.mq figcaption{margin-top:16px;font-size:14px;color:var(--ink-2)}
.mq figcaption b{display:block;color:var(--ink);font-weight:600}
@media (max-width:560px){.mq{grid-template-columns:1fr;gap:18px}.mq img{width:88px;height:88px}}
'''

JS='''<script id="cv-js">(function(){
var NUM='%s',FREE=/@(gmail|hotmail|outlook|live|yahoo|bol|uol|icloud|terra|ig)\\./i,m=document.getElementById('cv-modal');
window.dataLayer=window.dataLayer||[];
var T=[['Amanda','amanda'],['Ariagne','ariagne'],['Gabriel','gabriel'],['Maurício','mauricio']],who=T[Math.floor(Math.random()*T.length)];
document.querySelectorAll('.dg-on').forEach(function(on){var im=on.querySelector('img');if(im)im.src=im.src.replace(/[a-z]+\\.(webp|jpg)$/,who[1]+'.$1');var b=on.querySelector('b');if(b)b.textContent=who[0]});
function q(){var p=new URLSearchParams(location.search),o=[];['utm_source','utm_medium','utm_campaign','utm_term','utm_content','gclid','fbclid'].forEach(function(k){if(p.get(k))o.push(k+'='+p.get(k))});return o.join(' · ')}
function open(conv,title){if(!m)return;var f=m.querySelector('form'),sw=m.querySelector('.cv-selw');f.dataset.conv=conv||'';m.querySelector('#cv-t').textContent=title||'Falar com um especialista';sw.hidden=!!conv;sw.querySelector('select').required=!conv;f.hidden=false;var ok=m.querySelector('.cv-ok');if(ok)ok.remove();if(m.showModal)m.showModal();else m.setAttribute('open','');var i=f.querySelector('input');if(i)i.focus()}
document.addEventListener('click',function(e){var a=e.target.closest('[data-cv-title]');if(!a)return;e.preventDefault();open(a.getAttribute('data-conv'),a.getAttribute('data-cv-title'))});
if(m){m.querySelector('.cv-x').addEventListener('click',function(){m.close()});m.addEventListener('click',function(e){if(e.target===m)m.close()})}
document.querySelectorAll('.cv-form').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();
  var er=f.querySelector('.err'),v={},bad='';['nome','email','whatsapp','empresa','cargo'].forEach(function(k){var i=f.querySelector('[name='+k+']');v[k]=i?i.value.trim():'';var inv=!v[k];if(k==='email'&&v[k]){inv=!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(v[k]);if(!inv&&FREE.test(v[k])){inv=true;bad='Use o seu e-mail corporativo.'}}if(k==='whatsapp'&&v[k].replace(/\\D/g,'').length<10)inv=true;if(i)i.setAttribute('aria-invalid',inv);if(inv&&!bad)bad='Preencha nome, e-mail corporativo, WhatsApp, empresa e cargo.'});
  var conv=f.dataset.conv,s=f.querySelector('select[name=conv]');if(!conv&&s&&!s.closest('[hidden]')){conv=s.value;s.setAttribute('aria-invalid',!conv);if(!conv&&!bad)bad='Escolha o que você quer resolver.'}
  if(bad){er.textContent=bad;er.hidden=false;return}er.hidden=true;conv=conv||'Site - Contato com especialista';
  var u=q(),msg='Olá! Vim pelo site da Introduce.\\n*'+conv+'*\\n\\nNome: '+v.nome+'\\nE-mail: '+v.email+'\\nWhatsApp: '+v.whatsapp+'\\nEmpresa: '+v.empresa+'\\nCargo: '+v.cargo+'\\nPágina: '+location.pathname+(u?'\\nOrigem: '+u:'');
  var url='https://wa.me/'+NUM+'?text='+encodeURIComponent(msg);
  dataLayer.push({event:'conversao',conversao:conv,pagina:location.pathname});
  var w=window.open(url,'_blank');if(!w)location.href=url;
  var ok=document.createElement('div');ok.className='cv-ok';ok.setAttribute('role','status');ok.innerHTML='<strong>Abrimos o WhatsApp com a sua solicitação.</strong><p>Envie a mensagem para falar com um especialista. Se a janela não abriu, <a href="'+url+'" target="_blank" rel="noopener">clique aqui</a>.</p>';f.hidden=true;f.parentNode.insertBefore(ok,f.nextSibling)})});
})();</script>'''%WA_COM

TEXT_HINTS=('diagnóstico','Proteger a minha empresa')

def transform(body, key='gen'):
    """Converte CTAs antigos para a conversão da página e injeta o modal."""
    label,conv=CV[key]
    def rep(mm):
        attrs_,inner=mm.group(2),mm.group(3)
        cls=re.search(r'class="([^"]*)"',attrs_)
        cls=cls.group(1) if cls else ''
        k=key
        if 'sos' in cls: k='csirt'
        elif 'prontidão' in inner: k='ready'
        l,c=CV[k]
        rest=re.sub(r'\s*data-conv="[^"]*"|\s*data-cv-title="[^"]*"','',attrs_)
        if k==key and any(h in inner for h in TEXT_HINTS) or (k=='ready'):
            arrow=re.search(r'<span[^>]*aria-hidden="true">[^<]*</span>',inner)
            inner=(l+' '+arrow.group(0)) if arrow else ('Falar com especialista' if conv else l)
        return f'<a href="#conversao"{rest} data-conv="{c or ""}" data-cv-title="{l}">{inner}</a>'
    body=re.sub(r'<a href="([^"]*#diagnostico)"([^>]*)>(.*?)</a>',rep,body,flags=re.S)
    # links diretos de WhatsApp passam a captar o dado antes
    body=re.sub(r'<a ([^>]*?)href="https://wa\.me/[^"]*"([^>]*)>',lambda mm:f'<a {mm.group(1)}href="#conversao" data-conv="{conv or ""}" data-cv-title="{label}"'+re.sub(r'\s*target="_blank"|\s*rel="noopener"','',mm.group(2))+'>',body)
    if conv:
        body=body.replace('class="esp-b" href="#conversao" data-conv="" data-cv-title="Falar com um especialista"',f'class="esp-b" href="#conversao" data-conv="{conv}" data-cv-title="{label}"')
    body=body.replace('Resposta em até 1 dia útil.','Resposta em até 5 min.').replace('para lhe atender','para te atender')
    if 'id="cv-modal"' not in body:
        body+='\n'+MODAL+'\n'+JS
    return body

STEPS=('Você preenche nome, empresa e contato.','O WhatsApp abre com a sua solicitação.','Um especialista responde em até 5 minutos.')

def section(key, mono, h2, lede='', with_select=False):
    lis=''.join(f'<li><span class="mono">0{i+1}</span>{s}</li>' for i,s in enumerate(STEPS))
    return f'''<section class="sec" id="diagnostico" style="background:var(--paper-2)">
  <div class="wrap dg">
    <div class="dg-l rv">
      <span class="mono">{mono}</span>
      <h2>{h2}</h2>
      <p>{lede}</p>
      <ul>{lis}</ul>
    </div>
    <div class="rv" style="grid-column:7/13">
      {form(key, idp='f', with_select=with_select)}
    </div>
  </div>
</section>'''
