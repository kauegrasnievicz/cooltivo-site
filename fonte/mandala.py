import math, os, re
CX,CY=500,520
def P(th,r): 
    a=math.radians(th); return (CX+r*math.cos(a), CY-r*math.sin(a))
def f(p): return f"{p[0]:.1f} {p[1]:.1f}"
def sector(t1,t2,ri,ro):
    a,b=P(t1,ro),P(t2,ro); c,d=P(t2,ri),P(t1,ri)
    return f"M{f(a)}A{ro} {ro} 0 0 1 {f(b)}L{f(c)}A{ri} {ri} 0 0 0 {f(d)}Z"
def arc(t1,t2,r):
    return f"M{f(P(t1,r))}A{r} {r} 0 0 1 {f(P(t2,r))}"
G=1.1
fronts=[
 dict(id='grc',t1=180,t2=120,name='GRC',verb='Governar',sub='risco na língua do board',
      body='#8400FF',band='#5A00AE',txt='#FFFFFF'),
 dict(id='soc',t1=120,t2=60,name='SOC',verb='Detectar e responder',sub='24×7, com gente investigando',
      body='#005BFF',band='#003DB0',txt='#FFFFFF'),
 dict(id='iso',t1=60,t2=0,name='ISO 27001',verb='Comprovar',sub='maturidade até o SGSI',
      body='#00E6B4',band='#00A884',txt='#06231C'),
]
icons={
 'grc':'<path d="M-22 -6h44M-18 -6v26M-6 -6v26M6 -6v26M18 -6v26M-24 22h48M0 -26l26 14h-52z" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"/>',
 'soc':'<g fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round"><circle r="24"/><circle r="13"/><path d="M0 0L17 -17"/></g><circle r="3.6" fill="currentColor"/>',
 'iso':'<g fill="none" stroke="currentColor" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"><path d="M0 -27l22 8v15c0 15-10 24-22 29c-12-5-22-14-22-29v-15z"/><path d="M-10 0l7 7l13-14"/></g>',
}
out=[]
for fr in fronts:
    t1,t2=fr['t1']-G,fr['t2']+G
    mid=(fr['t1']+fr['t2'])/2
    dx,dy=math.cos(math.radians(mid))*16,-math.sin(math.radians(mid))*16
    cx,cy=P(mid,292)
    out.append(f'''<g class="seg" id="seg-{fr['id']}" data-front="{fr['id']}" role="tab" tabindex="0" aria-controls="front-panel" aria-label="{fr['name']}: {fr['verb']}" style="--dx:{dx:.1f}px;--dy:{dy:.1f}px;--txt:{fr['txt']}">
  <path class="seg-body" d="{sector(t1,t2,165,398)}" fill="{fr['body']}"/>
  <path class="seg-band" d="{sector(t1,t2,404,456)}" fill="{fr['band']}"/>
  <path id="lbl-{fr['id']}" d="{arc(t1,t2,422)}" fill="none"/>
  <text class="seg-name"><textPath href="#lbl-{fr['id']}" startOffset="50%" text-anchor="middle">{fr['name']}</textPath></text>
  <g class="seg-in" transform="translate({cx:.1f} {cy-26:.1f})" style="color:{fr['txt']}">
    <g class="seg-ico">{icons[fr['id']]}</g>
    <text y="58" text-anchor="middle" class="seg-verb">{fr['verb']}</text>
    <text y="82" text-anchor="middle" class="seg-sub">{fr['sub']}</text>
  </g>
</g>''')
ticks=[]
for i in range(144):
    a=i*360/144; L=10 if i%6==0 else 5
    p1,p2=P(a,468),P(a,468+L)
    ticks.append(f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}"/>')
s=open('/home/claude/introduce-site/media/logos/introduce-in.svg').read()
inpaths=re.sub(r'<svg[^>]*>|</svg>','',s)
lead=P(180,460); tail=P(208,460)
svg=f'''<svg class="mandala-svg" viewBox="0 0 1000 660" role="tablist" aria-label="Frentes de solução">
  <defs>
    <clipPath id="semi"><path d="M0 0H1000V{CY-3}H0Z"/></clipPath>
    <radialGradient id="glow" cx="{CX}" cy="{CY}" r="460" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#fff" stop-opacity=".34"/><stop offset=".45" stop-color="#fff" stop-opacity=".06"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="sweepG" gradientUnits="userSpaceOnUse" x1="{lead[0]:.0f}" y1="{lead[1]:.0f}" x2="{tail[0]:.0f}" y2="{tail[1]:.0f}">
      <stop offset="0" stop-color="#9EFF00" stop-opacity=".55"/><stop offset="1" stop-color="#9EFF00" stop-opacity="0"/>
    </linearGradient>
    <mask id="reveal" maskUnits="userSpaceOnUse" x="0" y="0" width="1000" height="660">
      <rect width="1000" height="660" fill="black"/>
      <path class="reveal-arc" d="M{CX-250} {CY}A250 250 0 0 1 {CX+250} {CY}" fill="none" stroke="white" stroke-width="520" pathLength="100"/>
      <rect y="{CY}" width="1000" height="200" fill="white"/>
    </mask>
  </defs>
  <g clip-path="url(#semi)"><g class="ticks" stroke="rgba(255,255,255,.28)" stroke-width="1.4">{''.join(ticks)}</g></g>
  <g mask="url(#reveal)">
    {''.join(out)}
    <path d="M{f(P(180,456))}A456 456 0 0 1 {f(P(0,456))}Z" fill="url(#glow)" pointer-events="none" style="mix-blend-mode:soft-light"/>
    <g clip-path="url(#semi)" pointer-events="none"><g class="sweep">
      <path d="M{CX} {CY}L{lead[0]:.1f} {lead[1]:.1f}A460 460 0 0 0 {tail[0]:.1f} {tail[1]:.1f}Z" fill="url(#sweepG)"/>
      <line x1="{CX}" y1="{CY}" x2="{lead[0]:.1f}" y2="{lead[1]:.1f}" stroke="#9EFF00" stroke-width="2" stroke-opacity=".9"/>
    </g></g>
  </g>
  <path id="orbitPath" d="M{f(P(180,480))}A480 480 0 0 1 {f(P(0,480))}" fill="none" stroke="rgba(255,255,255,.12)" stroke-dasharray="2 7"/>
  <circle class="spark" r="4.5" fill="#9EFF00"><animateMotion dur="9s" repeatCount="indefinite" calcMode="linear"><mpath href="#orbitPath"/></animateMotion></circle>
  <circle class="spark" r="3" fill="#00FFC8" opacity=".8"><animateMotion dur="14s" begin="-5s" repeatCount="indefinite" keyPoints="1;0" keyTimes="0;1" calcMode="linear"><mpath href="#orbitPath"/></animateMotion></circle>
  <g class="hub" transform="translate({CX} {CY})">
    <circle r="150" fill="none" stroke="rgba(158,255,0,.35)" stroke-width="1.5" stroke-dasharray="3 9" class="hub-orbit"/>
    <circle r="124" fill="#161616" stroke="rgba(255,255,255,.14)" stroke-width="1.5"/>
    <circle r="124" class="hub-progress" fill="none" stroke="#9EFF00" stroke-width="3" pathLength="100" transform="rotate(-90)"/>
    <circle r="100" fill="none" stroke="rgba(255,255,255,.06)" stroke-width="18" class="hub-pulse"/>
    <g transform="translate(-44 -62) scale(1.18)" fill="#9EFF00">{inpaths}</g>
    <text y="58" text-anchor="middle" class="hub-label">Do front ao board</text>
  </g>
</svg>'''
open('/home/claude/work/build/mandala.svgfrag','w').write(svg)
print(len(svg))
