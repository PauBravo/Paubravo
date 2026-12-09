import math
PHI=(1+5**.5)/2
G="#E8B04B"; GL="#F6D58A"; N="#0F0B1A"

def golden_parts(n):
    x,y,w,h=0.0,0.0,PHI,1.0
    sq=[];arcs=[]
    for i in range(n):
        k=i%4
        if k==0:
            s=h; sq.append((x,y,s)); c=(x+s,y+s); a=(x,y+s); b=(x+s,y); x,w=x+s,w-s
        elif k==1:
            s=w; sq.append((x,y,s)); c=(x,y+s); a=(x,y); b=(x+s,y+s); y,h=y+s,h-s
        elif k==2:
            s=h; sq.append((x+w-s,y,s)); c=(x+w-s,y); a=(x+w,y); b=(x+w-s,y+s); w=w-s
        else:
            s=w; sq.append((x,y+h-s,s)); c=(x+s,y+h-s); a=(x+s,y+h); b=(x,y+h-s); h=h-s
        arcs.append((a,b,s,c))
    return sq,arcs

def spiral_svg(size=200,pad=14,n=10,guides=True,stroke=3,color=G,op=1):
    sq,arcs=golden_parts(n)
    W,H=PHI,1.0; sc=(size-2*pad)/W
    ox=pad; oy=(size-H*sc)/2
    T=lambda p:(p[0]*sc+ox,p[1]*sc+oy)
    out=[]
    if guides:
        for (x,y,s) in sq[:7]:
            X,Y=T((x,y)); out.append(f'<rect x="{X:.2f}" y="{Y:.2f}" width="{s*sc:.2f}" height="{s*sc:.2f}" fill="none" stroke="{color}" stroke-opacity=".28" stroke-width="1"/>')
    d=""
    for i,(a,b,s,c) in enumerate(arcs):
        A=T(a);B=T(b);C=T(c)
        dx,dy=B[0]-A[0],B[1]-A[1]; mx,my=(A[0]+B[0])/2,(A[1]+B[1])/2
        sw=1 if ((C[0]-mx)*(-dy)+(C[1]-my)*dx)>0 else 0
        if i==0: d+=f"M{A[0]:.2f},{A[1]:.2f}"
        d+=f" A{s*sc:.2f},{s*sc:.2f} 0 0 {sw} {B[0]:.2f},{B[1]:.2f}"
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="{stroke}" stroke-linecap="round"/>')
    return out,None,None

def wave(x0,y0,x1,amp,cycles,decay=True,color=G,sw=3,grow=False):
    pts=[]
    for i in range(201):
        t=i/200; x=x0+(x1-x0)*t
        a=amp*((1-t) if decay else 1)
        if grow: a=amp*t
        pts.append((x,y0-a*math.sin(2*math.pi*cycles*t)))
    d="M"+" L".join(f"{x:.2f},{y:.2f}" for x,y in pts)
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"/>'

# Concept 1: Espiral de Fibonacci con guías + onda que nace del centro
def c1():
    out,end,_=spiral_svg(200,16,10,True,3.2)
    return out
# Concept 2: Sol Fibonacci: medio sol con rayos-onda 1,1,2,3,5,8,13
def c2():
    F=[1,2,3,5,8,13,21,13,8,5,3,2,1]; out=[]
    cx,cy=100,128; r0=34
    out.append(f'<path d="M{cx-r0},{cy} A{r0},{r0} 0 0 1 {cx+r0},{cy} Z" fill="{G}"/>')
    n=len(F)
    for i,f in enumerate(F):
        ang=math.pi*(i+0.5)/n; L=6+f*3.0
        a=r0+8; b=a+L
        x1=cx-a*math.cos(ang); y1=cy-a*math.sin(ang); x2=cx-b*math.cos(ang); y2=cy-b*math.sin(ang)
        out.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{G}" stroke-width="4.2" stroke-linecap="round"/>')
    out.append(f'<line x1="22" y1="{cy+10}" x2="178" y2="{cy+10}" stroke="{G}" stroke-opacity=".45" stroke-width="1.5"/>')
    return out
# Concept 3: Diálogo áureo: dos espirales (tú + artista invitada/o)
def c3():
    o1,_,_=spiral_svg(200,30,10,False,3.4)
    o2,_,_=spiral_svg(200,30,10,False,3.4,op=.55)
    g2=f'<g transform="rotate(180 100 100)">{"".join(o2)}</g>'
    return [f'<circle cx="100" cy="100" r="92" fill="none" stroke="{G}" stroke-opacity=".35" stroke-width="1.2"/>']+o1+[g2]
# Concept 4: A áurea: triángulo áureo (36°) con travesaño de onda
def c4():
    out=[]; apex=(100,18); base_y=178
    half=(base_y-apex[1])*math.tan(math.radians(18))
    L=(100-half,base_y); R=(100+half,base_y)
    out.append(f'<path d="M{L[0]:.2f},{L[1]} L{apex[0]},{apex[1]} L{R[0]:.2f},{R[1]}" fill="none" stroke="{G}" stroke-width="3.6" stroke-linejoin="round" stroke-linecap="round"/>')
    # golden cut height for wave: base_y - (h/phi^2)
    h=base_y-apex[1]; yw=base_y-h/PHI**2
    out.append(wave(28,yw,172,9,2.5,decay=False,sw=3))
    out.append(f'<circle cx="{apex[0]}" cy="{apex[1]-0}" r="6" fill="{G}"/>')
    # faint golden spiral inside
    return out

C=[("1 · Espiral de Fibonacci","La proporción áurea dibujada: los cuadrados 1, 1, 2, 3, 5, 8… y la espiral que crece sin repetirse, como cada sesión.",c1()),
   ("2 · Sol Fibonacci","Un sol que sale y sus rayos son una onda de sonido: cada barra mide 1, 2, 3, 5, 8, 13, 21… Aurea + Solar + sonido.",c2()),
   ("3 · Diálogo áureo","Dos espirales áureas que se encuentran: tú y la/el artista invitada/o, improvisando dentro del mismo círculo.",c3()),
   ("4 · A áurea","Una A formada por el triángulo áureo (36°). El travesaño es una onda, cortada justo en el punto áureo.",c4())]

def svg(body,size=200,bg=None):
    b=f'<rect width="{size}" height="{size}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}">{b}{"".join(body)}</svg>'

for i,(t,d,b) in enumerate(C,1):
    open(f"simbolo-{i}.svg","w").write(svg(b,bg=N))

cards="".join(f'''<div class="card"><div class="lock"><div class="sym">{svg(b)}</div>
<div class="wm">AUREA <b>SOLAR</b></div><div class="tg">improvisación · bajo · modulación</div></div>
<div class="row"><div class="ig">{svg(b)}</div><div class="hz"><div class="mini">{svg(b)}</div><div><div class="wm s">AUREA <b>SOLAR</b></div></div></div><div class="one">{svg([x.replace(G,"#F2EEF7") for x in b])}</div></div>
<h2>{t}</h2><p>{d}</p></div>''' for t,d,b in C)
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
body{{margin:0;background:#07050d;font-family:Inter;color:#F2EEF7;padding:36px}}
h1{{font:300 30px Inter;letter-spacing:.06em;margin:0 0 4px}} .sub{{color:#A59FB3;margin:0 0 28px;font-size:15px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:26px}}
.card{{background:{N};border:1px solid #2a1f45;border-radius:18px;padding:26px}}
.lock{{text-align:center;padding:10px 0 18px}} .sym{{width:190px;height:190px;margin:0 auto}}
.wm{{font:300 30px Inter;letter-spacing:.38em;color:#F2EEF7;margin-top:14px;padding-left:.38em}} .wm b{{font-weight:300;color:{G}}}
.wm.s{{font-size:17px;margin:0}}
.tg{{font:400 11px Inter;letter-spacing:.4em;color:#A59FB3;text-transform:uppercase;margin-top:8px}}
.row{{display:flex;gap:14px;align-items:center;justify-content:center;border-top:1px solid #2a1f45;padding-top:16px}}
.ig{{width:70px;height:70px;border-radius:50%;overflow:hidden;background:{N};border:2px solid #3B1F6E}}
.hz{{display:flex;align-items:center;gap:10px;background:#140e24;border-radius:10px;padding:8px 14px}} .mini{{width:40px;height:40px}}
.one{{width:62px;height:62px;background:#1A1033;border-radius:10px;padding:4px}}
h2{{font:500 19px Inter;color:{G};margin:18px 0 4px}} p{{margin:0;color:#CFC8DD;font-size:14px;line-height:1.5}}
</style></head><body><h1>Logo Aurea Solar · propuestas</h1>
<p class="sub">Proporción áurea (φ ≈ 1,618), Fibonacci y onda de sonido · dorado sobre noche. Abajo de cada una: foto de perfil de Instagram, versión horizontal para afiches y versión de un color para merch.</p>
<div class="grid">{cards}</div></body></html>'''
open("propuestas.html","w").write(html)
