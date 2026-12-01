# Exporta o S07 em camadas PNG para o parallax 2.5D no Blender (blender_parallax.py).
#   python3 exportar_camadas_s07.py <pasta_s07_com_timeline.json> <pasta_saida> [t_ini] [t_fim]
# Camadas: parede (com margem), chao (com margem), personagens (sequência com transparência), frente (vaso).
import os, sys, subprocess, re
AQUI=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','codigo')   # congelado em experimental/blender (24/11/2026)
S07, OUTD = sys.argv[1], sys.argv[2]
T0=float(sys.argv[3]) if len(sys.argv)>3 else 2.4
T1=float(sys.argv[4]) if len(sys.argv)>4 else 6.4
src=open(os.path.join(AQUI,'short07_laugh.py'),encoding='utf-8').read()
src=src[:src.index('def render(')]           # só as definições (sem render/final)
sys.argv=['short07_laugh.py',S07,'lib']
G={'__file__':os.path.join(AQUI,'short07_laugh.py'),'__name__':'s07lib'}
exec(compile(src,'short07_laugh.py','exec'),G)
W,H,K=G['W'],G['H'],G['K']
MX,MY=110,90                                 # margem pintada à volta (para a câmara se mexer sem mostrar bordas)
PW,PH=W+2*MX,H+2*MY
os.makedirs(os.path.join(OUTD,'personagens'),exist_ok=True)

def png(svg_body,path,w=PW,h=PH,vb=None):
    vb=vb or f"{-MX} {-MY} {PW} {PH}"
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb}">{G["defs"]()}{svg_body}</svg>'
    p=path[:-4]+'.svg'; open(p,'w').write(s)
    subprocess.run(['rsvg-convert','-w',str(w),'-h',str(h),p,'-o',path],check=True); os.remove(p)

# parede: o cenário aprovado até ao rodapé, com a cor da parede prolongada na margem
bg=G['room_bg'](0.0,'u',0.0)
png(f'<rect x="{-MX}" y="{-MY}" width="{PW}" height="{1160+MY}" fill="#C4E4DB"/><rect x="{-MX}" y="{-MY}" width="{PW}" height="{64+MY}" fill="#8FC7B8"/>'
    f'<rect x="{-MX}" y="1132" width="{PW}" height="28" fill="#FFFFFF"/><rect x="{-MX}" y="1160" width="{PW}" height="{H-1160+MY}" fill="#C8915C"/>'+bg, os.path.join(OUTD,'parede.png'))
# chão: transparente acima do rodapé, prolongado na margem
fl=G['floor_bg']('u')
png(f'<defs><linearGradient id="flu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C8915C"/><stop offset="1" stop-color="#A9713F"/></linearGradient></defs>'
    f'<rect x="{-MX}" y="1160" width="{PW}" height="{H-1160+MY}" fill="url(#flu)"/><path d="M{-MX},1160 H{W+MX}" stroke="{K}" stroke-width="10"/>'+fl, os.path.join(OUTD,'chao.png'))
# frente: vaso grande junto à câmara (canto inferior esquerdo, inteiro, longe das personagens)
fr=(f'<path d="M95,1600 l16,140 h112 l16,-140z" fill="#D9774A" stroke="{K}" stroke-width="10"/>'
    f'<rect x="85" y="1584" width="168" height="32" rx="10" fill="#C0653C" stroke="{K}" stroke-width="9"/>'
    +''.join(f'<path d="M169,1592 q{a*0.8},-100 {a*1.3},-190" stroke="#3E8E41" stroke-width="20" fill="none" stroke-linecap="round"/>' for a in (-50,-15,20,50))
    +''.join(f'<ellipse cx="{169+a*1.3}" cy="1404" rx="30" ry="16" fill="#4FA54F" stroke="{K}" stroke-width="6" transform="rotate({a} {169+a*1.3} 1404)"/>' for a in (-50,-15,20,50)))
png(fr,os.path.join(OUTD,'frente.png'))

# personagens: só os bonecos, efeitos e cinza (fundo transparente), sem margem (1080x1920)
G['room_bg']=lambda tt,uid,door=0.0: ''
G['floor_bg']=lambda uid: ''
G['remote']=lambda tt: ''
FPS=G['FPS']; n=0
for f in range(int(T0*FPS),int(T1*FPS)):
    world=G['scene'](f/FPS)[0]
    world=re.sub(r'<rect width="1080" height="1920" fill="url\(#vgu\)"/>','',world)
    n+=1
    png(world,os.path.join(OUTD,'personagens',f'f{n:04d}.png'),W,H,f"0 0 {W} {H}")
print("camadas prontas:",n,"fotogramas de personagens")
