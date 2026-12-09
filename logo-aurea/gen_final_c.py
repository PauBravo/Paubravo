import os
from gen_final import wm, tag, svg, G, N, W
from gen_tri import opcionC as solC
os.makedirs("final-c",exist_ok=True)
files={
 # Instagram: símbolo centrado, trazo más grueso para que se lea en círculo chico
 "aurea-solar-perfil-instagram": svg(1080,1080,solC(540,540,380,7,G),N),
 # Símbolo solo
 "aurea-solar-simbolo-dorado": svg(1000,1000,solC(500,500,470,6,G)),
 "aurea-solar-simbolo-blanco": svg(1000,1000,solC(500,500,470,6,W)),
 "aurea-solar-simbolo-negro": svg(1000,1000,solC(500,500,470,6,N)),
 # Web (para el sitio, fondo transparente)
 "aurea-solar-web": svg(800,800,solC(400,400,370,5,G)),
 # Horizontal para afiches
 "aurea-solar-horizontal-noche": svg(2400,800,solC(400,400,300,5,G)+wm(780,420,118,W,G)+tag(784,540,37,"#A59FB3"),N),
 "aurea-solar-horizontal-transparente": svg(2400,800,solC(400,400,300,5,G)+wm(780,420,118,W,G)+tag(784,540,37,"#A59FB3")),
 # Vertical para afiches y portadas
 "aurea-solar-vertical-noche": svg(1600,2000,solC(800,760,560,6,G)+wm(800+30,1580,128,W,G,"middle")+tag(800+25,1720,40,"#A59FB3","middle"),N),
 # Un color para merch (poleras, stickers)
 "aurea-solar-merch-blanco": svg(1600,2000,solC(800,760,560,8,W)+wm(830,1580,128,W,W,"middle")+tag(825,1720,40,W,"middle")),
 "aurea-solar-merch-dorado": svg(1600,2000,solC(800,760,560,8,G)+wm(830,1580,128,G,G,"middle")+tag(825,1720,40,G,"middle")),
}
for n,s in files.items(): open(f"final-c/{n}.svg","w").write(s)
print(len(files))
