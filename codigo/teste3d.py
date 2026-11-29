# Teste técnico 3D (toon / cel-shading) — Gus numa sala de aula 3D simples. Só para avaliação, não é produção.
import bpy, math, sys
OUT=sys.argv[sys.argv.index("--")+1] if "--" in sys.argv else "/home/claude/work/teste3d/t3d.png"
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.render.engine="BLENDER_EEVEE"
sc.render.resolution_x=1080; sc.render.resolution_y=1920
sc.view_settings.view_transform="Standard"
def hx(c):
    c=c.lstrip('#'); r,g,b=(int(c[i:i+2],16)/255 for i in (0,2,4))
    f=lambda u: u/12.92 if u<=0.04045 else ((u+0.055)/1.055)**2.4
    return (f(r),f(g),f(b),1)
TOON={}
def toon(col):
    if col in TOON: return TOON[col]
    m=bpy.data.materials.new("t"+col); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; Lk=nt.links
    for n in list(N):
        if n.type!='OUTPUT_MATERIAL': N.remove(n)
    d=N.new("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value=(1,1,1,1)
    s2r=N.new("ShaderNodeShaderToRGB"); ramp=N.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation='CONSTANT'
    e=ramp.color_ramp.elements; e[0].position=0.0; e[0].color=tuple(x*0.62 for x in hx(col)[:3])+(1,)
    e[1].position=0.35; e[1].color=hx(col)
    e3=ramp.color_ramp.elements.new(0.85); e3.color=tuple(min(1,x*1.15+0.05) for x in hx(col)[:3])+(1,)
    em=N.new("ShaderNodeEmission")
    Lk.new(d.outputs[0],s2r.inputs[0]); Lk.new(s2r.outputs[0],ramp.inputs[0]); Lk.new(ramp.outputs[0],em.inputs[0])
    Lk.new(em.outputs[0],N["Material Output"].inputs[0]); TOON[col]=m; return m
OUTL=bpy.data.materials.new("outline"); OUTL.use_nodes=True; nt=OUTL.node_tree
for n in list(nt.nodes):
    if n.type!='OUTPUT_MATERIAL': nt.nodes.remove(n)
em=nt.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value=hx("#1E1A18"); nt.links.new(em.outputs[0],nt.nodes["Material Output"].inputs[0])
OUTL.use_backface_culling=True
def finish(o,col,outline=0.03):
    o.data.materials.append(toon(col)); o.data.materials.append(OUTL)
    for p in o.data.polygons: p.use_smooth=True
    if outline:
        md=o.modifiers.new("contorno","SOLIDIFY"); md.thickness=outline; md.offset=1; md.use_flip_normals=True; md.material_offset=1
    return o
def sphere(name,loc,scale,col,outline=0.035):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,location=loc); o=bpy.context.object; o.name=name; o.scale=scale; return finish(o,col,outline)
def cyl(name,loc,r,d,col,rot=(0,0,0),outline=0.03):
    bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=r,depth=d,location=loc,rotation=rot); o=bpy.context.object; o.name=name; return finish(o,col,outline)
def box(name,loc,size,col,outline=0.02):
    bpy.ops.mesh.primitive_cube_add(location=loc); o=bpy.context.object; o.name=name; o.scale=size; return finish(o,col,outline)
def capsule(name,a,b,r,col):
    import mathutils
    A,B=mathutils.Vector(a),mathutils.Vector(b); v=B-A; mid=(A+B)/2
    o=cyl(name,mid,r,v.length,col); o.rotation_mode='QUATERNION'; o.rotation_quaternion=v.to_track_quat('Z','Y')
    sphere(name+"_j1",A,(r,r,r),col,0.02); sphere(name+"_j2",B,(r,r,r),col,0.02); return o
# --- sala de aula 3D
box("chao",(0,0,-0.05),(6,6,0.05),"#C8915C",0)
box("parede",(0,3,3),(6,0.05,3),"#F3E6C8",0)
box("lambrim",(0,2.94,0.6),(6,0.04,0.6),"#8FC1AE",0.01)
box("quadro_moldura",(0.4,2.9,3.3),(1.9,0.05,1.05),"#8A5A3C",0.02)
box("quadro",(0.4,2.86,3.3),(1.75,0.03,0.92),"#2F5D4A",0)
bpy.ops.object.text_add(location=(0.4,2.8,3.85),rotation=(math.radians(90),0,0)); t=bpy.context.object; t.data.body="FINAL EXAM"; t.data.size=0.42; t.data.align_x='CENTER'
t.data.materials.append(toon("#F4F1E8"))
box("janela",(-2.4,2.92,3.3),(0.55,0.04,0.8),"#9ED7FF",0.03)
# carteira
for x in (-0.45,0.45):
    for y in (-0.35,0.35): cyl("perna",(x,y,0.35),0.04,0.7,"#8C8A82")
box("assento",(0,0,0.72),(0.55,0.45,0.05),"#4A80CC",0.02)
box("costas",(0,0.42,1.25),(0.55,0.04,0.35),"#3F6FB5",0.02)
box("tampo",(-0.75,-0.1,1.0),(0.35,0.4,0.035),"#C9763A",0.02)
# --- GUS (proporções da Bíblia: cabeça grande, pescoço de palito, barriga)
G=(0,0,0)
sphere("barriga",(0,-0.05,1.15),(0.55,0.5,0.5),"#7E8B4A")
cyl("pescoco",(0,0,1.75),0.08,0.5,"#F2C98E")
sphere("cabeca",(0,0,2.45),(0.72,0.62,0.66),"#E4D79A",0.04)
for s in (-1,1):
    sphere("olho",(s*0.26,-0.52,2.55),(0.19,0.08,0.22),"#FFFFFF",0.02)
    sphere("pupila",(s*0.26,-0.6,2.53),(0.07,0.03,0.08),"#1E1A18",0)
    sphere("bochecha",(s*0.5,-0.42,2.22),(0.14,0.06,0.1),"#9FBF5A",0.015)
    capsule("braco",(s*0.52,0,1.45),(s*0.4,-0.45,1.15),0.09,"#7E8B4A")
    sphere("mao",(s*0.38,-0.5,1.12),(0.1,0.1,0.1),"#F2C98E",0.02)
    capsule("coxa",(s*0.22,-0.1,0.8),(s*0.25,-0.55,0.78),0.11,"#5A4A3A")
    capsule("canela",(s*0.25,-0.55,0.78),(s*0.25,-0.6,0.12),0.1,"#5A4A3A")
    sphere("sapato",(s*0.25,-0.72,0.08),(0.14,0.22,0.08),"#2A2A2A",0.02)
bpy.ops.mesh.primitive_torus_add(location=(0,-0.6,2.2),major_radius=0.14,minor_radius=0.025,rotation=(math.radians(90),0,0)); m_=bpy.context.object; m_.scale=(1,0.45,1); m_.data.materials.append(toon("#1E1A18"))
# --- luz e câmara (3/4, como numa série de animação)
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(50),math.radians(15),math.radians(-35))); bpy.context.object.data.energy=4
cam=bpy.data.objects.new("cam",bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera=cam
cam.data.lens=40; cam.location=(1.6,-6.6,2.6); cam.rotation_euler=(math.radians(86),0,math.radians(13))
w=bpy.data.worlds.new("W"); w.color=(0.9,0.88,0.82); sc.world=w
sc.render.filepath=OUT; bpy.ops.render.render(write_still=True); print("OK")
