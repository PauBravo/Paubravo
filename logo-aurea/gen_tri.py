import math
from gen_final import rosa, wm, tag, svg, G, N, W
PHI=(1+5**.5)/2
def P(pts): return " ".join(f"{x:.2f},{y:.2f}" for x,y in pts)

def pentagram(cx,cy,R,rot,sw,col,op=1):
    v=[(cx+R*math.cos(rot+2*math.pi*i/5),cy+R*math.sin(rot+2*math.pi*i/5)) for i in range(5)]
    star=[v[(2*i)%5] for i in range(5)]
    return f'<polygon points="{P(star)}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" opacity="{op}"/>'

# A: Rosa de Venus + pentagrama de Venus (las 5 conjunciones en 8 años)
def opcionA(cx,cy,R,sw,col):
    # dirección de las conjunciones: t=8m/5, vector (v-e) apunta a ángulo 2πt+π (y invertida)
    aV=0.723;best=None
    for i in range(20000):
        t=8*i/20000; ex,ey=math.cos(2*math.pi*t),math.sin(2*math.pi*t)
        vx,vy=aV*math.cos(2*math.pi*t*13/8),aV*math.sin(2*math.pi*t*13/8)
        d=math.hypot(vx-ex,vy-ey)
        if best is None or d<best[0]: best=(d,math.atan2(-(vy-ey),vx-ex))
    rot=best[1]
    s=f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{col}" stroke-width="{sw*0.6}" opacity=".55"/>'
    s+=pentagram(cx,cy,R,rot,sw*0.6,col,.55)
    s+=rosa(cx,cy,R*0.9,sw,col)
    return s

# Espiral de triángulos áureos (36°-72°-72°), subdivisión recursiva
def tri_spiral(cx,cy,size,sw,col,tri_op=.45,n=11,rot=0):
    L=1.0; b=L/PHI
    A=(0,0); Bp=(L*math.sin(math.radians(18)),L*math.cos(math.radians(18))); C=(-Bp[0],Bp[1])
    tris=[]; arcs=[]; p,q,r=A,Bp,C
    for _ in range(n):
        s=(p[0]+(r[0]-p[0])/PHI,p[1]+(r[1]-p[1])/PHI)
        tris.append((p,q,r)); 
        rad=math.dist(s,p); a1=math.atan2(p[1]-s[1],p[0]-s[0]); a2=math.atan2(q[1]-s[1],q[0]-s[0])
        d=(a2-a1+math.pi)%(2*math.pi)-math.pi
        arcs+= [(s[0]+rad*math.cos(a1+d*k/40),s[1]+rad*math.sin(a1+d*k/40)) for k in range(41)]
        p,q,r=q,r,s
    pole=p
    allp=[p_ for t in tris for p_ in t]+arcs
    xs=[x for x,_ in allp]; ys=[y for _,y in allp]
    mx,my=(min(xs)+max(xs))/2,(min(ys)+max(ys))/2
    sc=size/max(max(ys)-min(ys),max(xs)-min(xs)); c,sn=math.cos(rot),math.sin(rot)
    def T(pt):
        x,y=(pt[0]-mx)*sc,(pt[1]-my)*sc
        return (cx+x*c-y*sn, cy+x*sn+y*c)
    out="".join(f'<polygon points="{P([T(a) for a in t])}" fill="none" stroke="{col}" stroke-width="{sw*0.55}" stroke-linejoin="round" opacity="{tri_op}"/>' for t in tris)
    out+=f'<path d="M{" L".join(f"{x:.2f},{y:.2f}" for x,y in map(T,arcs))}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"/>'
    px,py=T(pole); out+=f'<circle cx="{px:.2f}" cy="{py:.2f}" r="{size*0.045:.2f}" fill="{col}"/>'
    return out

# B: Espiral de triángulos áureos sola
def opcionB(cx,cy,R,sw,col): return tri_spiral(cx,cy,R*1.8,sw,col)
# C: Espiral de triángulos áureos dentro del círculo solar
def opcionC(cx,cy,R,sw,col):
    s=f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{col}" stroke-width="{sw}"/>'
    s+=f'<circle cx="{cx}" cy="{cy}" r="{R*0.93}" fill="none" stroke="{col}" stroke-width="{sw*0.5}" opacity=".5"/>'
    return s+tri_spiral(cx,cy,R*1.5,sw,col,.4)

opts=[("A","Rosa + pentagrama de Venus","5 conjunciones · 8 años · 13 órbitas",opcionA),
      ("B","Espiral de triángulos áureos","cada triángulo es φ veces el siguiente",opcionB),
      ("C","Sol de triángulos áureos","la espiral áurea dentro del sol",opcionC)]
for k,_,_,f in opts:
    open(f"tri-{k}.svg","w").write(svg(1000,1000,f(500,500,440,6,G),N))
cards="".join(f'''<div class="c"><svg viewBox="0 0 1000 1000" width="440" height="440">{f(500,500,440,6,G)}</svg>
<div class="ig"><svg viewBox="0 0 1000 1000" width="90" height="90" style="border-radius:50%;background:{N}">{f(500,500,400,9,G)}</svg>
<svg viewBox="0 0 1000 1000" width="36" height="36" style="border-radius:50%;background:{N}">{f(500,500,400,12,G)}</svg></div>
<h2>{k} · {t}</h2><p>{d}</p></div>''' for k,t,d,f in opts)
open("propuestas-triangulos.html","w").write(f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
body{{margin:0;background:#07050d;color:#F2EEF7;font-family:Inter;padding:40px}}h1{{font-weight:300;letter-spacing:.06em}}
.r{{display:flex;gap:28px}}.c{{background:{N};padding:30px;border-radius:18px;width:440px}}
.ig{{display:flex;gap:16px;align-items:center;margin:16px 0}}h2{{font-weight:400;font-size:24px;margin:8px 0;color:{G}}}p{{color:#A59FB3;font-size:17px;margin:0}}
</style></head><body><h1>Aurea Solar · triángulos + Fibonacci</h1><div class="r">{cards}</div></body></html>''')
