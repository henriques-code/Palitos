# Palitoons 3D — kit de personagens em 3D com aspeto de desenho animado (cel-shading + contorno).
# Decisão do João (23/11/2026): acabou a regra do 2D; o canal passa a 3D estilo cartoon.
# Assinatura mantida: cabeça-objeto em cima de um pescoço de palito de madeira (StickBot: pescoço metálico).
# Uso: xvfb-run -a python3 palitoons3d.py <personagem|todos|elenco> <pasta_saida>
import bpy, math, sys, os
from mathutils import Vector, Quaternion, Euler

K="#1E1A18"
def hx(c):
    c=c.lstrip('#'); r,g,b=(int(c[i:i+2],16)/255 for i in (0,2,4))
    f=lambda u: u/12.92 if u<=0.04045 else ((u+0.055)/1.055)**2.4
    return (f(r),f(g),f(b),1.0)

# ------------------------------------------------------------------ materiais
_M={}
def _nodes(m):
    m.use_nodes=True; nt=m.node_tree
    for n in list(nt.nodes):
        if n.type!='OUTPUT_MATERIAL': nt.nodes.remove(n)
    return nt
def toon(col,spec=True):
    """Cel-shading: 3 tons (sombra, base, luz) a partir de uma cor."""
    key=("t",col,spec)
    if key in _M: return _M[key]
    m=bpy.data.materials.new("toon"+col); nt=_nodes(m); N,L=nt.nodes,nt.links
    d=N.new("ShaderNodeBsdfDiffuse"); s2r=N.new("ShaderNodeShaderToRGB"); ramp=N.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation='CONSTANT'; e=ramp.color_ramp.elements
    c=hx(col)
    e[0].position=0.0; e[0].color=(c[0]*0.72,c[1]*0.7,c[2]*0.78,1)
    e[1].position=0.18; e[1].color=c
    if spec:
        e3=ramp.color_ramp.elements.new(0.62); e3.color=(min(1,c[0]*1.18+0.04),min(1,c[1]*1.18+0.04),min(1,c[2]*1.15+0.04),1)
    em=N.new("ShaderNodeEmission")
    L.new(d.outputs[0],s2r.inputs[0]); L.new(s2r.outputs[0],ramp.inputs[0]); L.new(ramp.outputs[0],em.inputs[0])
    L.new(em.outputs[0],N["Material Output"].inputs[0]); _M[key]=m; return m
def flat(col,strength=1.0):
    key=("f",col,strength)
    if key in _M: return _M[key]
    m=bpy.data.materials.new("flat"+col); nt=_nodes(m)
    e=nt.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value=hx(col); e.inputs[1].default_value=strength
    nt.links.new(e.outputs[0],nt.nodes["Material Output"].inputs[0]); _M[key]=m; return m
def outline_mat():
    if "OUT" in _M: return _M["OUT"]
    m=flat(K); m.use_backface_culling=True; _M["OUT"]=m; return m

# ------------------------------------------------------------------ primitivas
ROOT=[None]
def _link(o,parent=None):
    o.parent=parent or ROOT[0]
    return o
def _finish(o,col,outline,mat=None,smooth=True):
    o.data.materials.append(mat or toon(col)); o.data.materials.append(outline_mat())
    if smooth:
        for p in o.data.polygons: p.use_smooth=True
    if outline:
        md=o.modifiers.new("contorno","SOLIDIFY"); md.thickness=outline*1.7; md.offset=1; md.use_flip_normals=True; md.material_offset=1; md.use_rim=False
    return o
def sphere(name,loc,scale,col,outline=0.025,mat=None,seg=40):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,location=loc); o=bpy.context.object; o.name=name; o.scale=scale
    return _link(_finish(o,col,outline,mat))
def cyl(name,a,b,r,col,outline=0.02,mat=None,r2=None,verts=28):
    A,B=Vector(a),Vector(b); v=B-A
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(vertices=verts,radius=r,depth=v.length,location=(A+B)/2)
    else: bpy.ops.mesh.primitive_cone_add(vertices=verts,radius1=r,radius2=r2,depth=v.length,location=(A+B)/2)
    o=bpy.context.object; o.name=name; o.rotation_mode='QUATERNION'; o.rotation_quaternion=v.to_track_quat('Z','Y')
    return _link(_finish(o,col,outline,mat))
def limb(name,a,b,r,col,outline=0.02,r2=None):
    cyl(name,a,b,r,col,outline,r2=r2); sphere(name+"_j",a,(r,r,r),col,outline*0.6); sphere(name+"_j2",b,((r2 or r),)*3,col,outline*0.6)
def rbox(name,loc,size,col,outline=0.025,bevel=0.08,rot=(0,0,0),mat=None):
    bpy.ops.mesh.primitive_cube_add(location=loc,rotation=rot); o=bpy.context.object; o.name=name; o.scale=size
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    b=o.modifiers.new("bisel","BEVEL"); b.width=bevel; b.segments=4
    return _link(_finish(o,col,outline,mat))
def torus(name,loc,R,r,col,rot=(0,0,0),scale=(1,1,1),outline=0.0,mat=None):
    bpy.ops.mesh.primitive_torus_add(location=loc,major_radius=R,minor_radius=r,rotation=rot,major_segments=48,minor_segments=12)
    o=bpy.context.object; o.name=name; o.scale=scale; return _link(_finish(o,col,outline,mat))
def curve(name,pts,col,loc,normal,bevel=0.018,fill=False,scale=1.0,up=(0,0,1)):
    """Curva 2D desenhada no plano tangente da cara (boca, sobrancelhas, rugas)."""
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='2D' if fill else '3D'
    sp=cu.splines.new('POLY'); sp.points.add(len(pts)-1); sp.use_cyclic_u=fill
    for i,(x,y) in enumerate(pts): sp.points[i].co=(x*scale,y*scale,0,1)
    if fill: cu.fill_mode='BOTH'
    else: cu.bevel_depth=bevel; cu.bevel_resolution=3; cu.use_fill_caps=True
    o=bpy.data.objects.new(name,cu); bpy.context.scene.collection.objects.link(o)
    o.location=loc; o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector(normal).to_track_quat('Z','Y')
    o.data.materials.append(flat(col)); return _link(o)

# ponto na superfície de um elipsoide (az: 0 = de frente para a câmara (-Y), + para a direita; el: + para cima)
def surf(c,r,az,el,push=0.0):
    d=Vector((math.sin(math.radians(az))*math.cos(math.radians(el)),-math.cos(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(el))))
    p=Vector((c[0]+d.x*r[0],c[1]+d.y*r[1],c[2]+d.z*r[2]))
    n=Vector((d.x/r[0],d.y/r[1],d.z/r[2])).normalized()
    return p+n*push,n

# ------------------------------------------------------------------ partes reutilizáveis
WOOD,WOODSH="#F2C98E","#D9A15F"
def stick_neck(a,b,r=0.065,metal=False):
    if metal:
        cyl("pescoco",a,b,r,"#9AA6B5",0.015)
        A,B=Vector(a),Vector(b)
        for k in (0.25,0.5,0.75): torus("anel",A.lerp(B,k),r*1.05,0.012,"#6F7B8C",rot=(0,0,0))
    else:
        cyl("pescoco",a,b,r,WOOD,0.015)
        A,B=Vector(a),Vector(b)
        for k,dx in ((0.3,0.3),(0.62,-0.4)):   # veios da madeira
            p=A.lerp(B,k); cyl("veio",(p.x+dx*r*0.4,p.y-r*0.92,p.z-0.06),(p.x+dx*r*0.4,p.y-r*0.92,p.z+0.06),0.008,WOODSH,0,mat=flat(WOODSH))
def hand(name,p,skin,dirv=(0,0,-1),fist=False,point=None,s=1.0):
    """Mão cartoon com 3 dedos + polegar (ou punho)."""
    p=Vector(p); d=Vector(dirv).normalized()
    sphere(name,p,(0.075*s,0.065*s,0.08*s),skin,0.012)
    if fist: return
    side=d.cross(Vector((0,-1,0)))
    if side.length<0.1: side=Vector((1,0,0))
    side.normalize()
    for k in (-1,0,1):
        b=p+d*0.06*s+side*k*0.04*s; e=b+d*0.07*s
        if point is not None and k!=point: e=b+d*0.025*s
        limb(name+f"_d{k}",b,e,0.019*s,skin,0.008)
    t=p+side*0.075*s; limb(name+"_pol",p+side*0.04*s,t+d*0.03*s-side*0.0,0.02*s,skin,0.008)
def shoe(name,p,col="#2A2A2A",s=1.0,dx=0.0):
    p=Vector(p); sphere(name,(p.x+dx,p.y-0.05*s,p.z+0.05*s),(0.12*s,0.19*s,0.075*s),col,0.015)
    sphere(name+"_sola",(p.x+dx,p.y-0.05*s,p.z+0.015*s),(0.125*s,0.195*s,0.025*s),"#F4F1E8",0.01)
def eye(name,p,n,rx,rz,look=(0,0),lid=0.0,bloodshot=False,bags=False,skin=None,pup=1.0):
    """Olho: esclera, íris/pupila com brilho; lid = pálpebra (0 aberto … 1 fechado)."""
    p=Vector(p); n=Vector(n)
    sphere(name,p,(rx,rx*0.55,rz),"#FFFFFF",0.012,mat=toon("#FFFFFF",False))
    right=n.cross(Vector((0,0,1))).normalized(); up=right.cross(n).normalized()
    pc=p+n*(rx*0.42)+right*look[0]*rx*0.45+up*look[1]*rz*0.45
    sphere(name+"_iris",pc,(rx*0.46*pup,rx*0.2,rz*0.46*pup),"#2B1A12",0,mat=flat("#2B1A12"))
    sphere(name+"_brilho",pc+n*0.01+up*rz*0.16-right*rx*0.14,(rx*0.13,rx*0.06,rz*0.13),"#FFFFFF",0,mat=flat("#FFFFFF"))
    if bloodshot:
        for a in (-35,10,40):
            q=Quaternion(n,math.radians(a)); v=q@right
            cyl(name+"_veia",p+n*rx*0.3+v*rx*0.55,p+n*rx*0.38+v*rx*0.85,0.006,"#E24A4A",0,mat=flat("#E24A4A"))
    if lid>0 and skin:
        # pálpebra = calote da cor da pele por cima do olho
        sphere(name+"_palp",p+up*rz*(1.05-lid*0.95)+n*0.004,(rx*1.12,rx*0.62,rz*0.62),skin,0.012)
    if bags:
        curve(name+"_olheira",[(-0.6,-0.1),(0,-0.32),(0.6,-0.1)],"#8C6A9E",p-up*rz*1.05+n*0.01,n,0.012,scale=rx)
def brow(name,p,n,w,ang,col=K,th=0.028,arch=0.25):
    q=Quaternion(Vector(n),math.radians(ang))
    pts=[(-1,0),(-0.4,arch),(0.4,arch),(1,0)]
    o=curve(name,pts,col,p,n,th,scale=w)
    o.rotation_quaternion=o.rotation_quaternion@Quaternion((0,0,1),math.radians(ang)); return o

def teardrop(name,base,r,h,col,tilt=0.0,strength=1.3,dy=0.0):
    """Língua de fogo: esfera + ponta, emissiva."""
    b=Vector(base)+Vector((0,dy,0))
    sphere(name+"_b",b,(r,r*0.8,r),col,0,mat=flat(col,strength))
    tip=b+Vector((math.sin(math.radians(tilt))*h,0,math.cos(math.radians(tilt))*h))
    cyl(name+"_p",b,tip,r*0.98,col,0,mat=flat(col,strength),r2=0.0)
def flame_shape(name,pts,col,loc,scale,depth,extrude,outline=0.0,strength=1.4,sharp=()):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'
    sp=cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts)-1); sp.use_cyclic_u=True
    for i,(x,y) in enumerate(pts):
        bp=sp.bezier_points[i]; bp.co=(x*scale,y*scale,0)
        bp.handle_left_type=bp.handle_right_type=('VECTOR' if i in sharp else 'AUTO')
    cu.extrude=extrude; cu.bevel_depth=extrude*0.9; cu.bevel_resolution=4; cu.resolution_u=16
    o=bpy.data.objects.new(name,cu); bpy.context.scene.collection.objects.link(o)
    o.location=loc; o.rotation_euler=(math.radians(90),0,0)
    o.data.materials.append(flat(col,strength))
    bpy.context.view_layer.objects.active=o
    for x in bpy.context.selected_objects: x.select_set(False)
    o.select_set(True); bpy.ops.object.convert(target='MESH'); o=bpy.context.object
    o.data.materials.append(outline_mat())
    if outline:
        md=o.modifiers.new("contorno","SOLIDIFY"); md.thickness=outline; md.offset=1; md.use_flip_normals=True; md.material_offset=1; md.use_rim=False
    return _link(o)
FLAME=[(0.0,0.0),(0.36,0.06),(0.46,0.28),(0.4,0.5),(0.3,0.64),(0.44,0.86),(0.2,0.76),(0.16,0.98),(0.04,1.24),
       (-0.06,0.98),(-0.16,0.86),(-0.3,1.04),(-0.3,0.78),(-0.42,0.58),(-0.46,0.32),(-0.36,0.08)]
FLAME_TIPS=(5,8,11)
def flame(base,k=1.0):
    """Chama do Matchy (v2): silhueta cartoon com 3 línguas, 3 camadas, volume e contorno."""
    b=Vector(base)
    flame_shape("chama_ext",FLAME,"#F2461C",(b.x,b.y+0.02,b.z-0.12*k),0.78*k,0,0.07*k,0.014,1.35,FLAME_TIPS)
    flame_shape("chama_med",FLAME,"#FF9A1F",(b.x,b.y-0.07*k,b.z-0.08*k),0.56*k,0,0.05*k,0.0,1.45,FLAME_TIPS)
    flame_shape("chama_int",FLAME,"#FFE27A",(b.x,b.y-0.13*k,b.z-0.04*k),0.32*k,0,0.035*k,0.0,1.6,FLAME_TIPS)
    # faúlhas
    for x,z,r in ((-0.42,0.95,0.035),(0.48,0.72,0.03),(0.3,1.18,0.025)): sphere("faulha",(b.x+x*k,b.y-0.05,b.z+z*k),(r,r,r),"#FFC23A",0,mat=flat("#FFC23A",1.6))
def flame_old(base,k=1.0):
    """Chama do Matchy: 3 camadas (laranja, amarelo, branco-quente) com línguas tortas."""
    b=Vector(base)
    for t,dx,s in ((-24,-0.16,0.7),(0,0,1.0),(26,0.17,0.75)): teardrop(f"ch_o{t}",b+Vector((dx*k,0,0.1*k)),0.27*k*s,0.62*k*s,"#FF5A1F",t,1.4)
    for t,dx,s in ((-14,-0.07,0.75),(10,0.06,1.0)): teardrop(f"ch_a{t}",b+Vector((dx*k,0,0.08*k)),0.18*k*s,0.42*k*s,"#FFB52E",t,1.5,dy=-0.12*k)
    teardrop("ch_w",b+Vector((0,0,0.06*k)),0.09*k,0.22*k,"#FFF2A8",4,1.6,dy=-0.2*k)

# ------------------------------------------------------------------ corpos
def body_standard(sk,shirt,shirt_sh,pants,hip_z=0.86,sh_z=1.56,w=0.32,belly=0.0,hunch=0.0,shoes="#2A2A2A",stripes=None,hood=None,lean=0.0,shorts=None,legs=None,grain=None):
    """Tronco (camisa), pernas e sapatos. Devolve pontos dos ombros e topo do tronco."""
    tz=(hip_z+sh_z)/2; h=(sh_z-hip_z)
    rbox("tronco",(lean,0,tz),(w,0.22,h/2+0.04),shirt,0.022,bevel=0.14,rot=(math.radians(hunch),0,0))
    if belly>0:
        sphere("barriga",(lean,-0.12-belly*0.12,tz-0.08),(w*0.95+belly*0.22,0.22+belly*0.26,h*0.45+belly*0.12),shirt,0.022)
        sphere("botao",(lean,-0.36-belly*0.38,tz-0.12),(0.025,0.012,0.025),"#E8D3A8",0.006)
    if stripes:
        for k in range(4):
            z=hip_z+0.12+k*0.13
            torus("risca",(lean,0,z),1,0.03,stripes,scale=(w*1.03,0.245,1),rot=(0,0,0))
    if hood:
        sphere("capuz",(lean,0.16,sh_z+0.02),(w*0.85,0.16,0.12),hood,0.02)
    if grain:   # veios de madeira no tronco (corpo de pau)
        for k,(x,z0,z1) in enumerate(((-0.14,hip_z+0.22,sh_z-0.2),(0.05,hip_z+0.3,sh_z-0.08),(0.18,hip_z+0.24,hip_z+0.5))):
            pts=[(x+0.025*math.sin(i*1.3+k),z0+(z1-z0)*i/6) for i in range(7)]
            cu=bpy.data.curves.new("veio",'CURVE'); cu.dimensions='3D'; sp=cu.splines.new('POLY'); sp.points.add(len(pts)-1)
            for i,(xx,zz) in enumerate(pts): sp.points[i].co=(xx+lean,-0.235,zz,1)
            cu.bevel_depth=0.009; cu.bevel_resolution=2
            o=bpy.data.objects.new("veio",cu); bpy.context.scene.collection.objects.link(o); o.data.materials.append(flat(grain)); _link(o)
    # pernas (calças) ou calções + pernas à vista
    for s in (-1,1):
        a=(s*w*0.5+lean,0,hip_z); b=(s*w*0.55,-0.02,0.12)
        if shorts:
            knee=Vector(a).lerp(Vector(b),0.42)
            limb(f"perna{s}",a,b,0.055,legs or WOOD,0.016)
            cyl(f"calcao{s}",(a[0],a[1],hip_z+0.04),(knee.x*1.06,knee.y,knee.z),0.135,shorts,0.022,r2=0.15)
        else:
            limb(f"perna{s}",a,b,0.075,pants,0.018)
        shoe(f"sapato{s}",(b[0],b[1],0.0),shoes,1.0,dx=s*0.02)
    if shorts:
        rbox("calcoes",(lean,0,hip_z+0.02),(w*1.02,0.235,0.13),shorts,0.022,bevel=0.1)
        rbox("cos",(lean,0,hip_z+0.14),(w*1.04,0.245,0.03),"#D9661E",0.015,bevel=0.025)
    shL=Vector((-w-0.02+lean,0,sh_z-0.08)); shR=Vector((w+0.02+lean,0,sh_z-0.08))
    return shL,shR,Vector((lean,0,sh_z))
def arm(name,sh,hand_p,col,skin,r=0.06,bend=(0,-1,0),elbow_out=0.0,fist=False,point=None,hand_dir=None,sleeve_end=None):
    sh=Vector(sh); hp=Vector(hand_p); mid=(sh+hp)/2
    L=(hp-sh).length; seg=0.36
    off=math.sqrt(max(0.0,seg*seg-(L/2)**2))
    el=mid+Vector(bend).normalized()*off*0.9+Vector((elbow_out,0,0))
    limb(name+"_sup",sh,el,r,col,0.016); limb(name+"_ant",el,hp,r*0.9,col,0.016)
    d=Vector(hand_dir) if hand_dir else (hp-el).normalized()
    hand(name+"_mao",hp+d*0.04,skin,d,fist=fist,point=point)
    return el

# ------------------------------------------------------------------ PERSONAGENS
def matchy():
    """MATCHY — o pavio curto. Cabeça de fósforo vermelha, chama que cresce com a raiva, mãos na cintura."""
    WD="#B9783F"   # madeira mais escura do que o pescoço
    shL,shR,top=body_standard(WOOD,WD,"#9A6232",None,w=0.3,shorts="#FF8A1F",legs=WOOD,grain="#8E5A2B")
    # o pescoço É o pau do fósforo
    stick_neck(top,(0,0,2.1),0.075)
    hc=(0,0,2.5); r=(0.42,0.4,0.5)
    sphere("cabeca",hc,r,"#E3402F",0.03)
    flame((0,0,2.88),1.0)
    # cara: "estou calmíssimo" (sorriso forçado + veia)
    for s in (-1,1):
        p,n=surf(hc,r,s*24,6,-0.05); eye(f"olho{s}",p,n,0.12,0.15,look=(0,0),lid=0.25,skin="#E3402F")
        bp,bn=surf(hc,r,s*24,30,0.0); brow(f"sobr{s}",bp,bn,0.13,s*-22,th=0.035)
    p,n=surf(hc,r,0,-28,0.0)
    T=[(-1,0.2),(1,0.2),(0.85,-0.22),(-0.85,-0.22)]
    curve("boca_f",T,"#FFFFFF",p+n*0.006,n,fill=True,scale=0.17)
    curve("boca_l",T+[T[0]],K,p+n*0.008,n,0.016,scale=0.17)
    curve("boca_m",[(-0.95,0),(0.95,0)],K,p+n*0.009,n,0.01,scale=0.17)
    for k in (-0.45,0,0.45): curve(f"dente{k}",[(k,0.2),(k,-0.2)],K,p+n*0.009,n,0.009,scale=0.17)
    vp,vn=surf(hc,r,-32,38,0.01)
    curve("veia",[(-1,0),(1,0)],"#FFD0C8",vp,vn,0.016,scale=0.07); curve("veia2",[(0,-1),(0,1)],"#FFD0C8",vp,vn,0.016,scale=0.07)
    # mãos na cintura (mania: injustiçado)
    for s,sh in ((-1,shL),(1,shR)):
        arm(f"braco{s}",sh,(s*0.38,-0.05,1.0),WD,WOOD,bend=(s,0.2,0),fist=True)
    return dict(nome="MATCHY",pt="Fósforo",bg="#FFE1CF",frase="\"I'm totally calm. This is my calm face.\"",
                traits=["Pavio curto: explode por tudo","A chama cresce com a raiva","Mãos na cintura quando injustiçado"])

def olive():
    """OLIVE — a sarcástica tranquila. Cabeça de azeitona brilhante, pimento vermelho como boina, braços cruzados."""
    shL,shR,top=body_standard(WOOD,"#F4F1E8","#D9D3C2","#2D4B7A",w=0.28,stripes="#2D4B7A")
    stick_neck(top,(0,0,2.05),0.065)
    hc=(0,0,2.42); r=(0.4,0.37,0.5)
    sphere("cabeca",hc,r,"#7FA03A",0.03)
    sphere("brilho",(-0.18,-0.28,2.68),(0.09,0.03,0.16),"#E2F0B8",0,mat=flat("#E2F0B8"))
    # pimento = boina (inclinada, com pé)
    sphere("pimento",(0.08,0.0,2.9),(0.3,0.28,0.1),"#D9342B",0.025)
    cyl("pe_pimento",(0.08,0,2.98),(0.12,0,3.08),0.025,"#4E7A26",0.01)
    # cara: pálpebras a meio, olhar de lado, sorriso de lado
    for s in (-1,1):
        p,n=surf(hc,r,s*25,8,-0.05); eye(f"olho{s}",p,n,0.115,0.14,look=(0.6,-0.1),lid=0.55,skin="#7FA03A")
        bp,bn=surf(hc,r,s*25,28,0.0); brow(f"sobr{s}",bp,bn,0.12,(8 if s<0 else -2),th=0.026,arch=0.1)
    p,n=surf(hc,r,8,-26,0.0)
    curve("boca",[(-1,0),(0,-0.04),(0.7,0.1),(1,0.28)],K,p,n,0.022,scale=0.17)
    for s in (-1,1):
        p,n=surf(hc,r,s*55,-12,0.0); curve(f"corar{s}",[(-1,0),(1,0)],"#C8DE8A",p,n,0.03,scale=0.06)
    # braços cruzados
    arm("bracoE",shL,(0.18,-0.32,1.3),"#F4F1E8",WOOD,bend=(-1,-0.6,-0.2),fist=True)
    arm("bracoD",shR,(-0.2,-0.36,1.36),"#F4F1E8",WOOD,bend=(1,-0.6,-0.2),fist=True)
    return dict(nome="OLIVE",pt="Azeitona",bg="#E6F0CF",frase="\"Wow. Bold choice. Wrong, but bold.\"",
                traits=["Calma, seca e sarcástica","A voz da razão do grupo","Ajeita a boina antes de falar"])

def grandpa():
    """GRANDPA STICK — sabedoria duvidosa. Boné, óculos redondos, bigode, casaco de malha, bengala, ligeiramente curvado."""
    shL,shR,top=body_standard(WOOD,"#8A5A3C","#6B4229","#55524B",w=0.3,hunch=10,lean=0.04)
    for k in range(3): sphere("botao",(0.04,-0.25,1.0+k*0.17),(0.028,0.014,0.028),"#E8D3A8",0.006)
    stick_neck(top,(0.06,-0.04,2.0),0.065)
    hc=(0.07,-0.06,2.38); r=(0.4,0.37,0.42)
    sphere("cabeca",hc,r,"#F3D9B5",0.03)
    # boné achatado com pala
    sphere("bone",(0.07,0.0,2.66),(0.42,0.42,0.17),"#6E6A5E",0.025)
    sphere("pala",(0.07,-0.36,2.6),(0.3,0.16,0.035),"#5A564C",0.02)
    for s in (-1,1): sphere(f"orelha{s}",(0.07+s*0.4,0.0,2.38),(0.07,0.05,0.1),"#F3D9B5",0.015)
    # olhos com óculos redondos, sobrancelhas brancas fartas, bigode
    for s in (-1,1):
        p,n=surf(hc,r,s*24,4,-0.04); eye(f"olho{s}",p,n,0.09,0.09,look=(0,0.1),lid=0.4,skin="#F3D9B5")
        gp,gn=surf(hc,r,s*24,4,0.03)
        o=torus(f"oculos{s}",gp,0.12,0.012,K,mat=flat(K)); o.rotation_mode='QUATERNION'; o.rotation_quaternion=gn.to_track_quat('Z','Y')
        bp,bn=surf(hc,r,s*26,26,0.02)
        for k in range(3): sphere(f"sobr{s}{k}",bp+Vector((s*(k-1)*0.05,0,0.01*k)),(0.05,0.03,0.035),"#F5F5F5",0.01)
    p,n=surf(hc,r,0,4,0.02); cyl("ponte",p+Vector((-0.06,0,0)),p+Vector((0.06,0,0)),0.01,K,0,mat=flat(K))
    for s in (-1,1):
        p,n=surf(hc,r,s*15,-22,0.0); sphere(f"bigode{s}",p+n*0.03,(0.15,0.07,0.07),"#F5F5F5",0.015)
    p,n=surf(hc,r,0,-8,0.02); sphere("nariz",p,(0.08,0.07,0.07),"#E8BF95",0.015)
    p,n=surf(hc,r,0,-40,0.0); curve("boca",[(-1,0.1),(0,-0.12),(1,0.1)],K,p,n,0.02,scale=0.12)
    # bengala + dedo no ar ("Back in my day…")
    el=arm("bracoE",shL,(-0.55,-0.25,0.95),"#8A5A3C","#F3D9B5",bend=(-1,0.3,0.2),fist=True)
    cyl("bengala",(-0.55,-0.28,0.95),(-0.62,-0.32,0.02),0.03,"#4A2C14",0.012)
    bpy.ops.mesh.primitive_torus_add(location=(-0.48,-0.25,1.0),major_radius=0.08,minor_radius=0.03,rotation=(math.radians(90),0,0),major_segments=32,minor_segments=10)
    o=bpy.context.object; _link(o); o.data.materials.append(toon("#4A2C14"))
    arm("bracoD",shR,(0.5,-0.3,1.95),"#8A5A3C","#F3D9B5",bend=(1,0,-0.6),point=0,hand_dir=(0,0,1))
    return dict(nome="GRANDPA STICK",pt="Avô",bg="#F3EADB",frase="\"Back in my day, we didn't have Wi-Fi. We had sticks.\"",
                traits=["Histórias 'do meu tempo'","Esperto quando ninguém espera","Fala com o StickBot como se fosse um rádio"])

def gus():
    """GASSY GUS — o enjoado. Barrigão, cara amarelada, bochechas verdes, suor, nuvens verdes a sair."""
    shL,shR,top=body_standard(WOOD,"#7E8B4A","#61703A","#5A4A3A",w=0.33,belly=0.75)
    stick_neck(top,(0,0,2.02),0.065)
    hc=(0,0,2.42); r=(0.44,0.4,0.42)
    sphere("cabeca",hc,r,"#E4D79A",0.03)
    sphere("enjoo",(0,-0.08,2.25),(0.38,0.32,0.18),"#CBD98A",0,mat=toon("#CBD98A",False))   # tom esverdeado no queixo
    for s in (-1,1):
        p,n=surf(hc,r,s*24,8,-0.05); eye(f"olho{s}",p,n,0.12,0.15,look=(s*-0.2,0.3),lid=0.15,skin="#E4D79A",pup=0.8)
        bp,bn=surf(hc,r,s*24,32,0.0); brow(f"sobr{s}",bp,bn,0.12,s*18,th=0.03,arch=0.15)
        cp,cn=surf(hc,r,s*48,-16,0.0); sphere(f"bochecha{s}",cp,(0.1,0.05,0.07),"#9FBF5A",0.01)
    p,n=surf(hc,r,0,-26,0.0)
    curve("boca",[(-1,0),(-0.5,0.18),(0,-0.06),(0.5,0.18),(1,0)],K,p,n,0.022,scale=0.18)
    # gotas de suor
    for s,(az,el) in ((-1,(-62,30)),(1,(58,42))):
        p,n=surf(hc,r,az,el,0.03); sphere(f"suor{s}",p,(0.05,0.04,0.07),"#9FD8FF",0.008,mat=toon("#9FD8FF",True))
    # mãos na barriga
    arm("bracoE",shL,(-0.22,-0.62,1.1),"#7E8B4A","#F2C98E",bend=(-1,0,-0.3),hand_dir=(0.6,-0.2,-0.4))
    arm("bracoD",shR,(0.24,-0.6,1.25),"#7E8B4A","#F2C98E",bend=(1,0,-0.3),hand_dir=(-0.6,-0.2,-0.4))
    # nuvens verdes (cartoon, nunca nojento)
    for k,(x,y,z,s) in enumerate(((-0.62,0.3,0.55,0.2),(-0.82,0.35,0.78,0.15),(0.66,0.35,0.6,0.17),(-0.7,0.3,0.36,0.14))):
        sphere(f"nuvem{k}",(x,y,z),(s,s*0.9,s*0.85),"#C6E27E",0.02); sphere(f"nuvemb{k}",(x+s*0.6,y,z+s*0.2),(s*0.7,s*0.7,s*0.65),"#C6E27E",0.02)
    return dict(nome="GASSY GUS",pt="O Bufas",bg="#EEF0D6",frase="\"Nobody panic... but I ate the gas station burrito.\"",
                traits=["Sempre enjoado e a suar","O gás sai no pior momento","Lê os ingredientes de tudo"])

def stickbot():
    """STICKBOT — o assistente literal. Cabeça-ecrã arredondada, viseira com LEDs, antena, pescoço metálico."""
    shL,shR,top=body_standard("#B9C3D0","#E8ECF2","#C3CAD6","#3E4A5C",w=0.31)
    # circuitos no peito (LED azul)
    for (a,b) in (((-0.12,-0.24,1.35),(0.02,-0.24,1.35)),((0.02,-0.24,1.35),(0.02,-0.24,1.2)),((0.02,-0.24,1.2),(0.14,-0.24,1.2))):
        cyl("circuito",a,b,0.012,"#34C6FF",0,mat=flat("#34C6FF",1.5))
    sphere("led_peito",(0.15,-0.245,1.2),(0.03,0.015,0.03),"#34C6FF",0,mat=flat("#34C6FF",1.6))
    stick_neck(top,(0,0,2.0),0.07,metal=True)
    hc=(0,0,2.42)
    rbox("cabeca",hc,(0.46,0.36,0.4),"#C9D2DD",0.03,bevel=0.2)
    rbox("viseira",(0,-0.3,2.42),(0.36,0.08,0.22),"#14202E",0.015,bevel=0.12)
    # olhos LED felizes (^ ^) e boca de barras
    for s in (-1,1):
        curve(f"led{s}",[(-1,-0.4),(0,0.5),(1,-0.4)],"#34E7FF",(s*0.16,-0.395,2.47),(0,-1,0),0.03,scale=0.08)
    for k,h in enumerate((0.03,0.06,0.09,0.06,0.03)):
        cyl(f"barra{k}",(-0.12+k*0.06,-0.395,2.33-h/2),(-0.12+k*0.06,-0.395,2.33+h/2),0.014,"#34E7FF",0,mat=flat("#34E7FF",1.6))
    for s in (-1,1): cyl(f"orelha{s}",(s*0.46,0,2.42),(s*0.56,0,2.42),0.12,"#9AA6B5",0.015)
    cyl("antena",(0,0,2.82),(0,0,3.12),0.018,"#55524B",0.008)
    sphere("antena_bola",(0,0,3.16),(0.06,0.06,0.06),"#FF4F5E",0.012,mat=flat("#FF4F5E",1.4))
    # a acenar, sempre prestável
    arm("bracoE",shL,(-0.42,-0.05,0.95),"#E8ECF2","#B9C3D0",bend=(-1,0.2,0))
    arm("bracoD",shR,(0.62,-0.18,2.1),"#E8ECF2","#B9C3D0",bend=(1,0,-0.5),hand_dir=(0.2,0,1))
    return dict(nome="STICKBOT",pt="Palito IA",bg="#E3EEF8",frase="\"Processing... Done! I have made it worse by 400%.\"",
                traits=["Leva tudo à letra","Mede tudo em percentagens","A antena pisca quando 'pensa'"])

def lagzilla():
    """LAGZILLA — o eterno online. Cabelo despenteado, headset verde com micro, olheiras, hoodie roxo, comando e lata."""
    shL,shR,top=body_standard(WOOD,"#4B2E83","#35205E","#2C2C36",w=0.3,hunch=14,hood="#3A2368",shoes="#39FF7A")
    for s in (-1,1): cyl(f"cordao{s}",(s*0.08,-0.25,1.5),(s*0.09,-0.27,1.28),0.012,"#F4F1E8",0,mat=flat("#F4F1E8"))
    stick_neck(top,(0,-0.05,1.98),0.065)
    hc=(0,-0.08,2.36); r=(0.4,0.37,0.42)
    sphere("cabeca",hc,r,"#F1D2A2",0.03)
    for k,(x,z,s,a) in enumerate(((-0.25,2.72,0.16,-30),(-0.08,2.8,0.18,-5),(0.12,2.79,0.17,15),(0.28,2.68,0.14,40),(0.0,2.68,0.3,0))):
        bpy.ops.mesh.primitive_cone_add(vertices=20,radius1=s*0.8,radius2=0.0,depth=s*1.8,location=(x,-0.06,z),rotation=(0,math.radians(a),0))
        o=bpy.context.object; o.name=f"cabelo{k}"; _link(o); _finish(o,"#2A1B12",0.015)
    sphere("cabelo_base",(0,-0.04,2.62),(0.4,0.38,0.2),"#2A1B12",0.02)
    # headset
    torus("headset_arco",(0,-0.06,2.5),0.43,0.03,K,rot=(math.radians(90),0,0),scale=(1,1,1),mat=toon("#222222"))
    for s in (-1,1): rbox(f"auscultador{s}",(s*0.43,-0.06,2.35),(0.07,0.12,0.15),"#39FF7A",0.015,bevel=0.05)
    cyl("micro",(-0.43,-0.12,2.3),(-0.18,-0.42,2.18),0.014,"#222222",0.006); sphere("micro_ponta",(-0.17,-0.43,2.18),(0.035,0.035,0.035),"#222222",0.006)
    # cara: olhos raiados com olheiras, sorriso "GG"
    for s in (-1,1):
        p,n=surf(hc,r,s*24,6,-0.05); eye(f"olho{s}",p,n,0.12,0.14,look=(0.1,0),lid=0.35,bloodshot=True,bags=True,skin="#F1D2A2")
        bp,bn=surf(hc,r,s*24,28,0.0); brow(f"sobr{s}",bp,bn,0.12,s*-6,th=0.026)
    p,n=surf(hc,r,4,-26,0.0)
    curve("boca",[(-1,0.25),(-0.6,-0.05),(0,-0.15),(0.6,-0.05),(1,0.25),(0,0.05),(-1,0.25)],"#3A1A16",p,n,fill=True,scale=0.16)
    curve("boca_l",[(-1,0.25),(-0.6,-0.05),(0,-0.15),(0.6,-0.05),(1,0.25)],K,p+n*0.002,n,0.018,scale=0.16)
    # comando numa mão, lata de energético na outra
    arm("bracoE",shL,(-0.25,-0.45,1.25),"#4B2E83","#F1D2A2",bend=(-1,0,-0.3),fist=True)
    rbox("comando",(-0.05,-0.52,1.25),(0.2,0.07,0.08),"#2B2B2B",0.012,bevel=0.05)
    for k,(dx,c) in enumerate(((0.08,"#FF4F5E"),(0.13,"#4CD964"))): sphere(f"botao{k}",(-0.05+dx,-0.59,1.27),(0.022,0.01,0.022),c,0,mat=flat(c,1.2))
    arm("bracoD",shR,(0.45,-0.3,1.55),"#4B2E83","#F1D2A2",bend=(1,0,-0.6),fist=True)
    cyl("lata",(0.47,-0.36,1.5),(0.47,-0.36,1.78),0.065,"#39FF7A",0.012)
    torus("lata_topo",(0.47,-0.36,1.78),0.055,0.012,"#C0C0C0",mat=toon("#C0C0C0"))
    return dict(nome="LAGZILLA",pt="Gamer",bg="#EAE2F7",frase="\"Real life is so laggy. Where's the respawn button?\"",
                traits=["Vive em modo jogo","Não dorme: olheiras permanentes","Culpa o lag de tudo"])

def lexi():
    """LEXI LIKES — o conteúdo ambulante. Cabelo loiro volumoso, óculos de sol, beicinho, anel de luz, telemóvel, selo azul."""
    shL,shR,top=body_standard(WOOD,"#FF7EB6","#E35A98","#F4F1E8",w=0.27,shoes="#FF7EB6")
    stick_neck(top,(0,0,2.04),0.06)
    hc=(0,0,2.42); r=(0.39,0.36,0.42)
    sphere("cabeca",hc,r,"#F2CE98",0.03)
    # cabelo volumoso (caracóis)
    for k,(x,y,z,s) in enumerate(((-0.3,0.06,2.7,0.24),(0.0,0.04,2.82,0.27),(0.3,0.06,2.7,0.24),(-0.42,0.1,2.42,0.2),(0.42,0.1,2.42,0.2),(-0.4,0.12,2.15,0.17),(0.4,0.12,2.15,0.17),(0,0.18,2.5,0.4))):
        sphere(f"cabelo{k}",(x,y,z),(s,s,s),"#F4C84A",0.02)
    sphere("madeixa",(0.16,-0.24,2.72),(0.22,0.1,0.08),"#F4C84A",0.015)
    # óculos de sol
    for s in (-1,1):
        p,n=surf(hc,r,s*24,6,0.02)
        o=rbox(f"lente{s}",p,(0.13,0.03,0.085),"#111111",0.012,bevel=0.06); o.rotation_mode='QUATERNION'; o.rotation_quaternion=n.to_track_quat('Y','Z')
        sphere(f"reflexo{s}",p+n*0.035+Vector((-0.05,0,0.03)),(0.035,0.01,0.015),"#FFFFFF",0,mat=flat("#FFFFFF"))
    p,n=surf(hc,r,0,6,0.03); cyl("ponte",p+Vector((-0.06,0,0)),p+Vector((0.06,0,0)),0.012,"#111111",0,mat=flat("#111111"))
    # beicinho (lábios rosa)
    p,n=surf(hc,r,0,-30,0.01); sphere("labio_sup",p+Vector((0,0,0.025)),(0.09,0.05,0.035),"#E0566A",0.01); sphere("labio_inf",p+Vector((0,0,-0.03)),(0.08,0.05,0.035),"#E0566A",0.01)
    for s in (-1,1):
        cp,cn=surf(hc,r,s*50,-14,0.0); sphere(f"blush{s}",cp,(0.08,0.03,0.04),"#FF8FA3",0,mat=flat("#FF8FA3"))
    # anel de luz atrás da cabeça (liga sozinho quando há drama)
    torus("anel_luz",(0,0.45,2.45),0.62,0.05,"#FFFFFF",rot=(math.radians(90),0,0),mat=flat("#FFF6D8",2.0))
    # selo de verificado a flutuar
    bpy.ops.mesh.primitive_cylinder_add(vertices=16,radius=0.11,depth=0.03,location=(0.5,-0.1,2.9),rotation=(math.radians(90),0,0))
    o=bpy.context.object; _link(_finish(o,"#1D9BF0",0.012))
    curve("visto",[(-0.6,0),(-0.15,-0.45),(0.7,0.5)],"#FFFFFF",(0.5,-0.13,2.9),(0,-1,0),0.016,scale=0.06)
    # selfie: telemóvel na mão erguida
    arm("bracoD",shR,(0.55,-0.5,2.15),"#FF7EB6","#F2CE98",bend=(1,0,-0.4),fist=True)
    rbox("telemovel",(0.5,-0.58,2.3),(0.075,0.015,0.14),"#222222",0.01,bevel=0.03,rot=(0,math.radians(-15),0))
    sphere("camara",(0.52,-0.6,2.4),(0.015,0.008,0.015),"#4AAFFF",0,mat=flat("#4AAFFF",1.5))
    arm("bracoE",shL,(-0.36,-0.12,0.98),"#FF7EB6","#F2CE98",bend=(-1,0.3,0))
    return dict(nome="LEXI LIKES",pt="Influencer",bg="#FCE4EF",frase="\"Oh my gosh, you guys! Do that again, but for the content!\"",
                traits=["Tudo é conteúdo","O anel de luz liga-se no drama","Selfies em emergências"])

CAST=dict(matchy=matchy,olive=olive,grandpa=grandpa,gus=gus,stickbot=stickbot,lagzilla=lagzilla,lexi=lexi)

# ------------------------------------------------------------------ estúdio (cartão de personagem)
def studio(bg,res=(1080,1920),cam_dist=8.0,target=(0,0,1.65),yaw=14,lens=55,ortho=None):
    sc=bpy.context.scene; sc.render.engine="BLENDER_EEVEE"
    sc.render.resolution_x,sc.render.resolution_y=res; sc.view_settings.view_transform="Standard"
    try: sc.eevee.taa_render_samples=32
    except Exception: pass
    w=bpy.data.worlds.new("W"); w.color=hx(bg)[:3]; sc.world=w
    # chão + fundo curvo (ciclorama) com a cor da personagem
    bpy.ops.mesh.primitive_plane_add(size=40,location=(0,4,0)); fl=bpy.context.object; fl.data.materials.append(toon(bg,False))
    bpy.ops.mesh.primitive_plane_add(size=40,location=(0,6,10),rotation=(math.radians(90),0,0)); wl=bpy.context.object; wl.data.materials.append(flat(bg))
    bpy.ops.object.light_add(type='SUN',rotation=(math.radians(52),0,math.radians(-28))); L=bpy.context.object; L.data.energy=4.5
    try: L.data.angle=math.radians(3)
    except Exception: pass
    cam=bpy.data.objects.new("cam",bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera=cam
    cam.data.lens=lens
    t=Vector(target); yawr=math.radians(yaw)
    cam.location=t+Vector((math.sin(yawr)*cam_dist,-math.cos(yawr)*cam_dist,0.35))
    cam.rotation_mode='QUATERNION'; cam.rotation_quaternion=(t-cam.location).to_track_quat('-Z','Y')
    if ortho: cam.data.type='ORTHO'; cam.data.ortho_scale=ortho
    return cam

def build(name,x=0.0,yaw=0.0):
    root=bpy.data.objects.new(name+"_root",None); bpy.context.scene.collection.objects.link(root); ROOT[0]=root
    info=CAST[name]()
    root.location=(x,0,0); root.rotation_euler=(0,0,math.radians(yaw)); ROOT[0]=None
    return info

if __name__=="__main__":
    args=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else sys.argv[1:]
    who=args[0]; out=args[1]; os.makedirs(out,exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if who=="elenco":
        names=list(CAST); info=None
        for i,n in enumerate(names): build(n,(i-3)*1.35,0)
        studio("#F6E9C9",res=(1920,1080),cam_dist=20,target=(0,0,1.55),yaw=0,lens=50)
        bpy.context.scene.render.filepath=os.path.join(out,"elenco.png"); bpy.ops.render.render(write_still=True)
    else:
        info=build(who,0,-12)
        studio(info["bg"],cam_dist=7.6,target=(0,0,1.7),yaw=10,lens=58)
        bpy.context.scene.render.filepath=os.path.join(out,f"{who}_3d.png"); bpy.ops.render.render(write_still=True)
        import json; json.dump(info,open(os.path.join(out,f"{who}.json"),"w"),ensure_ascii=False)
    print("OK",who)
