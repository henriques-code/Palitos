# Palitoons — PILOTO Blender (Grease Pencil v3 + rig de recortes com pivôs), 5 s.
# Gus sentado no exame: barriga a inchar, timer 0:00, antecipação, salto "I DID IT!", aterragem + PFFRRRT.
# Corre com o módulo bpy 5.3 (ou blender --background --python). Precisa de um ecrã (xvfb-run) para o EEVEE.
#   xvfb-run -a python3 blender_piloto_gus.py <bg.png> <pasta_saida> [frame_ini frame_fim]
import bpy, math, sys, os, random
from mathutils import Vector

BG=sys.argv[1]; OUT=sys.argv[2]
FA=int(sys.argv[3]) if len(sys.argv)>3 else 1
FB=int(sys.argv[4]) if len(sys.argv)>4 else 60
FPS=12; NF=60                     # 5 s animados "em twos" (12 imagens por segundo)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.fps=FPS; sc.frame_start=1; sc.frame_end=NF
sc.render.engine="BLENDER_EEVEE"
sc.render.resolution_x=1080; sc.render.resolution_y=1920; sc.render.film_transparent=False
sc.view_settings.view_transform="Standard"; sc.view_settings.look="None"
sc.render.image_settings.file_format="PNG"
try: sc.eevee.taa_render_samples=16
except Exception: pass

def hx(c):
    c=c.lstrip('#'); r,g,b=(int(c[i:i+2],16)/255 for i in (0,2,4))
    f=lambda u: u/12.92 if u<=0.04045 else ((u+0.055)/1.055)**2.4
    return (f(r),f(g),f(b),1.0)
K="#1E1A18"
def P(x,y): return (x/100.0, 19.2-y/100.0)        # px (SVG, y para baixo) -> unidades Blender (z para cima)

# ---------------------------------------------------------------- câmara ortográfica 9:16
cam=bpy.data.objects.new("Cam",bpy.data.cameras.new("Cam")); sc.collection.objects.link(cam)
cam.data.type='ORTHO'; cam.data.ortho_scale=19.2
cam.location=(5.4,-60,9.6); cam.rotation_euler=(math.radians(90),0,0); sc.camera=cam
cam.data.clip_end=200

# ---------------------------------------------------------------- fundo (cenário inteiro, pintado)
img=bpy.data.images.load(BG)
bpy.ops.mesh.primitive_plane_add(size=1,location=(5.4,20,9.6),rotation=(math.radians(90),0,0))
bgp=bpy.context.object; bgp.name="Fundo"; bgp.scale=(10.8,19.2,1)
m=bpy.data.materials.new("Fundo"); m.use_nodes=True; nt=m.node_tree
for n in list(nt.nodes):
    if n.type!='OUTPUT_MATERIAL': nt.nodes.remove(n)
tex=nt.nodes.new("ShaderNodeTexImage"); tex.image=img; tex.interpolation='Cubic'
em=nt.nodes.new("ShaderNodeEmission"); nt.links.new(tex.outputs[0],em.inputs[0])
nt.links.new(em.outputs[0],nt.nodes["Material Output"].inputs[0]); bgp.data.materials.append(m)
w=bpy.data.worlds.new("W"); w.color=(0,0,0); sc.world=w

# ---------------------------------------------------------------- desenho vetorial 2D (curvas preenchidas + contorno com espessura variável)
# Nota: no Blender 5.3 os materiais Grease Pencil passaram a nós de shader; para controlo total de cor usamos
# curvas 2D (preenchimento) + curvas com bevel (traço), com material de emissão = cor exata, sem luz.
MATS={}
def emat(col):
    if col in MATS: return MATS[col]
    m=bpy.data.materials.new("c"+col); m.use_nodes=True; nt=m.node_tree
    for n in list(nt.nodes):
        if n.type!='OUTPUT_MATERIAL': nt.nodes.remove(n)
    e=nt.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value=hx(col); nt.links.new(e.outputs[0],nt.nodes["Material Output"].inputs[0])
    MATS[col]=m; return m
RND=random.Random(3)
LAYER={}
def part(name,parent=None,loc=(0,0),depth=0.0):
    """Pivô (empty) — articulação do rig. loc em unidades relativas ao pai."""
    e=bpy.data.objects.new(name,None); sc.collection.objects.link(e); e.empty_display_size=0.2
    if parent: e.parent=parent
    e.location=(loc[0],depth,loc[1]); return e
def gpobj(name,parent,depth=0.0):
    """Contentor de desenho: plano XY local virado para a câmara (z local = para a frente)."""
    e=bpy.data.objects.new(name,None); sc.collection.objects.link(e); e.parent=parent
    e.location=(0,depth,0); e.rotation_euler=(math.radians(90),0,0); LAYER[e.name]=0.0; return e
def _curve(o,pts,col,cyclic,fill,r,radii=None):
    cu=bpy.data.curves.new(o.name+"c",'CURVE'); cu.dimensions='2D'; cu.resolution_u=1
    sp=cu.splines.new('POLY'); sp.points.add(len(pts)-1); sp.use_cyclic_u=cyclic
    for i,(x,z) in enumerate(pts):
        sp.points[i].co=(x,z,0,1)
        if radii: sp.points[i].radius=radii[i]
    if fill: cu.fill_mode='BOTH'
    else: cu.fill_mode='NONE'; cu.bevel_depth=r; cu.bevel_resolution=3; cu.use_fill_caps=True
    ob=bpy.data.objects.new(o.name+"_s",cu); sc.collection.objects.link(ob); ob.parent=o
    LAYER[o.name]+=0.002; ob.location=(0,0,LAYER[o.name])
    ob.data.materials.append(emat(col)); return ob
def stroke(o,pts,col,r=0.035,cyclic=False,taper=True,wobble=0.18):
    N=len(pts); rad=[]
    for i in range(N):
        t=i/max(1,N-1); tp=1.0 if (cyclic or not taper) else min(1,0.35+2.2*min(t,1-t))
        rad.append(tp*(1+wobble*math.sin(i*0.9+RND.random())))
    return _curve(o,pts,col,cyclic,False,r,rad)
def ell(cx,cz,rx,rz,n=56,a0=0,a1=2*math.pi):
    full=a1-a0>=6.28
    return [(cx+rx*math.cos(a0+(a1-a0)*i/n),cz+rz*math.sin(a0+(a1-a0)*i/n)) for i in range(n if full else n+1)]
def shape(o,pts,fill,line=K,r=0.035,closed=True):
    _curve(o,pts,fill,True,True,0)
    if line: stroke(o,pts,line,r=r,cyclic=True,taper=False,wobble=0.12)
def line(o,pts,col=K,r=0.035,taper=True): stroke(o,pts,col,r=r,taper=taper)
def tube(o,pts,col,w):   # membro: contorno + cor
    stroke(o,pts,K,w/2+0.035,taper=False,wobble=0); stroke(o,pts,col,w/2,taper=False,wobble=0)

# ---------------------------------------------------------------- personagem: GASSY GUS (cores da Bíblia v1)
BASE,SHADE,CHEEK="#E4D79A","#C2B66E","#9FBF5A"
SHIRT,SHIRT_SH,PANTS,WOOD,WOODSH="#7E8B4A","#61703A","#5A4A3A","#F2C98E","#D9A15F"
GX=545; FLOORY=1570
fx,fz=P(GX,FLOORY)
root=part("Gus_root",None,(fx,fz))                  # pivô nos pés (squash & stretch)
hips=part("Gus_hips",root,(0,0.84))                 # anca (sentado)
torso=part("Gus_torso",hips,(0,0))
# tronco (camisa) + sombra
t=gpobj("Gus_tronco",torso,0.0)
body=[(-0.84,0.0),(-0.74,1.12),(0,1.27),(0.74,1.12),(0.84,0.0),(0.4,-0.14),(-0.4,-0.14)]
shape(t,[(x,z) for x,z in ell(0,0.55,0.82,0.72,40)],SHIRT)
shape(t,[(x,z) for x,z in ell(-0.42,0.5,0.28,0.55,30)],SHIRT_SH,line=None)
belly=part("Gus_barriga_piv",torso,(0,0.42),-0.03)
b=gpobj("Gus_barriga",belly,0.0)
shape(b,ell(0,0,0.78,0.66,48),SHIRT,r=0.05)
line(b,[(-0.5,0.28),(-0.3,0.45),(0.05,0.5)],"#FFFFFF",0.05)
shape(b,ell(0,-0.12,0.08,0.08,16),"#E8D3A8",r=0.02)
seams=gpobj("Gus_costuras",belly,-0.01)
for s_ in (-1,1):
    for j in range(3): line(seams,[(s_*0.8,0.12-j*0.17),(s_*1.02,0.05-j*0.12)],K,0.03)
# pescoço de palito (madeira) + cabeça
neck=part("Gus_pescoco",torso,(0,1.12))
nk=gpobj("Gus_pau",neck,0.02)
shape(nk,[(-0.16,-0.05),(0.16,-0.05),(0.16,0.85),(-0.16,0.85)],WOOD,r=0.04)
line(nk,[(-0.05,0.05),(-0.06,0.75)],WOODSH,0.025); line(nk,[(0.06,0.2),(0.05,0.55)],WOODSH,0.018)
head=part("Gus_cabeca",neck,(0,1.85),-0.04)
hd=gpobj("Gus_cabeca_gp",head,0.0)
shape(hd,ell(0,0,1.38,1.24,72),BASE,r=0.05)
shape(hd,ell(0,0,1.38,1.24,40,math.radians(200),math.radians(340)) + [(0.9,-0.55),(-0.9,-0.55)],SHADE,line=None)
shape(hd,ell(0,0.05,1.25,1.08,50),BASE,line=None)                     # tapa a sombra por cima (sombra só na base)
shape(hd,ell(-0.5,0.72,0.42,0.18,24),"#F7F0C8",line=None)              # brilho
for s_ in (-1,1): shape(hd,ell(s_*0.95,-0.48,0.26,0.19,24),CHEEK,r=0.03)
# olhos (pivôs para "olhos a saltar")
EYES=[]
for s_ in (-1,1):
    ep=part(f"Gus_olho{s_}",head,(s_*0.5,0.12),-0.02)
    e=gpobj(f"Gus_olho_gp{s_}",ep,0.0); shape(e,ell(0,0,0.36,0.4,40),"#FFFFFF",r=0.045)
    pp=part(f"Gus_pupila{s_}",ep,(0,0),-0.01); pu=gpobj(f"Gus_pupila_gp{s_}",pp,0.0)
    shape(pu,ell(0,0,0.14,0.16,24),K,r=0.01); shape(pu,ell(-0.05,0.06,0.045,0.045,12),"#FFFFFF",line=None)
    lid=part(f"Gus_palpebra{s_}",ep,(0,0.41),-0.02); ld=gpobj(f"Gus_palpebra_gp{s_}",lid,0.0)
    arc=ell(0,0,0.40,0.82,30,math.pi,2*math.pi)
    shape(ld,arc,BASE,line=None); line(ld,arc,K,0.04,False)
    br=part(f"Gus_sobrancelha{s_}",head,(s_*0.52,0.72),-0.06); bg_=gpobj(f"Gus_sobr_gp{s_}",br,0.0)
    line(bg_,[(-0.26,0),(0,0.06),(0.26,0)],K,0.075)
    EYES.append((ep,pp,lid,br))
# bocas (trocam por visibilidade = "substituição", como nos estúdios)
mouthp=part("Gus_boca",head,(0,-0.55),-0.03)
MOUTHS={}
def mouth(name,draw):
    o=gpobj("boca_"+name,mouthp,0.0); draw(o); MOUTHS[name]=o
mouth("wavy",lambda o: line(o,[(-0.36,0),(-0.18,0.07),(0,-0.04),(0.18,0.07),(0.36,0)],K,0.05))
mouth("flat",lambda o: line(o,[(-0.3,0),(0.3,0)],K,0.05))
mouth("o",lambda o: (shape(o,ell(0,-0.02,0.16,0.2,24),"#3A1A16",r=0.04),shape(o,ell(0,-0.12,0.09,0.05,12),"#E0566A",line=None)))
mouth("open",lambda o: (shape(o,[(-0.42,0.08),(0.42,0.08)]+ell(0,0.08,0.42,0.46,30,math.pi,2*math.pi)[1:-1],"#3A1A16",r=0.045),
                        shape(o,[(-0.34,0.06),(0.34,0.06),(0.3,-0.04),(-0.3,-0.04)],"#FFFFFF",line=None),
                        shape(o,ell(0,-0.26,0.2,0.1,16),"#E0566A",line=None)))
mouth("smile",lambda o: (shape(o,[(-0.42,0.06),(0.42,0.06)]+ell(0,0.06,0.42,0.36,30,math.pi,2*math.pi)[1:-1],"#3A1A16",r=0.045),
                         shape(o,ell(0,-0.18,0.2,0.1,16),"#E0566A",line=None)))
mouth("grimace",lambda o: (shape(o,[(-0.4,0.12),(0.4,0.12),(0.4,-0.12),(-0.4,-0.12)],"#FFFFFF",r=0.045),line(o,[(-0.4,0),(0.4,0)],K,0.025,False),
                           *[line(o,[(x,0.12),(x,-0.12)],K,0.02,False) for x in (-0.2,0,0.2)]))
blush=gpobj("Gus_corar",head,-0.05)
for s_ in (-1,1): shape(blush,ell(s_*0.86,-0.3,0.3,0.12,20),"#FF6F7D",line=None)
sweat=[]
for s_ in (-1,1):
    sp=part(f"Gus_suor{s_}",head,(s_*1.25,0.55),-0.06); so=gpobj(f"Gus_suor_gp{s_}",sp,0.0)
    shape(so,[(0,0.34)]+ell(0,0,0.16,0.17,24,math.radians(-15),math.radians(195)),"#9FD8FF",r=0.03); shape(so,ell(-0.05,0.02,0.04,0.06,10),"#FFFFFF",line=None)
    sweat.append(sp)
# braços (ombro -> cotovelo -> mão com dedos)
def hand(o,s_):
    shape(o,ell(0,0,0.17,0.15,24),WOOD,r=0.035)
    for j,a in enumerate((-35,0,35)):
        ax=math.radians(a); line(o,[(0.12*math.sin(ax),-0.1*math.cos(ax)),(0.24*math.sin(ax),-0.22*math.cos(ax))],K,0.032)
    shape(o,ell(-s_*0.15,0.05,0.07,0.09,14),WOOD,r=0.03)
ARM={}
for s_ in (-1,1):
    sh=part(f"Gus_ombro{s_}",torso,(s_*0.7,1.0),-0.05)
    up=gpobj(f"Gus_braco{s_}",sh,0.0); tube(up,[(0,0),(0,-0.52)],SHIRT,0.24)
    el=part(f"Gus_cotovelo{s_}",sh,(0,-0.52),-0.005)
    fo=gpobj(f"Gus_antebraco{s_}",el,0.0); tube(fo,[(0,0),(0,-0.5)],SHIRT,0.22)
    hp=part(f"Gus_mao{s_}",el,(0,-0.58),-0.01); hn=gpobj(f"Gus_mao_gp{s_}",hp,0.0); hand(hn,s_)
    ARM[s_]=(sh,el,hp)
# pernas (anca -> coxa -> canela -> sapato)
LEG={}
for s_ in (-1,1):
    th=part(f"Gus_coxa{s_}",hips,(s_*0.3,-0.05),0.02)
    tg=gpobj(f"Gus_coxa_gp{s_}",th,0.0); tube(tg,[(0,0),(0,-0.42)],PANTS,0.26)
    kn=part(f"Gus_joelho{s_}",hips,(s_*0.3,-0.47),0.015)
    sg=gpobj(f"Gus_canela_gp{s_}",kn,0.0); tube(sg,[(0,0),(0,-0.42)],PANTS,0.24)
    ft=part(f"Gus_pe{s_}",kn,(0,-0.46),-0.01); fg=gpobj(f"Gus_pe_gp{s_}",ft,0.0)
    shape(fg,ell(s_*0.1,0,0.3,0.14,24),"#2A2A2A",r=0.035); line(fg,[(s_*-0.05,0.05),(s_*0.18,0.08)],"#5A5A5A",0.02)
    LEG[s_]=(th,kn,ft)

# ---------------------------------------------------------------- cadeira (carteira de braço), atrás e à frente do Gus
chair=part("Cadeira",None,(fx,fz))
cb=gpobj("Cadeira_costas",chair,0.4)
for s_ in (-1,1): line(cb,[(s_*0.7,0.95),(s_*0.7,1.75)],"#55524B",0.06,False)
shape(cb,[(-0.86,1.7)]+ell(0,2.2,0.86,0.55,24,math.pi,0)[::-1][:0]+[(0.86,1.7),(0.86,2.55),(0.7,2.72),(-0.7,2.72),(-0.86,2.55)],"#3F6FB5",r=0.045)
line(cb,[(-0.7,2.6),(0.6,2.6)],"#6F98D6",0.05)
for s_ in (-1,1): line(cb,[(s_*0.76,0.86),(s_*0.84,0.0)],"#55524B",0.07,False); line(cb,[(s_*0.76,0.86),(s_*0.84,0.0)],"#8C8A82",0.03,False)
cs=gpobj("Cadeira_assento",chair,0.1)
shape(cs,[(-1.05,0.8),(1.05,0.8),(1.05,1.0),(-1.05,1.0)],"#4A80CC",r=0.045)
tb=gpobj("Cadeira_tampo",chair,-0.3)
shape(tb,[(-2.17,1.15),(-0.76,1.15),(-0.76,1.38),(-2.17,1.38)],"#C9763A",r=0.045)
line(tb,[(-1.45,1.15),(-0.9,0.82)],"#55524B",0.06,False)
paper=gpobj("Teste",chair,-0.31)
shape(paper,[(-2.0,1.37),(-0.95,1.37),(-0.98,1.47),(-2.02,1.47)],"#FFFFFF",r=0.025)
line(paper,[(-1.7,1.52),(-1.35,1.44)],"#F4C430",0.05)
sh_=gpobj("Sombra",chair,0.5); shape(sh_,ell(0,0.02,1.3,0.16,30),"#00000000" if False else "#8A5A35",line=None)

# ---------------------------------------------------------------- timer da parede (texto 3D plano)
def text(name,body,size,col,loc,font=None,align='CENTER',depth=0.0):
    cu=bpy.data.curves.new(name,'FONT'); cu.body=body; cu.size=size; cu.align_x=align; cu.align_y='CENTER'
    if font: cu.font=bpy.data.fonts.load(font)
    o=bpy.data.objects.new(name,cu); sc.collection.objects.link(o); o.location=(loc[0],depth,loc[1]); o.rotation_euler=(math.radians(90),0,0)
    m=bpy.data.materials.new(name+"m"); m.use_nodes=True; nt=m.node_tree
    for n in list(nt.nodes):
        if n.type!='OUTPUT_MATERIAL': nt.nodes.remove(n)
    e=nt.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value=hx(col) if isinstance(col,str) else col; nt.links.new(e.outputs[0],nt.nodes["Material Output"].inputs[0])
    o.data.materials.append(m); return o,e
tp=part("Timer",None,P(540,880),15)
tbx=gpobj("Timer_caixa",tp,0.0)
shape(tbx,[(-1.5,-0.7),(1.5,-0.7),(1.5,0.7),(-1.5,0.7)],"#151515",r=0.06)
line(tbx,[(-0.3,0.7),(0,0.96),(0.3,0.7)],K,0.035)
MONO="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
TT={}
for i,s_ in enumerate(("0:03","0:02","0:01","0:00")):
    o,e=text("T"+s_,s_,0.95,"#FF3B30" if s_!="0:00" else "#4CD964",(P(540,880)[0],P(540,880)[1]-0.05),MONO,depth=14.9)
    TT[s_]=o

# ---------------------------------------------------------------- efeitos: nuvem verde + estrela "PFFRRRT!"
gas=part("Gas",None,(fx,fz+0.9),-2.0)
gg=gpobj("Gas_gp",gas,0.0)
PUFF=((-0.8,0.1,0.62),(0,0.36,0.8),(0.86,0.06,0.64),(0.36,-0.4,0.54),(-0.36,-0.36,0.5))
for dx,dz,r in PUFF: shape(gg,ell(dx,dz,r+0.06,r*0.92+0.06,30),"#6E8C2E",line=None)
for dx,dz,r in PUFF: shape(gg,ell(dx,dz,r,r*0.92,30),"#C6E27E",line=None)
for dx,dz,r in PUFF[:3]: shape(gg,ell(dx-r*0.3,dz+r*0.35,r*0.28,r*0.14,16),"#E2F2B0",line=None)
for j in range(3): line(gg,[(-0.5+j*0.5,1.1),(-0.38+j*0.5,1.4),(-0.5+j*0.5,1.7)],"#6E8C2E",0.05)
star=part("Estrela",None,P(760,1280),-3.0)
sg_=gpobj("Estrela_gp",star,0.0)
pts=[((2.0 if j%2==0 else 1.4)*math.cos(j*math.pi/9),(1.18 if j%2==0 else 0.84)*math.sin(j*math.pi/9)) for j in range(18)]
shape(sg_,pts,"#FFE04A",r=0.06)
ARCH="/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf"
st_txt,_=text("PFF","PFFRRRT!",0.62,"#3E7A1E",(0,0),ARCH,depth=-0.05); st_txt.parent=star; st_txt.location=(0,-0.05,-0.05)
st_txt.rotation_euler=(math.radians(90),0,0)
# linhas de velocidade
speed=part("Velocidade",root,(0,-0.1),0.3); spg=gpobj("Velocidade_gp",speed,0.0)
for dx in (-0.9,-0.45,0.45,0.9): line(spg,[(dx,0),(dx,-1.6)],"#FFFFFF",0.05,True)

# =============================================================================== ANIMAÇÃO
def key(o,path,frame,val,interp='BEZIER',easing='AUTO',idx=None):
    if idx is None:
        setattr(o,path,val); o.keyframe_insert(path,frame=frame)
    else:
        v=list(getattr(o,path)); v[idx]=val; setattr(o,path,v); o.keyframe_insert(path,index=idx,frame=frame)
def finish_interp():
    for o in bpy.data.objects:
        ad=o.animation_data
        if not ad or not ad.action: continue
        act=ad.action
        curves=[]
        try: curves=list(act.fcurves)
        except Exception:
            for layer in act.layers:
                for strip in layer.strips:
                    for cb_ in strip.channelbags: curves+=list(cb_.fcurves)
        for fc in curves:
            const=fc.data_path=="hide_render"
            for kp in fc.keyframe_points:
                kp.interpolation='CONSTANT' if const else 'BEZIER'
                kp.handle_left_type=kp.handle_right_type='AUTO_CLAMPED'
F=lambda s: 1+round(s*FPS)            # segundos -> frame
def rot(o,s,deg,interp=None): key(o,"rotation_euler",F(s),math.radians(deg),idx=1)   # rotação no plano do ecrã (eixo Y)
def loc(o,s,x=None,z=None):
    if x is not None: key(o,"location",F(s),x,idx=0)
    if z is not None: key(o,"location",F(s),z,idx=2)
def scl(o,s,sx,sz): key(o,"scale",F(s),sx,idx=0); key(o,"scale",F(s),sz,idx=2)
def vis(o,s,on):
    for x in [o]+list(o.children_recursive):
        x.hide_render=not on; x.keyframe_insert("hide_render",frame=F(s))
def show_only(group,name,s):
    for n,o in group.items(): vis(o,s,n==name)

# --- tempos (s)
T_DING=1.5; T_ANT=1.75; T_UP=2.0; T_APEX=2.4; T_LAND=2.85; T_TOOT=2.9
# barriga: incha até ao timer, treme; depois da bufa esvazia com overshoot
for s,k_ in ((0,0.78),(0.5,0.86),(1.0,0.95),(1.5,1.05),(T_ANT,1.08),(T_LAND,1.08),(T_TOOT,1.12),(3.1,0.7),(3.3,0.82),(3.5,0.76),(5.0,0.78)):
    scl(belly,s,k_*(1.0 if s<T_TOOT else 1.0),k_)
for s_,o in ((1,seams),):
    vis(o,0,True); vis(o,T_TOOT+0.15,False)
# tremer (antes do ding)
for i in range(0,18):
    s=i*1.5/18; rot(torso,s,(-2.5 if i%2 else 2.5)*(0.4+0.6*s/1.5))
rot(torso,1.5,0)
# respiração / cabeça
for s,a in ((0,0),(0.6,-4),(1.2,3),(1.5,0),(T_ANT,6),(T_UP,-4),(T_APEX,0),(T_LAND,8),(3.2,-6),(3.6,4),(4.2,3),(5,3)): rot(head,s,a)
# olhos: a olhar para os lados (nervoso) -> SALTAM no ding -> envergonhados no fim
for s_,(ep,pp,lid,br) in zip((-1,1),EYES):
    for s,dx in ((0,0),(0.4,-0.12),(0.8,0.12),(1.2,-0.1),(1.5,0)): loc(pp,s,x=dx)
    loc(pp,3.3,x=0.0); loc(pp,3.6,x=s_*0+0.14); loc(pp,5.0,x=0.14)
    for s,k_ in ((0,1.0),(1.5,1.0),(1.6,1.45),(1.72,1.25),(1.85,1.32),(T_UP,1.1),(T_LAND,1.0),(T_TOOT,1.5),(3.1,1.2),(3.3,1.0)): scl(ep,s,k_,k_)
    # pálpebras: esforço (meio fechadas) -> abertas no ding -> envergonhadas
    for s,k_ in ((0,0.38),(1.45,0.38),(1.55,0.0),(T_LAND,0.0),(3.3,0.0),(3.5,0.42),(5,0.42)): scl(lid,s,1,k_)
    for s,a in ((0,s_*-14),(1.5,s_*-14),(1.6,s_*12),(T_UP,s_*6),(3.3,s_*-8),(5,s_*-8)): rot(br,s,a)
    for s,z in ((0,0.72),(1.55,0.88),(T_UP,0.8),(3.3,0.74)): loc(br,s,z=z)
    # pestanejar (fecha a pálpebra por 1 imagem)
    for s,k0 in ((0.9,0.38),(4.3,0.42)): scl(lid,s-0.09,1,k0); scl(lid,s,1,1.0); scl(lid,s+0.09,1,k0)
# bocas
show_only(MOUTHS,"wavy",0); show_only(MOUTHS,"o",1.55); show_only(MOUTHS,"grimace",T_ANT)
LS=[(2.0,"open"),(2.17,"smile"),(2.3,"open"),(2.5,"o"),(2.62,"open"),(2.78,"smile")]
for s,nm in LS: show_only(MOUTHS,nm,s)
show_only(MOUTHS,"o",T_TOOT); show_only(MOUTHS,"wavy",3.25)
vis(blush,0,False); vis(blush,3.2,True)
for sp in sweat:
    for s,(z,sc_) in ((0,(0.55,1)),(0.7,(0.2,1)),(0.71,(0.6,1)),(1.4,(0.25,1)),(1.5,(0.6,0))): loc(sp,s,z=z); scl(sp,s,sc_,sc_)
    scl(sp,3.3,0,0); scl(sp,3.5,1,1); loc(sp,3.5,z=0.6); loc(sp,4.6,z=0.1)
# braços: a agarrar a barriga -> soltam no ding -> antecipação (para trás) -> punhos no ar -> caem -> mãos na cara
for s_,(sh,el,hp) in ARM.items():
    def A(s,a_up,a_el): rot(sh,s,-s_*a_up); rot(el,s,s_*a_el)
    A(0,22,95); A(0.75,26,100); A(1.5,22,95); A(1.62,40,40); A(T_ANT,-25,30); A(T_UP,160,-10); A(T_APEX,170,-25)
    A(T_LAND-0.1,120,10); A(T_TOOT,60,20); A(3.25,30,120); A(3.6,24,135); A(5,24,135)
# pernas: sentado (coxas encurtadas) -> esticam no salto
for s_,(th,kn,ft) in LEG.items():
    for s,k_,a in ((0,0.32,12),(T_ANT,0.28,20),(T_UP,1.0,2),(T_APEX,0.9,8),(T_LAND,0.32,12),(5,0.32,12)):
        scl(th,s,1,k_); th_a=-s_*a; rot(th,s,th_a)
        L_=0.42*k_; r_=math.radians(th_a)
        loc(kn,s,x=s_*0.3+(-L_*math.sin(r_)),z=-0.05-L_*math.cos(r_))
    for s,a in ((0,-s_*8),(T_UP,0),(T_APEX,-s_*18),(T_LAND,-s_*8)): rot(kn,s,a)
# corpo inteiro: antecipação (agacha) -> salto -> aterragem com squash -> PFFRRRT (squash extra) -> assenta
base_z=fz
for s,(z,sx,sz) in ((0,(0,1,1)),(1.5,(0,1,1)),(T_ANT,(-0.12,1.1,0.86)),(T_UP,(1.1,0.9,1.14)),(T_APEX,(2.3,0.98,1.02)),
                    (T_LAND-0.08,(0.6,0.92,1.1)),(T_LAND,(0,1.16,0.82)),(T_TOOT,(0.05,1.06,0.9)),(3.15,(0,0.97,1.04)),(3.35,(0,1.01,0.99)),(3.5,(0,1,1))):
    loc(root,s,z=base_z+z); scl(root,s,sx,sz)
# timer na parede (substituição de números)
show_only(TT,"0:03",0); show_only(TT,"0:02",0.5); show_only(TT,"0:01",1.0); show_only(TT,"0:00",T_DING)
for s,k_ in ((0,1),(0.45,1),(0.5,1.12),(0.62,1),(0.95,1),(1.0,1.12),(1.12,1),(1.45,1),(T_DING,1.2),(1.65,1)): scl(tp,s,k_,k_)
# nuvem + estrela
scl(gas,0,0,0); scl(gas,T_TOOT,0.1,0.1); scl(gas,T_TOOT+0.15,1.1,1.0); scl(gas,3.4,1.25,1.15); scl(gas,5,1.5,1.35)
loc(gas,T_TOOT,x=fx,z=fz+0.9); loc(gas,5,x=fx-1.6,z=fz+1.8)
scl(star,0,0,0); scl(star,T_TOOT-0.01,0,0); scl(star,T_TOOT+0.1,1.15,1.15); scl(star,3.1,0.95,0.95); scl(star,3.9,1.0,1.0); scl(star,4.1,0,0)
for s,a in ((T_TOOT,-14),(3.1,-6),(4.1,-6)): rot(star,s,a)
scl(speed,0,1,0); scl(speed,T_ANT,1,0); scl(speed,T_UP,1,1); scl(speed,T_APEX,1,0)
# câmara: zoom pequeno (máx. 4%) e tremer na aterragem — sempre dentro do cenário
def camk(s,scale,dx=0,dz=0): key(cam.data,"ortho_scale",F(s),19.2/scale); loc(cam,s,x=5.4+dx,z=9.6+dz)
camk(0,1.0); camk(1.5,1.03,0,-0.3); camk(T_UP,1.0); camk(T_LAND,1.02,0,-0.2)
for i,s in enumerate((2.9,2.95,3.0,3.05,3.1)): camk(s,1.03,(0.08 if i%2 else -0.08),-0.25+(0.06 if i%2 else -0.06))
camk(3.2,1.03,0,-0.25); camk(5.0,1.04,-0.1,-0.3)
finish_interp()

os.makedirs(OUT,exist_ok=True)
for f in range(FA,FB+1):
    sc.frame_set(f); sc.render.filepath=os.path.join(OUT,f"p{f:03d}.png"); bpy.ops.render.render(write_still=True)
print("DONE",FA,FB)
