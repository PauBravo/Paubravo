import math
PHI=(1+5**.5)/2
GOLD="#F2B84B"; MAG="#B23BC8"; SKY="#7FD3F0"; NIGHT="#1A0F24"; CREAM="#F4EDF7"; MUTED="#B9A9C4"
def defs():
    return f'''<defs>
<linearGradient id="gm" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="{MAG}"/><stop offset="1" stop-color="{GOLD}"/></linearGradient>
<linearGradient id="gs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GOLD}"/><stop offset="1" stop-color="{MAG}"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="{GOLD}" stop-opacity=".35"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>
</defs>'''
# 1. Sol de fa: one bold golden spiral = bass clef; sun at eye; two dots
def sol_de_fa(cx,cy,s,col="url(#gm)",sun=GOLD,glow=True):
    b=math.log(PHI)/(math.pi/2)
    hx,hy=cx-0.3*s,cy-0.22*s
    r0=0.13*s
    pts=[]
    T=1.72*math.pi
    for i in range(300):
        t=T*i/299
        r=r0*math.exp(b*t)
        ang=math.pi+t
        pts.append((hx+r*math.cos(ang), hy+r*math.sin(ang)))
    d="M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in pts)
    g=''
    if glow: g+=f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{0.32*s:.1f}" fill="url(#glow)"/>'
    g+=f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{0.1*s:.1f}" stroke-linecap="round"/>'
    g+=f'<circle cx="{hx-r0*0.55:.1f}" cy="{hy+r0*0.15:.1f}" r="{0.14*s:.1f}" fill="{sun}"/>'
    dx=cx+0.62*s
    g+=f'<circle cx="{dx:.1f}" cy="{cy-0.42*s:.1f}" r="{0.07*s:.1f}" fill="{sun}"/><circle cx="{dx:.1f}" cy="{cy-0.08*s:.1f}" r="{0.07*s:.1f}" fill="{sun}"/>'
    return g
# 2. Sol modulado: sun disc, lower half becomes waves of growing amplitude
def sol_modulado(cx,cy,r,top=GOLD,wave="url(#gs)",bg=NIGHT,id="c"):
    g=f'<clipPath id="{id}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'
    g+=f'<path d="M{cx-r},{cy} A{r},{r} 0 0 1 {cx+r},{cy} Z" fill="{top}"/>'
    n=5; sw=r*0.06
    lines=''
    for k in range(n):
        y=cy+r*(0.2+k*0.19)
        amp=r*(0.02+0.012*k)
        freq=3
        pts=[]
        for i in range(161):
            x=cx-r+2*r*i/160
            pts.append(f"{x:.1f},{y+amp*math.sin(freq*math.pi*2*i/160):.1f}")
        lines+=f'<polyline points="{" ".join(pts)}" fill="none" stroke="{wave}" stroke-width="{sw:.1f}" stroke-linecap="round"/>'
    g+=f'<g clip-path="url(#{id})">{lines}</g>'
    return g
# 3. A áurea: golden triangle (36°) as an A, sun rising through the crossbar
def a_aurea(cx,cy,h,col=CREAM,sun=GOLD,sw=None):
    sw=sw or h*0.06
    half=h*math.tan(math.radians(18))
    top=(cx,cy-h/2); l=(cx-half,cy+h/2); rr=(cx+half,cy+h/2)
    yb=cy+h/2-h/PHI**2   # crossbar at golden cut
    wb=half*(cy+h/2-yb)/h
    g=f'<circle cx="{cx}" cy="{yb:.1f}" r="{wb*1.15:.1f}" fill="{sun}"/>'
    g+=f'<path d="M{l[0]:.1f},{l[1]:.1f} L{top[0]:.1f},{top[1]:.1f} L{rr[0]:.1f},{rr[1]:.1f}" fill="none" stroke="{col}" stroke-width="{sw:.1f}" stroke-linejoin="miter" stroke-miterlimit="12" stroke-linecap="butt"/>'
    g+=f'<line x1="{cx-wb*1.45:.1f}" y1="{yb:.1f}" x2="{cx+wb*1.45:.1f}" y2="{yb:.1f}" stroke="{MAG}" stroke-width="{sw*0.75:.1f}" stroke-linecap="round"/>'
    return g
def svg(w,h,body,bg=None):
    b=f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{defs()}{b}{body}</svg>'
def word(x,y,size,c1=CREAM,c2=GOLD,anchor="start"):
    return f'<text x="{x}" y="{y}" font-family="Inter Display" font-weight="300" font-size="{size}" letter-spacing="{size*0.18:.0f}" text-anchor="{anchor}" fill="{c1}">AUREA <tspan fill="{c2}" font-weight="500">SOLAR</tspan></text>'
def tag(x,y,size,c=MUTED,anchor="start"):
    return f'<text x="{x}" y="{y}" font-family="Inter" font-weight="400" font-size="{size}" letter-spacing="{size*0.3:.0f}" text-anchor="{anchor}" fill="{c}">IMPROVISACIÓN DESDE EL BAJO</text>'
marks={
 "1-sol-de-fa": lambda cx,cy,s,**k: sol_de_fa(cx-0.08*s,cy+0.12*s,s*1.4),
 "2-sol-modulado": lambda cx,cy,s,**k: sol_modulado(cx,cy,s*0.82,id=k.get("id","c")),
 "3-a-aurea": lambda cx,cy,s,**k: a_aurea(cx,cy,s*1.7,col=k.get("col",CREAM)),
}
out={}
for i,(name,m) in enumerate(marks.items()):
    out[name+"-perfil"]=svg(1080,1080,m(540,540,330,id=f"p{i}"),NIGHT)
    out[name+"-horizontal"]=svg(2000,700,m(350,350,230,id=f"h{i}")+word(700,370,110)+tag(706,470,34),NIGHT)
    out[name+"-chico"]=svg(220,220,m(110,110,68,id=f"s{i}"),NIGHT)
    out[name+"-claro"]=svg(1080,1080,m(540,540,330,id=f"c{i}",col=NIGHT),CREAM)
for n,s in out.items(): open(n+".svg","w").write(s)
# sheet
cards=''
titles={"1-sol-de-fa":"1 · Sol de fa","2-sol-modulado":"2 · Sol modulado","3-a-aurea":"3 · A áurea"}
notes={"1-sol-de-fa":"La llave de fa en un solo trazo grueso. El sol es la cabeza de la llave. Sin triángulos ni constelación: se lee bien chiquito.",
"2-sol-modulado":"Medio sol arriba y abajo el sonido: ondas que crecen como un trémolo. Sol sobre el mar, como en Valparaíso.",
"3-a-aurea":"La A es un triángulo áureo. La barra magenta está justo en el corte áureo y el sol sale por ahí."}
for k in marks:
    cards+=f'''<section><h2>{titles[k]}</h2><p>{notes[k]}</p>
<div class="row"><img class="pf" src="{k}-perfil.svg"><img class="sm" src="{k}-chico.svg"><img class="sm2" src="{k}-chico.svg"><img class="pf" src="{k}-claro.svg"></div>
<img class="hz" src="{k}-horizontal.svg"></section>'''
html=f'''<html><head><style>body{{margin:0;background:#120A19;color:{CREAM};font-family:Inter;padding:56px}}
h1{{font:600 44px 'Inter Display';margin:0 0 40px}}h2{{font:600 30px 'Inter Display';margin:0 0 8px}}p{{color:{MUTED};font-size:20px;margin:0 0 20px;max-width:900px}}
section{{background:#22152F;border-radius:20px;padding:32px;margin-bottom:32px}}.row{{display:flex;gap:24px;align-items:center;margin-bottom:24px}}
.pf{{width:300px;border-radius:50%}}.sm{{width:90px;border-radius:50%}}.sm2{{width:44px;border-radius:50%}}.hz{{width:100%;border-radius:12px}}</style></head>
<body><h1>Aurea Solar · 3 logos nuevos</h1>{cards}</body></html>'''
open("hoja.html","w").write(html)
