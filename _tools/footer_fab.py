"""Rodapé com navegação e botão flutuante do WhatsApp (index, tese e FOOT dos cases/serviços). Idempotente."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = 'M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.5-.3z'

def fnav(p):
    return (f'<!-- fnav --><div class="wrap fwrap"><div class="fnav">'
            f'<div><small>Serviços</small><a href="{p}servicos/posicionamento-de-marca.html">Posicionamento de marca</a><a href="{p}servicos/gestao-de-marca.html">Gestão de marca</a><a href="{p}servicos/consultoria-de-marketing.html">Consultoria de marketing</a></div>'
            f'<div><small>Cooltivo</small><a href="{p}cases/">Cases</a><a href="{p}conversa.html">Agendar diagnóstico</a><a href="{p}diagnostico-de-marca.html">Diagnóstico de marca</a><a href="{p}tese.html">Nossa tese</a><a href="{p}comunidade/">Comunidade</a><a href="{p}talentos/">Talentos</a></div>'
            f'</div></div><!-- /fnav -->')

WA = 'https://wa.me/5554991000102?text=' + 'Ol%C3%A1%2C%20Kau%C3%AA!%20Vim%20pelo%20site%20da%20Cooltivo.'
def FAB(p=''):
    return ('<!-- fab --><a class="wa-fab" id="waFab" href="' + WA + '" target="_blank" rel="noopener" aria-label="Conversar com Kauê Grasnievicz, diretor da Cooltivo, no WhatsApp">'
            '<span class="fab-av"><img src="' + p + 'img/kaue-avatar.jpg" alt="" width="48" height="48"><i class="fab-on" aria-hidden="true"></i></span>'
            '<span class="fab-tx"><em>Conversar com</em><b>Kauê Grasnievicz</b><small><i class="fab-dot" aria-hidden="true"></i>Diretor da Cooltivo · online</small></span>'
            '<svg class="fab-wa" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="' + PATH + '"/></svg></a>'
            '<script>(function(){var f=document.getElementById("waFab"),c=document.querySelector("#contato,section.cta");if(!f||!c||!("IntersectionObserver" in window))return;'
            'new IntersectionObserver(function(e){f.classList.toggle("hide",e[0].isIntersecting)},{threshold:.05}).observe(c)})();</script><!-- /fab -->')

CSS = '''/* fab+fnav */
footer .fnav{width:100%;display:grid;grid-template-columns:repeat(2,minmax(0,auto));justify-content:start;align-items:start;gap:18px 88px;padding-bottom:26px;margin-bottom:26px;border-bottom:1px solid rgba(249,243,227,.18)}
footer .fnav>div{display:flex;flex-wrap:wrap;align-items:center;align-content:flex-start;gap:8px 22px}
footer .fnav small{width:100%;font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;opacity:.6;margin-bottom:4px}
footer .fnav a{font-size:15px;font-weight:600;text-decoration:none;opacity:.88}
footer .fnav a:hover{opacity:1;text-decoration:underline;text-underline-offset:4px}
.wa-fab{position:fixed;right:24px;bottom:calc(24px + env(safe-area-inset-bottom,0px));z-index:60;display:flex;align-items:center;gap:12px;padding:12px 14px 12px 12px;border-radius:22px;background:#fff;color:#1d3a2a;text-decoration:none;box-shadow:0 14px 34px rgba(23,38,29,.22),0 0 0 1px rgba(29,58,42,.08);transition:opacity .3s,transform .3s,box-shadow .25s}
.wa-fab:hover{transform:translateY(-2px);box-shadow:0 18px 40px rgba(23,38,29,.28),0 0 0 1px rgba(54,108,76,.25)}
.wa-fab:focus-visible{outline:3px solid #366c4c;outline-offset:3px}
.fab-av{position:relative;flex:none;width:52px;height:52px}
.fab-av img{width:52px;height:52px;border-radius:50%;object-fit:cover;display:block}
.fab-on{position:absolute;right:0;bottom:1px;width:13px;height:13px;border-radius:50%;background:#25d366;box-shadow:0 0 0 3px #fff}
.fab-tx{display:flex;flex-direction:column;gap:2px;line-height:1.15}
.fab-tx em{font:500 12px/1.2 var(--font);font-style:normal;color:#5b6b61}
.fab-tx b{font:700 15px/1.15 var(--font);color:#1d3a2a}
.fab-tx small{display:flex;align-items:center;gap:6px;margin-top:2px;font:500 12px/1.2 var(--font);color:#5b6b61}
.fab-dot{width:7px;height:7px;border-radius:50%;background:#25d366;animation:fabp 2.4s ease-in-out infinite}
@keyframes fabp{0%,100%{box-shadow:0 0 0 0 rgba(37,211,102,.5)}50%{box-shadow:0 0 0 5px rgba(37,211,102,0)}}
.fab-wa{width:22px;height:22px;flex:none;color:#25d366;align-self:flex-start;margin-left:4px}
.wa-fab.hide{opacity:0;transform:scale(.9);pointer-events:none}
@media (max-width:760px){.wa-fab{right:12px;bottom:calc(12px + env(safe-area-inset-bottom,0px));padding:10px 12px 10px 10px;gap:10px;border-radius:20px}.fab-av,.fab-av img{width:44px;height:44px}.fab-tx b{font-size:14px}.fab-tx em,.fab-tx small{font-size:11.5px}.fab-wa{width:20px;height:20px}footer .fnav{grid-template-columns:1fr;gap:22px}}
@media (prefers-reduced-motion:reduce){.fab-dot{animation:none}}
@media print{.wa-fab{display:none}}
/* /fab+fnav */'''

def apply(html, p, css_inline=True):
    html = re.sub(r'\s*<!-- fnav -->.*?<!-- /fnav -->', '', html, flags=re.S)
    html = re.sub(r'<footer>\s*<div class="wrap">', '<footer>\n    <div class="wrap">', html, count=1)
    html = re.sub(r'<!-- fab -->.*?<!-- /fab -->', '', html, flags=re.S)
    html = re.sub(r'<a class="wa-fab" id="waFab".*?</a>\n?', '', html, flags=re.S)
    html = html.replace('<footer>\n    <div class="wrap">', '<footer>\n    ' + fnav(p) + '\n    <div class="wrap">', 1)
    html = html.replace('</body>', FAB(p) + '\n</body>', 1)
    if css_inline:
        html = re.sub(r'/\* fab\+fnav \*/.*?/\* /fab\+fnav \*/\n?', '', html, flags=re.S)
        html = html.replace('</style>', CSS + '\n</style>', 1)
    return html

if __name__ == '__main__':
    for f in ['index.html', 'tese.html']:
        fp = os.path.join(ROOT, f); h = open(fp, encoding='utf-8').read()
        if f == 'index.html':
            # remove regras antigas do fab (mobile) e o script antigo
            h = re.sub(r'\n  \.wa-fab\{display:flex;position:fixed[^\n]*', '', h)
            h = re.sub(r'\n  \.wa-fab svg\{width:28px;height:28px\}', '', h)
            h = re.sub(r'\n  \.wa-fab\.hide\{[^\n]*', '', h)
            h = h.replace("\n  const fab=document.getElementById('waFab'),cta=document.getElementById('contato');if(!fab||!cta)return;\n  const io=new IntersectionObserver(es=>fab.classList.toggle('hide',es[0].isIntersecting),{threshold:.05});io.observe(cta);", '')
        h = apply(h, '')
        open(fp, 'w', encoding='utf-8').write(h); print('ok', f)
    c = os.path.join(ROOT, 'cases', 'cases.css'); t = open(c, encoding='utf-8').read()
    t = re.sub(r'/\* fab\+fnav \*/.*?/\* /fab\+fnav \*/\n?', '', t, flags=re.S) + '\n' + CSS + '\n'
    open(c, 'w', encoding='utf-8').write(t); print('ok cases.css')
