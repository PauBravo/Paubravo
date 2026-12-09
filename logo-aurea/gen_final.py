import math
G="#E8B04B"; N="#0F0B1A"; W="#F2EEF7"
def rosa(cx,cy,R,sw,col,sun=True,n=3000):
    aV=0.723; k=R/(1+aV); pts=[]
    for i in range(n+1):
        t=8*i/n
        ex,ey=math.cos(2*math.pi*t),math.sin(2*math.pi*t)
        vx,vy=aV*math.cos(2*math.pi*t*13/8),aV*math.sin(2*math.pi*t*13/8)
        pts.append((cx+(vx-ex)*k,cy-(vy-ey)*k))
    d="M"+" L".join(f"{x:.2f},{y:.2f}" for x,y in pts)+" Z"
    s=f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round"/>'
    if sun: s+=f'<circle cx="{cx}" cy="{cy}" r="{R*0.115:.2f}" fill="{col}"/>'
    return s
FONT="font-family:Inter,'Helvetica Neue',Arial,sans-serif;font-weight:300"
def wm(x,y,size,col1,col2,anchor="start",ls=0.38):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="{FONT};font-size:{size}px;letter-spacing:{size*ls:.1f}px">'
            f'<tspan fill="{col1}">AUREA </tspan><tspan fill="{col2}">SOLAR</tspan></text>')
def tag(x,y,size,col,anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="{FONT.replace("300","400")};font-size:{size}px;letter-spacing:{size*0.42:.1f}px" fill="{col}">IMPROVISACIÓN · BAJO · MODULACIÓN</text>'
def svg(w,h,body,bg=None):
    b=f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{b}{body}</svg>'
files={
 # Instagram: símbolo centrado, trazo más grueso para que se lea en círculo chico
 "aurea-solar-perfil-instagram": svg(1080,1080,rosa(540,540,380,7,G),N),
 # Símbolo solo
 "aurea-solar-simbolo-dorado": svg(1000,1000,rosa(500,500,470,6,G)),
 "aurea-solar-simbolo-blanco": svg(1000,1000,rosa(500,500,470,6,W)),
 "aurea-solar-simbolo-negro": svg(1000,1000,rosa(500,500,470,6,N)),
 # Web (para el sitio, fondo transparente)
 "aurea-solar-web": svg(800,800,rosa(400,400,370,5,G)),
 # Horizontal para afiches
 "aurea-solar-horizontal-noche": svg(2400,800,rosa(400,400,300,5,G)+wm(780,420,118,W,G)+tag(784,540,37,"#A59FB3"),N),
 "aurea-solar-horizontal-transparente": svg(2400,800,rosa(400,400,300,5,G)+wm(780,420,118,W,G)+tag(784,540,37,"#A59FB3")),
 # Vertical para afiches y portadas
 "aurea-solar-vertical-noche": svg(1600,2000,rosa(800,760,560,6,G)+wm(800+30,1580,128,W,G,"middle")+tag(800+25,1720,40,"#A59FB3","middle"),N),
 # Un color para merch (poleras, stickers)
 "aurea-solar-merch-blanco": svg(1600,2000,rosa(800,760,560,8,W)+wm(830,1580,128,W,W,"middle")+tag(825,1720,40,W,"middle")),
 "aurea-solar-merch-dorado": svg(1600,2000,rosa(800,760,560,8,G)+wm(830,1580,128,G,G,"middle")+tag(825,1720,40,G,"middle")),
}
for n,s in files.items(): open(f"final/{n}.svg","w").write(s)
print(len(files))
