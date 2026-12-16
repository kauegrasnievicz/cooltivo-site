import math, re
C=500
def P(a,r): t=math.radians(a); return (C+r*math.cos(t), C+r*math.sin(t))
def f(p): return f"{p[0]:.1f} {p[1]:.1f}"
def sector(a0,a1,ri,ro):
    return f"M{f(P(a0,ro))}A{ro} {ro} 0 0 1 {f(P(a1,ro))}L{f(P(a1,ri))}A{ri} {ri} 0 0 0 {f(P(a0,ri))}Z"
J=[
 dict(id='escudo',n='01',lines=['Escudo','Digital'],band='ESCUDO DIGITAL',body='#3D3D3D',ring='#2A2A2A',txt='#FFFFFF',ico='shield'),
 dict(id='guardioes',n='02',lines=['Guardiões','Digitais'],band='GUARDIÕES DIGITAIS',body='#8400FF',ring='#5A00AE',txt='#FFFFFF',ico='guard'),
 dict(id='pilares',n='03',lines=['Pilares de','Segurança'],band='PILARES DE SEGURANÇA',body='#00E6B4',ring='#00A884',txt='#06231C',ico='pillar'),
 dict(id='acao',n='04',lines=['Segurança','em Ação'],band='SEGURANÇA EM AÇÃO',body='#005BFF',ring='#003DB0',txt='#FFFFFF',ico='cloudlock'),
 dict(id='corp',n='05',lines=['Segurança','Corporativa','Avançada'],band='CORPORATIVA AVANÇADA',body='#FF7C00',ring='#C25A00',txt='#2A1400',ico='ff'),
]
I={
 'shield':'<g fill="none" stroke="currentColor" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round"><path d="M0 -26l22 8v14c0 15-10 24-22 30c-12-6-22-15-22-30v-14z"/><path d="M-10 1l7 7l13-14"/></g>',
 'guard':'<g fill="none" stroke="currentColor" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round"><path d="M-15 -16h30l-3 -8c-8 -4-16 -4-24 0z"/><path d="M-12 -14c0 14 24 14 24 0"/><path d="M-22 26c0-12 10-18 22-18s22 6 22 18"/><path d="M-6 10l6 8l6-8"/></g>',
 'pillar':'<g fill="none" stroke="currentColor" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round"><path d="M-22 -22h44"/><path d="M-18 -22c-4 0-6 4-6 6M18 -22c4 0 6 4 6 6"/><path d="M-16 -14h32"/><path d="M-12 -14v38M-4 -14v38M4 -14v38M12 -14v38"/></g>',
 'cloudlock':'<g fill="none" stroke="currentColor" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round"><path d="M-14 8h-6a12 12 0 0 1 0-24a17 17 0 0 1 32-4a11 11 0 0 1 10 22h-4"/><rect x="-10" y="4" width="20" height="18" rx="2"/><path d="M-6 4v-5a6 6 0 0 1 12 0v5"/></g>',
 'ff':'<g fill="none" stroke="currentColor" stroke-width="3.4" stroke-linejoin="round"><path d="M-22 -18l20 18l-20 18z"/><path d="M2 -18l20 18l-20 18z"/></g>',
}
G=1.0; segs=[]; notches=[]
for i,j in enumerate(J):
    a0=-126+72*i; a1=a0+72; mid=a0+36
    b0,b1=a0+G,a1-G
    top=math.sin(math.radians(mid))<0
    if top: lab=f"M{f(P(b0,413))}A413 413 0 0 1 {f(P(b1,413))}"
    else:   lab=f"M{f(P(b1,431))}A431 431 0 0 0 {f(P(b0,431))}"
    dx,dy=math.cos(math.radians(mid))*16,math.sin(math.radians(mid))*16
    cx,cy=P(mid,268)
    nl=len(j['lines']); y0=22 if nl==2 else 14
    tl=''.join(f'<tspan x="0" y="{y0+k*25}">{t}</tspan>' for k,t in enumerate(j['lines']))
    segs.append(f'''<g class="seg" id="seg-{j['id']}" data-front="{j['id']}" role="tab" tabindex="0" aria-controls="front-panel" aria-label="Jornada {j['n']}: {' '.join(j['lines'])}" style="--dx:{dx:.1f}px;--dy:{dy:.1f}px">
  <path class="seg-body" d="{sector(b0,b1,150,392)}" fill="{j['body']}"/>
  <path class="seg-band" d="{sector(b0,b1,398,448)}" fill="{j['ring']}"/>
  <path id="lbl-{j['id']}" d="{lab}" fill="none"/>
  <text class="seg-name"><textPath href="#lbl-{j['id']}" startOffset="50%" text-anchor="middle">{j['band']}</textPath></text>
  <g class="seg-in" transform="translate({cx:.1f} {cy-4:.1f})" style="color:{j['txt']}">
    <g class="seg-ico" transform="translate(0 -56)">{I[j['ico']]}</g>
    <text class="seg-num" y="{y0-24}" text-anchor="middle">{j['n']}</text>
    <text class="seg-verb" text-anchor="middle">{tl}</text>
  </g>
</g>''')
    t=a0; tip=P(t+2.6,423); l=P(t-1.4,411); r=P(t-1.4,435)
    notches.append(f'<path d="M{f(l)}L{f(tip)}L{f(r)}Z"/>')
ticks=[]
for i in range(180):
    a=i*2; L=10 if i%5==0 else 5; p1,p2=P(a,462),P(a,462+L)
    ticks.append(f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}"/>')
s=open('/home/claude/introduce-site/media/logos/introduce-in.svg').read()
inpaths=re.sub(r'<svg[^>]*>|</svg>','',s)
lead=P(-90,452); tail=P(-122,452)
svg=f'''<svg class="mandala-svg" viewBox="0 0 1000 1000" role="tablist" aria-label="Jornadas da Introduce">
  <defs>
    <radialGradient id="glow" cx="{C}" cy="{C}" r="450" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff" stop-opacity=".3"/><stop offset=".5" stop-color="#fff" stop-opacity=".05"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
    <linearGradient id="sweepG" gradientUnits="userSpaceOnUse" x1="{lead[0]:.0f}" y1="{lead[1]:.0f}" x2="{tail[0]:.0f}" y2="{tail[1]:.0f}"><stop offset="0" stop-color="#9EFF00" stop-opacity=".28"/><stop offset="1" stop-color="#9EFF00" stop-opacity="0"/></linearGradient>
    <mask id="reveal" maskUnits="userSpaceOnUse" x="0" y="0" width="1000" height="1000">
      <rect width="1000" height="1000" fill="black"/>
      <circle class="reveal-arc" cx="{C}" cy="{C}" r="250" fill="none" stroke="white" stroke-width="520" pathLength="100" transform="rotate(-126 {C} {C})"/>
    </mask>
  </defs>
  <g class="ticks" stroke="rgba(255,255,255,.26)" stroke-width="1.4">{''.join(ticks)}</g>
  <circle id="orbitPath" cx="{C}" cy="{C}" r="484" fill="none" stroke="rgba(255,255,255,.12)" stroke-dasharray="2 8"/>
  <g mask="url(#reveal)">
    {''.join(segs)}
    <g class="notches" fill="#9EFF00">{''.join(notches)}</g>
    <circle cx="{C}" cy="{C}" r="448" fill="url(#glow)" pointer-events="none" style="mix-blend-mode:soft-light"/>
    <g class="sweep" pointer-events="none">
      <path d="M{C} {C}L{lead[0]:.1f} {lead[1]:.1f}A452 452 0 0 0 {tail[0]:.1f} {tail[1]:.1f}Z" fill="url(#sweepG)"/>
      <line x1="{C}" y1="{C}" x2="{lead[0]:.1f}" y2="{lead[1]:.1f}" stroke="#9EFF00" stroke-width="2" stroke-opacity=".85"/>
    </g>
  </g>
  <circle class="spark" r="5" fill="#9EFF00"><animateMotion dur="12s" repeatCount="indefinite" path="M{C} {C-484}A484 484 0 1 1 {C-.1} {C-484}"/></circle>
  <circle class="spark" r="3.2" fill="#00FFC8"><animateMotion dur="19s" begin="-7s" repeatCount="indefinite" path="M{C} {C+484}A484 484 0 1 0 {C+.1} {C+484}"/></circle>
  <g class="hub" transform="translate({C} {C})">
    <circle r="140" fill="none" stroke="rgba(158,255,0,.35)" stroke-width="1.5" stroke-dasharray="3 9" class="hub-orbit"/>
    <circle r="118" fill="#141414" stroke="rgba(255,255,255,.14)" stroke-width="1.5"/>
    <circle r="118" class="hub-progress" fill="none" stroke="#9EFF00" stroke-width="3.5" pathLength="100" transform="rotate(-90)"/>
    <circle r="94" fill="none" stroke="rgba(255,255,255,.06)" stroke-width="16" class="hub-pulse"/>
    <g transform="translate(-40 -60) scale(1.07)" fill="#9EFF00">{inpaths}</g>
    <text y="50" text-anchor="middle" class="hub-label">5 jornadas</text>
  </g>
</svg>'''
open('/home/claude/work/build/mandala5.svgfrag','w').write(svg); print(len(svg))
