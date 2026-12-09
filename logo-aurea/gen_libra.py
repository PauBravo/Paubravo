import math
PHI=(1+5**.5)/2; G="#E8B04B"; N="#0F0B1A"
def ln(x1,y1,x2,y2,w=3.4,c=G,op=1): return f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{c}" stroke-opacity="{op}" stroke-width="{w}" stroke-linecap="round"/>'

# A · Sol de Libra: glifo ♎ (sol sobre horizonte + línea base) con rayos Fibonacci
def libra_sol(raycount=13):
    out=[]; cx,cy=100,118; r=30
    out.append(f'<path d="M{cx-r},{cy} A{r},{r} 0 0 1 {cx+r},{cy}" fill="none" stroke="{G}" stroke-width="3.6"/>')
    out.append(f'<path d="M{cx-r+9},{cy} A{r-9},{r-9} 0 0 1 {cx+r-9},{cy} Z" fill="{G}"/>')
    F=[1,2,3,5,8,13,21,13,8,5,3,2,1]; n=len(F)
    for i,f in enumerate(F):
        a=math.pi*(i+0.5)/n; L=4+f*2.6; s=r+8; e=s+L
        out.append(ln(cx-s*math.cos(a),cy-s*math.sin(a),cx-e*math.cos(a),cy-e*math.sin(a),3.4))
    out.append(ln(30,cy,170,cy,3.4)); out.append(ln(30,cy+20,170,cy+20,3.4))
    return out

# B · Rosa de Venus: trayectoria Venus-Tierra 8:13 con sol al centro
def rosa_venus():
    out=[]; pts=[]; aV=0.723; R=78/ (1+aV)
    for i in range(2001):
        t=8*i/2000
        ex,ey=math.cos(2*math.pi*t),math.sin(2*math.pi*t)
        vx,vy=aV*math.cos(2*math.pi*t*13/8),aV*math.sin(2*math.pi*t*13/8)
        pts.append((100+(vx-ex)*R,100+(vy-ey)*R))
    d="M"+" L".join(f"{x:.2f},{y:.2f}" for x,y in pts)
    out.append(f'<path d="{d}" fill="none" stroke="{G}" stroke-width="1.5" stroke-opacity=".9"/>')
    out.append(f'<circle cx="100" cy="100" r="9" fill="{G}"/>')
    return out

# C · Pentagrama áureo + Libra: pentágono/pentagrama (φ) con el glifo ♎ en el centro
def penta_libra():
    out=[]; cx,cy,R=100,104,80
    P=[(cx+R*math.sin(2*math.pi*k/5),cy-R*math.cos(2*math.pi*k/5)) for k in range(5)]
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{G}" stroke-opacity=".4" stroke-width="1.4"/>')
    order=[0,2,4,1,3,0]
    d="M"+" L".join(f"{P[k][0]:.2f},{P[k][1]:.2f}" for k in order)
    out.append(f'<path d="{d}" fill="none" stroke="{G}" stroke-opacity=".55" stroke-width="1.6" stroke-linejoin="round"/>')
    # glifo libra al centro del pentágono interior
    r=17; y=cy+8
    out.append(f'<path d="M{cx-r},{y} A{r},{r} 0 0 1 {cx+r},{y}" fill="{G}"/>')
    out.append(ln(cx-31,y,cx+31,y,3)); out.append(ln(cx-31,y+11,cx+31,y+11,3))
    return out

# D · Libra sonora: glifo ♎ donde la línea de abajo es una onda (el bajo) y el sol es una espiral áurea
def libra_onda():
    out=[]; cx,cy=100,112; r=34
    out.append(f'<path d="M{cx-r},{cy} A{r},{r} 0 0 1 {cx+r},{cy}" fill="none" stroke="{G}" stroke-width="3.6"/>')
    # espiral áurea dentro del semicírculo (log)
    pts=[]
    for i in range(400):
        th=math.pi*i/400*3.2
        rr=(r-6)*PHI**(-2*th/math.pi)
        pts.append((cx+rr*math.cos(math.pi-th),cy-rr*abs(math.sin(math.pi-th)) if math.sin(math.pi-th)>=0 else cy-rr*math.sin(math.pi-th)))
    pts=[]
    for i in range(500):
        th=4*math.pi*i/500
        rr=(r-6)*PHI**(-2*th/math.pi)
        ang=math.pi-th
        pts.append((cx+rr*math.cos(ang),cy-rr*math.sin(ang)))
    pts=[p for p in pts if p[1]<=cy+0.01]
    d="M"+" L".join(f"{x:.2f},{y:.2f}" for x,y in pts)
    out.append(f'<path d="{d}" fill="none" stroke="{G}" stroke-width="2.2" stroke-linecap="round"/>')
    out.append(ln(28,cy,172,cy,3.6))
    w=[]
    for i in range(201):
        t=i/200; x=28+144*t; a=7*math.sin(math.pi*t)
        w.append((x,cy+22-a*math.sin(2*math.pi*5*t)))
    out.append(f'<path d="M'+" L".join(f"{x:.2f},{y:.2f}" for x,y in w)+f'" fill="none" stroke="{G}" stroke-width="3.2" stroke-linecap="round"/>')
    return out

C=[("A · Sol de Libra","El glifo de Libra ♎ es un sol sobre el horizonte. Aquí el sol irradia una onda de sonido con rayos que miden 1, 2, 3, 5, 8, 13, 21: Libra + Solar + Fibonacci.",libra_sol()),
   ("B · Rosa de Venus","Venus, tu regente, dibuja esta flor vista desde la Tierra: 13 vueltas suyas en 8 años nuestros (dos números de Fibonacci). El sol al centro.",rosa_venus()),
   ("C · Pentagrama áureo","El pentagrama de Venus, donde cada línea se corta en proporción φ, con el sol de Libra ♎ en el centro.",penta_libra()),
   ("D · Libra sonora","El glifo ♎ reinventado: el sol es una espiral áurea y la línea de abajo vibra como una cuerda de tu bajo.",libra_onda())]
def svg(body,bg=None):
    b=f'<rect width="200" height="200" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">{b}{"".join(body)}</svg>'
for k,(t,d,b) in zip("abcd",C): open(f"libra-{k}.svg","w").write(svg(b,N))
cards="".join(f'''<div class="card"><div class="lock"><div class="sym">{svg(b)}</div>
<div class="wm">AUREA <b>SOLAR</b></div><div class="tg">improvisación · bajo · modulación</div></div>
<div class="row"><div class="ig">{svg(b)}</div><div class="hz"><div class="mini">{svg(b)}</div><div class="wm s">AUREA <b>SOLAR</b></div></div><div class="one">{svg([x.replace(G,"#F2EEF7") for x in b])}</div></div>
<h2>{t}</h2><p>{d}</p></div>''' for t,d,b in C)
css=open("propuestas.html").read().split("<style>")[1].split("</style>")[0]
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body><h1>Aurea Solar · tu carta en el logo</h1>
<p class="sub">Sol en Libra ♎ (sol sobre el horizonte) · Venus regente (rosa 8:13, pentagrama φ) · proporción áurea · onda de sonido · dorado sobre noche.</p>
<div class="grid">{cards}</div></body></html>'''
open("propuestas-libra.html","w").write(html)
