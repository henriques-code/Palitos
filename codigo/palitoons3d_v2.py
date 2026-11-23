# Palitoons 3D v2 — corpos orgânicos, mãos novas, sistema de expressões (olhos, sobrancelhas, bocas/visemas)
# e ESQUELETO completo (armature do Blender com IK nos braços e pernas) para andar, sentar e reagir.
# Usa as primitivas e materiais de palitoons3d.py (v1).
# Uso: xvfb-run -a python3 palitoons3d_v2.py <modo> <personagem> <saida> [extra]
#   modos: card | expr | poses | walk | mouths | blend
import bpy, math, sys, os, json
from mathutils import Vector, Quaternion, Matrix
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import palitoons3d as P
from palitoons3d import hx, toon, flat, outline_mat, sphere, cyl, limb, rbox, torus, curve, surf, eye, brow, flame, K, WOOD, WOODSH

# ------------------------------------------------------------------ etiqueta de osso para cada peça criada
CB=["root"]
def _link_bone(o,parent=None):
    o.parent=parent or P.ROOT[0]
    if parent is None: o["bone"]=CB[0]
    return o
P._link=_link_bone
class bone:
    def __init__(s,n): s.n=n
    def __enter__(s): s.prev=CB[0]; CB[0]=s.n
    def __exit__(s,*a): CB[0]=s.prev

# ------------------------------------------------------------------ peças novas
def organic_torso(name,hip_z,sh_z,w,d,col,shoulder=1.1,waist=0.92,lean=0.0,outline=0.022):
    """Tronco orgânico: cubo de 8 vértices moldado (ombros largos, cintura) + subdivisão = forma suave, sem ar de caixa."""
    h=sh_z-hip_z
    bpy.ops.mesh.primitive_cube_add(location=(lean,0,(hip_z+sh_z)/2)); o=bpy.context.object; o.name=name
    for v in o.data.vertices:
        top=v.co.z>0
        v.co.x*=w*1.16*(shoulder if top else waist); v.co.y*=d*1.25; v.co.z*=h/2*1.18
        if top: v.co.y*=0.92
    sub=o.modifiers.new("suave","SUBSURF"); sub.levels=3; sub.render_levels=3
    return P._link(P._finish(o,col,outline))
def belly_ball(name,c,size,col):
    return sphere(name,c,size,col,0.022)

def hand_v2(name,wrist,d,skin,side,kind="open",s=1.0):
    """Mão cartoon: palma almofadada + 3 dedos com 2 falanges curvadas + polegar oposto. kind: open | fist | point | wave"""
    W=Vector(wrist); d=Vector(d).normalized()
    out=Vector((side,0,0)); fwd=d.cross(out)
    if fwd.length<0.2: fwd=Vector((0,-1,0))
    fwd.normalize(); out=fwd.cross(d).normalized()*(1 if side>0 else -1)
    palm=W+d*0.07*s
    sphere(name+"_palma",palm,(0.07*s,0.07*s,0.07*s),skin,0.012)
    m=Matrix((out*(0.072*s),fwd*(0.05*s),d*(0.085*s))).transposed()   # palma achatada orientada
    o=bpy.context.object; o.scale=(1,1,1); o.matrix_world=Matrix.Translation(palm)@m.to_4x4()
    if kind=="fist":
        for k in (-1,0,1): sphere(name+f"_noz{k}",palm+d*0.06*s+fwd*0.035*s+out*k*0.035*s,(0.03*s,)*3,skin,0.008)
        P.limb(name+"_pol",palm+out*0.05*s*(-1)+fwd*0.03*s,palm+fwd*0.06*s+d*0.03*s,0.022*s,skin,0.008)
        return
    for k in (-1,0,1):
        base=palm+d*0.07*s+out*k*0.04*s
        straight=(kind in("open","wave")) or (kind=="point" and k==0)
        curl=0.0 if straight else 1.0
        spread=out*k*(0.012 if kind=="wave" else 0.006)*s
        mid=base+(d*0.055+spread)*s*(1-0.4*curl)+fwd*0.03*s*curl
        tip=mid+(d*0.045*(1-curl)+fwd*0.045*curl-d*0.02*curl)*s+spread
        P.limb(name+f"_d{k}a",base,mid,0.022*s,skin,0.008); P.limb(name+f"_d{k}b",mid,tip,0.02*s,skin,0.008)
    tb=palm+out*(-0.06)*s+fwd*0.02*s; tt=tb+(d*0.05+fwd*0.03+out*(-0.025))*s
    P.limb(name+"_pol",tb,tt,0.023*s,skin,0.008)

def shoe_v2(name,ankle,col,sole="#F4F1E8"):
    a=Vector(ankle); c=Vector((a.x,a.y-0.07,0.07))
    sphere(name,c,(0.12,0.2,0.08),col,0.016); sphere(name+"_sola",(c.x,c.y,0.018),(0.125,0.205,0.024),sole,0.01)
    sphere(name+"_tor",(a.x,a.y,0.13),(0.07,0.07,0.06),col,0.012)

# ------------------------------------------------------------------ esqueleto de referência (pose de repouso em "A")
def joints(hip_z=0.86,sh_z=1.56,w=0.3,neck_top=2.05,head_c=2.45,lean=0.0):
    J={}
    J["root"]=Vector((0,0,0)); J["hips"]=Vector((lean,0,hip_z)); J["chest"]=Vector((lean,0,sh_z))
    J["neck"]=Vector((lean,0,neck_top)); J["head"]=Vector((lean,0,head_c))
    for s,S in ((-1,"L"),(1,"R")):
        sh=Vector((s*(w+0.1)+lean,0,sh_z-0.1)); el=sh+Vector((s*0.09,0.01,-0.33)); wr=el+Vector((s*0.05,-0.02,-0.31))
        J["sh."+S]=sh; J["el."+S]=el; J["wr."+S]=wr
        hp=Vector((s*w*0.48+lean,0,hip_z-0.02)); an=Vector((s*w*0.55,-0.02,0.13)); kn=hp.lerp(an,0.5)+Vector((0,-0.015,0))
        J["hp."+S]=hp; J["kn."+S]=kn; J["an."+S]=an
    return J

def build_body(J,shirt,pants,skin=WOOD,shoes="#2A2A2A",w=0.3,d=0.22,belly=0.0,shorts=None,legs=None,sleeves=None,
               stripes=None,hood=None,grain=None,metal_neck=False,hand_skin=None,hands=("open","open")):
    hs=hand_skin or skin
    with bone("spine"):
        organic_torso("tronco",J["hips"].z-0.06,J["chest"].z+0.02,w,d,shirt,lean=J["hips"].x)
        if belly>0:
            c=J["hips"]+Vector((0,-0.1-belly*0.14,0.32))
            belly_ball("barriga",c,(w*0.95+belly*0.22,0.22+belly*0.26,0.3+belly*0.1),shirt)
            sphere("botao",c+Vector((0,-(0.22+belly*0.26)+0.01,-0.04)),(0.025,0.012,0.025),"#E8D3A8",0.006)
        if stripes:
            for k in range(4):
                z=J["hips"].z+0.1+k*0.14
                torus("risca",(J["hips"].x,0,z),1,0.026,stripes,scale=(w*1.12*(0.93+0.05*k),d*1.2,1))
        if grain:
            for k,(x,z0,z1) in enumerate(((-0.14,0.22,0.58),(0.05,0.3,0.66),(0.18,0.24,0.5))):
                pts=[Vector((J["hips"].x+x+0.022*math.sin(i*1.3+k),-d*1.22,J["hips"].z+z0+(z1-z0)*i/6)) for i in range(7)]
                for i in range(6): cyl("veio",pts[i],pts[i+1],0.008,grain,0,mat=flat(grain))
        if hood: sphere("capuz",J["chest"]+Vector((0,0.17,0.03)),(w*0.85,0.16,0.13),hood,0.02)
    with bone("neck"):
        P.stick_neck(J["chest"]+Vector((0,0,-0.05)),J["neck"],0.07 if metal_neck else 0.066,metal=metal_neck)
    for s,S in ((-1,"L"),(1,"R")):
        sl=sleeves or shirt
        with bone("upper_arm."+S): limb("braco_sup."+S,J["sh."+S],J["el."+S],0.062,sl,0.016,r2=0.058)
        with bone("forearm."+S):
            limb("braco_ant."+S,J["el."+S],J["wr."+S],0.056,sl if sleeves!="short" else skin,0.016,r2=0.05)
        with bone("hand."+S):
            hand_v2("mao."+S,J["wr."+S],(J["wr."+S]-J["el."+S]),hs,s,hands[0 if S=="L" else 1])
        with bone("thigh."+S):
            if shorts:
                limb("coxa."+S,J["hp."+S],J["kn."+S],0.055,legs or skin,0.016)
                cyl("calcao."+S,J["hp."+S]+Vector((0,0,0.06)),J["hp."+S].lerp(J["kn."+S],0.72),0.13,shorts,0.022,r2=0.14)
            else: limb("coxa."+S,J["hp."+S],J["kn."+S],0.078,pants,0.018,r2=0.07)
        with bone("shin."+S):
            limb("canela."+S,J["kn."+S],J["an."+S],0.052 if shorts else 0.068,(legs or skin) if shorts else pants,0.016,r2=0.05 if shorts else 0.062)
        with bone("foot."+S): shoe_v2("sapato."+S,J["an."+S],shoes)
    if shorts:
        with bone("hips"):
            P.rbox("calcoes",(J["hips"].x,0,J["hips"].z+0.02),(w*1.05,d*1.08,0.14),shorts,0.022,bevel=0.11)

# ------------------------------------------------------------------ SISTEMA DE EXPRESSÕES
# olhos: lid (pálpebra 0..1), look, pup (tamanho), mode (open|happy|closed|wide)
# sobrancelhas: ang (graus; + = ponta exterior para cima), lift (sobe/desce), arch
# boca: tipo da biblioteca MOUTHS (emoções + visemas A–H/X do Rhubarb)
EXPR={
 "neutral":  dict(lid=0.15,look=(0,0),pup=1.0,mode="open",ang=0,lift=0,arch=0.2,mouth="smile_s"),
 "happy":    dict(lid=0.0,look=(0,0.1),pup=1.05,mode="happy",ang=8,lift=0.02,arch=0.35,mouth="smile_open",blush=True),
 "angry":    dict(lid=0.38,look=(0,0),pup=0.85,mode="open",ang=-26,lift=-0.02,arch=0.05,mouth="grit"),
 "sad":      dict(lid=0.42,look=(0,-0.3),pup=1.1,mode="open",ang=24,lift=0.01,arch=0.1,mouth="frown",tear=True),
 "surprised":dict(lid=0.0,look=(0,0),pup=0.6,mode="wide",ang=10,lift=0.06,arch=0.45,mouth="o"),
 "scared":   dict(lid=0.0,look=(0,0),pup=0.45,mode="wide",ang=22,lift=0.05,arch=0.2,mouth="scream",sweat=True),
 "suspicious":dict(lid=0.55,look=(0.6,0),pup=1.0,mode="open",ang=-6,lift=-0.01,arch=0.05,mouth="smirk"),
 "sick":     dict(lid=0.35,look=(0,0.25),pup=0.8,mode="open",ang=18,lift=0.0,arch=0.15,mouth="wavy",sweat=True),
 "fakecalm": dict(lid=0.22,look=(0,0),pup=0.7,mode="open",ang=-18,lift=-0.01,arch=0.1,mouth="grit_smile",vein=True),
 "tired":    dict(lid=0.5,look=(0.15,0),pup=1.0,mode="open",ang=-4,lift=0,arch=0.05,mouth="smile_s"),
 "pout":     dict(lid=0.2,look=(0,0),pup=1.0,mode="open",ang=12,lift=0.03,arch=0.3,mouth="pout"),
 "sleepy":   dict(lid=0.75,look=(0,-0.2),pup=1.0,mode="open",ang=6,lift=0,arch=0.1,mouth="smile_s"),
}
INNER,TONGUE,TEETH="#3A1A16","#E0566A","#FFFFFF"
def _poly(fn,n=24): return [fn(i/n) for i in range(n)]
def _ell(rx,ry,cy=0.0,n=28): return [(rx*math.cos(2*math.pi*i/n),cy+ry*math.sin(2*math.pi*i/n)) for i in range(n)]
def _mouth_open(w,top,bot,n=28):   # forma de "D": topo quase plano, fundo curvo
    pts=[(-w+2*w*i/10,top-0.03*math.sin(math.pi*i/10)) for i in range(11)]
    pts+=[(w*math.cos(math.pi*i/n),bot*math.sin(math.pi*i/n)) for i in range(1,n)][::-1][::-1]
    pts=[(-w+2*w*i/10,top-0.03*math.sin(math.pi*i/10)) for i in range(11)]+[(w*math.cos(math.pi*i/n),-abs(bot)*math.sin(math.pi*i/n)) for i in range(1,n)]
    return pts
def mouth(name,p,n,kind,sc=0.17,skin="#E3402F"):
    """Biblioteca de bocas: emoções e visemas (A–H, X) para lip sync. Desenhadas no plano tangente da cara."""
    q=p+n*0.004
    def F(pts,col,dz=0.0): return curve(name+col+str(dz),pts,col,q+n*dz,n,fill=True,scale=sc)
    def L(pts,th=0.02,col=K,dz=0.002,closed=False): return curve(name+"l"+str(len(pts))+str(dz),pts+([pts[0]] if closed else []),col,q+n*dz,n,th,scale=sc)
    if kind in("smile_s","X"): L([(-0.9,0.12),(-0.4,-0.08),(0.4,-0.08),(0.9,0.12)],0.022)
    elif kind=="A":  L([(-0.7,0.0),(0.7,0.0)],0.026)                                    # M B P
    elif kind=="smirk": L([(-0.9,0.02),(0,-0.06),(0.6,0.08),(0.95,0.3)],0.022)
    elif kind=="frown": L([(-0.9,-0.15),(-0.4,0.06),(0.4,0.06),(0.9,-0.15)],0.022)
    elif kind=="wavy": L([(-1,0),(-0.5,0.16),(0,-0.06),(0.5,0.16),(1,0)],0.022)
    elif kind in("smile_open","D","C","E","B","H","scream"):
        dims={"smile_open":(0.95,0.12,-0.75),"D":(0.75,0.15,-0.95),"C":(0.7,0.12,-0.6),"E":(0.65,0.1,-0.45),"B":(0.7,0.08,-0.3),"H":(0.65,0.1,-0.55),"scream":(0.7,0.25,-1.1)}[kind]
        w,t,b=dims; pts=_mouth_open(w,t,b)
        if kind=="smile_open": pts=[(x,y+0.15*(x/w)**2) for x,y in pts]
        F(pts,INNER); L(pts,0.02,closed=True,dz=0.004)
        if kind in("smile_open","D","C","B","scream"): F([(-w*0.82,t-0.01),(w*0.82,t-0.01),(w*0.7,t-0.16),(-w*0.7,t-0.16)],TEETH,0.002)
        if kind in("smile_open","D","scream","H"): F(_ell(w*0.45,0.13,b*0.62),TONGUE,0.001)
    elif kind in("o","F"):
        r=(0.32,0.42) if kind=="o" else (0.2,0.26); pts=_ell(*r,cy=-0.05); F(pts,INNER); L(pts,0.02,closed=True,dz=0.004)
        F(_ell(r[0]*0.6,r[1]*0.3,cy=-0.05-r[1]*0.55),TONGUE,0.002)
    elif kind=="G":   # F/V: dentes em cima do lábio
        pts=_mouth_open(0.7,0.08,-0.3); F(pts,INNER); L(pts,0.02,closed=True,dz=0.004)
        F([(-0.55,0.07),(0.55,0.07),(0.5,-0.12),(-0.5,-0.12)],TEETH,0.002)
    elif kind in("grit","grit_smile"):
        bend=0.18 if kind=="grit_smile" else -0.05
        pts=[(-1,0.22+bend),(1,0.22+bend),(0.85,-0.22),(-0.85,-0.22)]
        F(pts,TEETH); L(pts,0.018,closed=True,dz=0.004); L([(-0.95,0.01+bend*0.5),(0.95,0.01+bend*0.5)],0.011,dz=0.005)
        for x in (-0.5,0,0.5): L([(x,0.22+bend),(x,-0.22)],0.01,dz=0.005)
    elif kind=="pout":
        sphere(name+"_ls",p+n*0.02+Vector((0,0,0.025)),(0.09,0.05,0.035),"#E0566A",0.01); sphere(name+"_li",p+n*0.02+Vector((0,0,-0.03)),(0.08,0.05,0.035),"#E0566A",0.01)
    else: L([(-0.8,0),(0.8,0)],0.022)

def face(hc,r,skin,ex,eye_az=24,eye_el=6,eye_rx=0.12,eye_rz=0.15,brow_el=30,mouth_el=-27,mouth_sc=0.17,
         bloodshot=False,bags=False,cheeks=None,brows_col=K,no_eyes=False,no_brows=False,no_mouth=False,brow_w=0.12,brow_th=0.032):
    e=EXPR[ex]
    with bone("head"):
        for s in (-1,1):
            if not no_eyes:
                p,n=surf(hc,r,s*eye_az,eye_el,-0.05)
                if e["mode"]=="happy":
                    curve(f"olho_feliz{s}",[(-1,-0.3),(-0.5,0.35),(0.5,0.35),(1,-0.3)],K,p+n*0.06,n,0.026,scale=eye_rx*0.95)
                elif e["mode"]=="closed":
                    curve(f"olho_fech{s}",[(-1,0),(1,0)],K,p+n*0.06,n,0.024,scale=eye_rx)
                else:
                    k=1.18 if e["mode"]=="wide" else 1.0
                    eye(f"olho{s}",p,n,eye_rx*k,eye_rz*k,look=(e["look"][0]*s if e["look"][0] and ex=="suspicious" else e["look"][0],e["look"][1]),
                        lid=e["lid"],bloodshot=bloodshot,bags=bags,skin=skin,pup=e["pup"])
            if not no_brows:
                bp,bn=surf(hc,r,s*(eye_az+2),brow_el+e["lift"]*100,0.0)
                brow(f"sobr{s}",bp,bn,brow_w,-s*e["ang"] if True else 0,col=brows_col,th=brow_th,arch=e["arch"])
            if e.get("blush") or cheeks:
                cp,cn=surf(hc,r,s*50,-12,0.0); sphere(f"corar{s}",cp,(0.085,0.03,0.045),cheeks or "#FF8FA3",0,mat=flat(cheeks or "#FF8FA3"))
        if not no_mouth:
            p,n=surf(hc,r,0,mouth_el,0.0); mouth("boca",p,n,e["mouth"],mouth_sc)
        if e.get("tear"):
            p,n=surf(hc,r,-eye_az-4,eye_el-14,0.03); sphere("lagrima",p,(0.035,0.025,0.05),"#9FD8FF",0.006)
        if e.get("sweat"):
            p,n=surf(hc,r,58,38,0.03); sphere("suor",p,(0.045,0.035,0.065),"#9FD8FF",0.008)
        if e.get("vein"):
            vp,vn=surf(hc,r,-34,38,0.01)
            for a,b in (((-1,0),(1,0)),((0,-1),(0,1))): curve("veia",[a,b],"#FFD0C8",vp,vn,0.016,scale=0.07)

# ------------------------------------------------------------------ PERSONAGENS (cabeça + adereços; corpo via build_body)
def C_matchy(ex):
    J=joints(w=0.3,neck_top=2.08,head_c=2.5)
    WD="#B9783F"
    build_body(J,WD,None,shorts="#FF8A1F",legs=WOOD,grain="#8E5A2B",hands=("fist","fist"))
    hc=J["head"]; r=(0.42,0.4,0.5)
    with bone("head"):
        sphere("cabeca",hc,r,"#E3402F",0.03)
        k={"angry":1.15,"fakecalm":1.0,"sad":0.5,"scared":0.65}.get(ex,0.85)
        flame((hc.x,hc.y,hc.z+0.38),k)
    face(hc,r,"#E3402F",ex)
    return J,dict(nome="MATCHY",bg="#FFE1CF",sig="fakecalm",
        poses=dict(sig=dict(hands={"L":(-0.38,-0.05,1.0),"R":(0.38,-0.05,1.0)},poles="out")))
def C_olive(ex):
    J=joints(w=0.28,neck_top=2.03,head_c=2.42)
    build_body(J,"#F4F1E8","#2D4B7A",stripes="#2D4B7A",hands=("fist","fist"))
    hc=J["head"]; r=(0.4,0.37,0.5)
    with bone("head"):
        sphere("cabeca",hc,r,"#7FA03A",0.03)
        sphere("brilho",hc+Vector((-0.18,-0.28,0.26)),(0.09,0.03,0.16),"#E2F0B8",0,mat=flat("#E2F0B8"))
        sphere("pimento",hc+Vector((0.08,0.0,0.48)),(0.3,0.28,0.1),"#D9342B",0.025)
        cyl("pe_pimento",hc+Vector((0.08,0,0.56)),hc+Vector((0.12,0,0.66)),0.025,"#4E7A26",0.01)
    face(hc,r,"#7FA03A",ex,eye_rx=0.115,eye_rz=0.14,brow_el=28,mouth_sc=0.16,cheeks="#C8DE8A")
    return J,dict(nome="OLIVE",bg="#E6F0CF",sig="suspicious",
        poses=dict(sig=dict(hands={"L":(0.18,-0.34,1.32),"R":(-0.2,-0.38,1.38)},poles="front")))
def C_grandpa(ex):
    J=joints(w=0.3,neck_top=1.98,head_c=2.36)
    build_body(J,"#8A5A3C","#55524B",hands=("fist","point"),hand_skin="#F3D9B5")
    with bone("spine"):
        for k in range(3): sphere("botao",(0,-0.26,1.0+k*0.17),(0.028,0.014,0.028),"#E8D3A8",0.006)
    hc=J["head"]; r=(0.4,0.37,0.42)
    with bone("head"):
        sphere("cabeca",hc,r,"#F3D9B5",0.03)
        sphere("bone",hc+Vector((0,0.06,0.28)),(0.42,0.42,0.17),"#6E6A5E",0.025)
        sphere("pala",hc+Vector((0,-0.3,0.22)),(0.3,0.16,0.035),"#5A564C",0.02)
        for s in (-1,1): sphere(f"orelha{s}",hc+Vector((s*0.4,0.06,0)),(0.07,0.05,0.1),"#F3D9B5",0.015)
        for s in (-1,1):
            gp,gn=surf(hc,r,s*24,4,0.03)
            o=torus(f"oculos{s}",gp,0.12,0.012,K,mat=flat(K)); o.rotation_mode='QUATERNION'; o.rotation_quaternion=gn.to_track_quat('Z','Y')
            p,n=surf(hc,r,s*15,-22,0.0); sphere(f"bigode{s}",p+n*0.03,(0.15,0.07,0.07),"#F5F5F5",0.015)
        p,n=surf(hc,r,0,4,0.03); cyl("ponte",p+Vector((-0.06,0,0)),p+Vector((0.06,0,0)),0.01,K,0,mat=flat(K))
        p,n=surf(hc,r,0,-8,0.02); sphere("nariz",p,(0.08,0.07,0.07),"#E8BF95",0.015)
    face(hc,r,"#F3D9B5",ex,eye_rx=0.09,eye_rz=0.09,eye_el=4,brow_el=24,mouth_el=-40,mouth_sc=0.12,brows_col="#F5F5F5",brow_th=0.045)
    with bone("hand.L"):
        w=J["wr.L"]; cyl("bengala",w+Vector((0,-0.03,0.0)),Vector((w.x,w.y-0.03,0.02)),0.03,"#4A2C14",0.012)
        bpy.ops.mesh.primitive_torus_add(location=w+Vector((0.07,-0.03,0.04)),major_radius=0.08,minor_radius=0.03,rotation=(math.radians(90),0,0),major_segments=32,minor_segments=10)
        o=bpy.context.object; P._link(o); o.data.materials.append(toon("#4A2C14"))
    return J,dict(nome="GRANDPA STICK",bg="#F3EADB",sig="sleepy",spine=10,
        poses=dict(sig=dict(hands={"L":(-0.46,-0.1,0.92),"R":(0.5,-0.3,1.95)},poles="out")))
def C_gus(ex):
    J=joints(w=0.33,neck_top=2.0,head_c=2.42)
    build_body(J,"#7E8B4A","#5A4A3A",belly=0.75)
    hc=J["head"]; r=(0.44,0.4,0.42)
    with bone("head"):
        sphere("cabeca",hc,r,"#E4D79A",0.03)
        sphere("enjoo",hc+Vector((0,-0.08,-0.17)),(0.38,0.32,0.18),"#CBD98A",0,mat=toon("#CBD98A",False))
    face(hc,r,"#E4D79A",ex,cheeks="#9FBF5A")
    with bone("root"):
        for k,(x,y,z,s) in enumerate(((-0.62,0.3,0.55,0.2),(-0.82,0.35,0.78,0.15),(0.66,0.35,0.6,0.17))):
            sphere(f"nuvem{k}",(x,y,z),(s,s*0.9,s*0.85),"#C6E27E",0.02); sphere(f"nuvemb{k}",(x+s*0.6,y,z+s*0.2),(s*0.7,s*0.7,s*0.65),"#C6E27E",0.02)
    return J,dict(nome="GASSY GUS",bg="#EEF0D6",sig="sick",
        poses=dict(sig=dict(hands={"L":(-0.24,-0.66,1.12),"R":(0.26,-0.64,1.26)},poles="out")))
LED="#34E7FF"
def C_stickbot(ex):
    J=joints(w=0.31,neck_top=2.0,head_c=2.42)
    build_body(J,"#E8ECF2","#3E4A5C",metal_neck=True,hand_skin="#B9C3D0",hands=("open","wave"))
    with bone("spine"):
        for (a,b) in (((-0.12,-0.27,1.35),(0.02,-0.27,1.35)),((0.02,-0.27,1.35),(0.02,-0.27,1.2)),((0.02,-0.27,1.2),(0.14,-0.27,1.2))):
            cyl("circuito",a,b,0.012,"#34C6FF",0,mat=flat("#34C6FF",1.5))
    hc=J["head"]
    with bone("head"):
        rbox("cabeca",hc,(0.46,0.36,0.4),"#C9D2DD",0.03,bevel=0.2)
        rbox("viseira",hc+Vector((0,-0.3,0)),(0.36,0.08,0.22),"#14202E",0.015,bevel=0.12)
        for s in (-1,1): cyl(f"orelha{s}",hc+Vector((s*0.46,0,0)),hc+Vector((s*0.56,0,0)),0.12,"#9AA6B5",0.015)
        cyl("antena",hc+Vector((0,0,0.4)),hc+Vector((0,0,0.7)),0.018,"#55524B",0.008)
        ant={"angry":"#FF2030","happy":"#4CFF7A","sad":"#5AA0FF","sick":"#B6FF4C"}.get(ex,"#FF4F5E")
        sphere("antena_bola",hc+Vector((0,0,0.74)),(0.06,0.06,0.06),ant,0.012,mat=flat(ant,1.4))
        z=hc+Vector((0,-0.395,0.05)); N=(0,-1,0)
        for s in (-1,1):
            c=z+Vector((s*0.16,0,0))
            if ex in("happy","neutral","fakecalm","pout"): curve(f"led{s}",[(-1,-0.4),(0,0.5),(1,-0.4)],LED,c,N,0.03,scale=0.08)
            elif ex=="angry": curve(f"led{s}",[(-1,0.5*s),(1,-0.5*s),(1,-0.6),(-1,-0.6)],LED,c,N,fill=True,scale=0.08)
            elif ex=="sad": curve(f"led{s}",[(-1,-0.5*s),(1,0.5*s),(1,-0.6),(-1,-0.6)],LED,c,N,fill=True,scale=0.08)
            elif ex in("surprised","scared"): torus(f"led{s}",c,0.07,0.014,LED,rot=(math.radians(90),0,0),mat=flat(LED,1.6))
            elif ex=="sick": curve(f"led{s}a",[(-1,-1),(1,1)],LED,c,N,0.025,scale=0.07); curve(f"led{s}b",[(-1,1),(1,-1)],LED,c,N,0.025,scale=0.07)
            elif ex in("suspicious","tired","sleepy"): curve(f"led{s}",[(-1,0),(1,0)],LED,c,N,0.03,scale=0.08)
            else: rbox(f"led{s}",c,(0.06,0.01,0.06),LED,0,bevel=0.02,mat=flat(LED,1.6))
        hs={"happy":(0.03,0.06,0.09,0.06,0.03),"surprised":(0.08,0.08,0.08,0.08,0.08),"angry":(0.08,0.03,0.08,0.03,0.08)}.get(ex,(0.02,0.02,0.02,0.02,0.02))
        for k,h in enumerate(hs): cyl(f"barra{k}",hc+Vector((-0.12+k*0.06,-0.395,-0.09-h/2)),hc+Vector((-0.12+k*0.06,-0.395,-0.09+h/2)),0.014,LED,0,mat=flat(LED,1.6))
    return J,dict(nome="STICKBOT",bg="#E3EEF8",sig="happy",
        poses=dict(sig=dict(hands={"L":(-0.42,-0.05,0.95),"R":(0.6,-0.18,2.12)},poles="out")))
def C_lagzilla(ex):
    J=joints(w=0.3,neck_top=1.96,head_c=2.34)
    build_body(J,"#4B2E83","#2C2C36",hood="#3A2368",shoes="#39FF7A",hands=("fist","fist"))
    with bone("spine"):
        for s in (-1,1): cyl(f"cordao{s}",(s*0.08,-0.27,1.5),(s*0.09,-0.29,1.28),0.012,"#F4F1E8",0,mat=flat("#F4F1E8"))
    hc=J["head"]; r=(0.4,0.37,0.42)
    with bone("head"):
        sphere("cabeca",hc,r,"#F1D2A2",0.03)
        for k,(x,z,s,a) in enumerate(((-0.25,0.36,0.16,-30),(-0.08,0.44,0.18,-5),(0.12,0.43,0.17,15),(0.28,0.32,0.14,40),(0.0,0.32,0.3,0))):
            bpy.ops.mesh.primitive_cone_add(vertices=20,radius1=s*0.8,radius2=0.0,depth=s*1.8,location=hc+Vector((x,0.02,z)),rotation=(0,math.radians(a),0))
            o=bpy.context.object; o.name=f"cabelo{k}"; P._link(o); P._finish(o,"#2A1B12",0.015)
        sphere("cabelo_base",hc+Vector((0,0.04,0.26)),(0.4,0.38,0.2),"#2A1B12",0.02)
        torus("headset_arco",hc+Vector((0,0.02,0.14)),0.43,0.03,K,rot=(math.radians(90),0,0),mat=toon("#222222"))
        for s in (-1,1): rbox(f"auscultador{s}",hc+Vector((s*0.43,0.02,-0.01)),(0.07,0.12,0.15),"#39FF7A",0.015,bevel=0.05)
        cyl("micro",hc+Vector((-0.43,-0.04,-0.06)),hc+Vector((-0.18,-0.34,-0.18)),0.014,"#222222",0.006)
    face(hc,r,"#F1D2A2",ex,bloodshot=True,bags=True,brow_el=28)
    with bone("hand.L"): rbox("comando",J["wr.L"]+Vector((0,-0.08,-0.08)),(0.2,0.07,0.08),"#2B2B2B",0.012,bevel=0.05)
    with bone("hand.R"):
        w=J["wr.R"]+Vector((0,-0.08,-0.06)); cyl("lata",w,w+Vector((0,0,0.28)),0.065,"#39FF7A",0.012)
    return J,dict(nome="LAGZILLA",bg="#EAE2F7",sig="tired",spine=14,
        poses=dict(sig=dict(hands={"L":(-0.22,-0.45,1.25),"R":(0.45,-0.32,1.52)},poles="out")))
def C_lexi(ex):
    J=joints(w=0.27,neck_top=2.02,head_c=2.42)
    build_body(J,"#FF7EB6","#F4F1E8",shoes="#FF7EB6",hands=("open","fist"))
    hc=J["head"]; r=(0.39,0.36,0.42)
    with bone("head"):
        sphere("cabeca",hc,r,"#F2CE98",0.03)
        for k,(x,y,z,s) in enumerate(((-0.3,0.06,0.28,0.24),(0.0,0.04,0.4,0.27),(0.3,0.06,0.28,0.24),(-0.42,0.1,0.0,0.2),(0.42,0.1,0.0,0.2),(-0.4,0.12,-0.27,0.17),(0.4,0.12,-0.27,0.17),(0,0.18,0.08,0.4))):
            sphere(f"cabelo{k}",hc+Vector((x,y,z)),(s,s,s),"#F4C84A",0.02)
        for s in (-1,1):
            p,n=surf(hc,r,s*24,6,0.02)
            o=rbox(f"lente{s}",p,(0.13,0.03,0.085),"#111111",0.012,bevel=0.06); o.rotation_mode='QUATERNION'; o.rotation_quaternion=n.to_track_quat('Y','Z')
            sphere(f"reflexo{s}",p+n*0.035+Vector((-0.05,0,0.03)),(0.035,0.01,0.015),"#FFFFFF",0,mat=flat("#FFFFFF"))
        torus("anel_luz",hc+Vector((0,0.45,0.03)),0.62,0.05,"#FFFFFF",rot=(math.radians(90),0,0),mat=flat("#FFF6D8",2.0))
        bpy.ops.mesh.primitive_cylinder_add(vertices=16,radius=0.11,depth=0.03,location=hc+Vector((0.5,-0.1,0.48)),rotation=(math.radians(90),0,0))
        o=bpy.context.object; P._link(P._finish(o,"#1D9BF0",0.012))
    face(hc,r,"#F2CE98",ex,no_eyes=True,brow_el=34,mouth_el=-30)
    with bone("hand.R"):
        w=J["wr.R"]; rbox("telemovel",w+Vector((0,-0.06,-0.1)),(0.075,0.015,0.14),"#222222",0.01,bevel=0.03)
    return J,dict(nome="LEXI LIKES",bg="#FCE4EF",sig="pout",
        poses=dict(sig=dict(hands={"L":(-0.36,-0.12,0.98),"R":(0.55,-0.5,2.15)},poles="out")))
SIG=dict(matchy="fakecalm",olive="suspicious",grandpa="sleepy",gus="sick",stickbot="happy",lagzilla="tired",lexi="pout")
CAST=dict(matchy=C_matchy,olive=C_olive,grandpa=C_grandpa,gus=C_gus,stickbot=C_stickbot,lagzilla=C_lagzilla,lexi=C_lexi)

# ------------------------------------------------------------------ ESQUELETO (armature + IK)
BONES=[("root",None,"root",Vector((0,0,0.3))),("hips","root","hips",Vector((0,0,0.18))),("spine","hips","hips","chest"),
       ("neck","spine","chest","neck"),("head","neck","neck",Vector((0,0,0.9)))]
for S in ("L","R"):
    BONES+=[("upper_arm."+S,"spine","sh."+S,"el."+S),("forearm."+S,"upper_arm."+S,"el."+S,"wr."+S),("hand."+S,"forearm."+S,"wr."+S,Vector((0,0,-0.14))),
            ("thigh."+S,"hips","hp."+S,"kn."+S),("shin."+S,"thigh."+S,"kn."+S,"an."+S),("foot."+S,"shin."+S,"an."+S,Vector((0,-0.2,-0.05)))]
def make_rig(name,J,root_obj):
    arm=bpy.data.armatures.new(name+"_rig"); ao=bpy.data.objects.new(name+"_rig",arm); bpy.context.scene.collection.objects.link(ao)
    ao.parent=root_obj; ao.show_in_front=True
    bpy.context.view_layer.objects.active=ao
    for x in bpy.context.selected_objects: x.select_set(False)
    ao.select_set(True); bpy.ops.object.mode_set(mode='EDIT')
    eb=arm.edit_bones
    for bn,par,h,t in BONES:
        b=eb.new(bn); b.head=J[h]; b.tail=(J[t] if isinstance(t,str) else J[h]+t)
        if par: b.parent=eb[par]; b.use_connect=False
    bpy.ops.object.mode_set(mode='OBJECT')
    # alvos de IK (mãos e pés) + polos (cotovelos para fora/trás, joelhos para a frente)
    tg={}
    for S,s in (("L",-1),("R",1)):
        for kind,bn,pos,pole in (("hand","forearm."+S,J["wr."+S],J["el."+S]+Vector((s*0.5,0.4,0))),("foot","shin."+S,J["an."+S],J["kn."+S]+Vector((0,-0.8,0)))):
            t=bpy.data.objects.new(f"ik_{kind}.{S}",None); bpy.context.scene.collection.objects.link(t); t.parent=root_obj; t.location=pos; t.empty_display_size=0.1
            p=bpy.data.objects.new(f"pole_{kind}.{S}",None); bpy.context.scene.collection.objects.link(p); p.parent=root_obj; p.location=pole
            c=ao.pose.bones[bn].constraints.new('IK'); c.target=t; c.pole_target=p; c.pole_angle=math.radians(90 if kind=='hand' else -90); c.chain_count=2; c.use_tail=True
            tg[f"{kind}.{S}"]=t; tg[f"pole_{kind}.{S}"]=p
    for pb in ao.pose.bones: pb.rotation_mode='XYZ'
    # prender cada peça ao seu osso (conserva a posição)
    bpy.context.view_layer.update()
    for o in list(bpy.context.scene.objects):
        if "bone" in o.keys() and o.parent==root_obj:
            mw=o.matrix_world.copy(); o.parent=ao; o.parent_type='BONE'; o.parent_bone=o["bone"]
            bpy.context.view_layer.update(); o.matrix_world=mw
    return ao,tg

# ------------------------------------------------------------------ POSES
def set_pose(ao,tg,J,pose,info,t=0.0):
    pb=ao.pose.bones
    def H(S,p): tg["hand."+S].location=Vector(p)
    def Fo(S,p): tg["foot."+S].location=Vector(p)
    def pole(kind,S,p): tg[f"pole_{kind}.{S}"].location=Vector(p)
    for S in ("L","R"): H(S,J["wr."+S]); Fo(S,J["an."+S])
    pb["hips"].location=(0,0,0); pb["spine"].rotation_euler=(math.radians(info.get("spine",0)),0,0); pb["head"].rotation_euler=(0,0,0)
    if pose=="sig":
        sp=info["poses"]["sig"]
        for S,s in (("L",-1),("R",1)):
            H(S,sp["hands"][S])
            if sp["poles"]=="front": pole("hand",S,J["el."+S]+Vector((s*0.2,-0.8,0)))
    elif pose=="walk":
        ph=2*math.pi*t
        for S,s in (("L",-1),("R",1)):
            k=math.sin(ph+(0 if S=="L" else math.pi))
            lift=max(0,math.cos(ph+(0 if S=="L" else math.pi)))*0.16
            Fo(S,J["an."+S]+Vector((0,-0.32*k,lift)))
            H(S,J["wr."+S]+Vector((s*0.03,0.28*k,0.06*abs(k))))
        pb["hips"].location=(0,-0.04+0.04*abs(math.cos(ph)),0)
        pb["spine"].rotation_euler=(math.radians(6+info.get("spine",0)),0,math.radians(5*math.sin(ph)))
    elif pose=="sit":
        pb["hips"].location=(0,-0.34,0)        # osso 'hips' aponta para cima: Y local = Z mundo
        for S,s in (("L",-1),("R",1)):
            Fo(S,Vector((J["an."+S].x*1.1,-0.42,0.13))); pole("foot",S,J["kn."+S]+Vector((0,-1.2,0.3)))
            H(S,Vector((s*0.28,-0.42,0.78)))
    elif pose=="react":
        pb["hips"].location=(0,0.42,0)
        for S,s in (("L",-1),("R",1)):
            Fo(S,J["an."+S]+Vector((s*0.12,0.3,0.42))); pole("foot",S,J["kn."+S]+Vector((s*0.3,-1,0.5)))
            H(S,J["sh."+S]+Vector((s*0.38,-0.1,0.6)))
        pb["spine"].rotation_euler=(math.radians(-8),0,0); pb["head"].rotation_euler=(math.radians(-6),0,0)
    bpy.context.view_layer.update()

# ------------------------------------------------------------------ cena / câmara
def studio(bg,res,target,dist,yaw=10,lens=58):
    sc=bpy.context.scene; sc.render.engine="BLENDER_EEVEE"; sc.render.resolution_x,sc.render.resolution_y=res
    sc.view_settings.view_transform="Standard"
    try: sc.eevee.taa_render_samples=24
    except Exception: pass
    w=bpy.data.worlds.new("W"); w.color=hx(bg)[:3]; sc.world=w
    bpy.ops.mesh.primitive_plane_add(size=40,location=(0,4,0)); bpy.context.object.data.materials.append(toon(bg,False))
    bpy.ops.mesh.primitive_plane_add(size=40,location=(0,6,10),rotation=(math.radians(90),0,0)); bpy.context.object.data.materials.append(flat(bg))
    bpy.ops.object.light_add(type='SUN',rotation=(math.radians(52),0,math.radians(-28))); bpy.context.object.data.energy=4.5
    cam=bpy.data.objects.new("cam",bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera=cam; cam.data.lens=lens
    t=Vector(target); yr=math.radians(yaw)
    cam.location=t+Vector((math.sin(yr)*dist,-math.cos(yr)*dist,0.3)); cam.rotation_mode='QUATERNION'; cam.rotation_quaternion=(t-cam.location).to_track_quat('-Z','Y')
    return cam
def stool():
    P.ROOT[0]=None; CB[0]="x"
    o=rbox("banco",(0,0.05,0.27),(0.32,0.28,0.27),"#C9763A",0.02,bevel=0.05); o.parent=None
def build(name,ex,yaw=-12):
    bpy.ops.wm.read_factory_settings(use_empty=True); P._M.clear()
    root=bpy.data.objects.new(name+"_root",None); bpy.context.scene.collection.objects.link(root); P.ROOT[0]=root; CB[0]="root"
    J,info=CAST[name](ex)
    P.ROOT[0]=None
    ao,tg=make_rig(name,J,root)
    root.rotation_euler=(0,0,math.radians(yaw))
    return root,ao,tg,J,info

if __name__=="__main__":
    a=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else sys.argv[1:]
    mode,who,out=a[0],a[1],a[2]; os.makedirs(out,exist_ok=True)
    if mode=="expr":           # folha de expressões (grandes planos da cabeça)
        for ex in a[3].split(","):
            root,ao,tg,J,info=build(who,ex,-8)
            set_pose(ao,tg,J,"rest",info)
            studio(info["bg"],(600,600),J["head"]+Vector((0,0,0.06)),5.2,8,85)
            bpy.context.scene.render.filepath=os.path.join(out,f"{who}_expr_{ex}.png"); bpy.ops.render.render(write_still=True)
    elif mode=="mouths":       # biblioteca de bocas para lip sync
        for m in a[3].split(","):
            EXPR["_m"]=dict(EXPR["neutral"],mouth=m)
            root,ao,tg,J,info=build(who,"_m",-4)
            studio(info["bg"],(400,400),J["head"]+Vector((0,0,-0.12)),3.2,4,85)
            bpy.context.scene.render.filepath=os.path.join(out,f"{who}_boca_{m}.png"); bpy.ops.render.render(write_still=True)
    elif mode=="poses":        # pose de assinatura, a andar, sentado, reação
        for pose in a[3].split(","):
            ex={"react":"surprised","sit":"neutral","walk":"happy","sig":SIG[who]}.get(pose,"neutral")
            root,ao,tg,J,info=build(who,ex,-14 if pose!="walk" else -55)
            if pose=="sit": stool()
            set_pose(ao,tg,J,pose,info,t=0.25)
            studio(info["bg"],(540,960),(0,0,1.45 if pose!="react" else 1.75),8.6,10,58)
            bpy.context.scene.render.filepath=os.path.join(out,f"{who}_pose_{pose}.png"); bpy.ops.render.render(write_still=True)
    elif mode=="walk":         # ciclo de andar (12 imagens por segundo, 1 passo completo = 12 imagens)
        root,ao,tg,J,info=build(who,"happy",-60)
        studio(info["bg"],(540,960),(0,0,1.45),8.6,0,58)
        n=int(a[3]) if len(a)>3 else 12
        for f in range(n):
            set_pose(ao,tg,J,"walk",info,t=f/n)
            bpy.context.scene.render.filepath=os.path.join(out,f"{who}_walk_{f:03d}.png"); bpy.ops.render.render(write_still=True)
    elif mode=="blend":
        root,ao,tg,J,info=build(who,"neutral",0)
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out,f"{who}_rig.blend"))
    print("OK",mode,who)
