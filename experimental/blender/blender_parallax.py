# Palitoons — parallax 2.5D no Blender a partir de PNGs (camadas 2D).
# Os desenhos continuam 2D (rig.py / rig_plus.py); o Blender só os põe em profundidade,
# move a câmara e dá desfoque/neblina. Nada de modelos 3D.
#
# Uso (Blender 5.3, sem abrir a janela):
#   blender -b -P blender_parallax.py -- --config cena.json
#   blender -b -P blender_parallax.py -- --config cena.json --preview      (50% da resolução, para testar)
#   blender -b -P blender_parallax.py -- --config cena.json --so-blend     (só cria o .blend, não renderiza)
#
# cena.json (caminhos relativos à pasta do .json):
# {
#   "saida": "render/S07_parallax",          pasta de saída
#   "formato": "mp4",                        "mp4" (H.264) ou "png" (sequência)
#   "fps": 30, "duracao": 4.0,               segundos
#   "motor": "EEVEE",                        "EEVEE" (rápido no PC) ou "CYCLES" (CPU)
#   "camara": {
#     "zoom": [1.0, 1.04],                   zoom no início e no fim (regra: máx. 1.05)
#     "zoom_tipo": "dolly",                  "dolly" = câmara avança (dá paralaxe) | "lente" = zoom ótico
#     "pan_px": [[0,0],[40,-20]],            deslocação da câmara em px (no plano de foco), início e fim
#     "suavizar": true,                      entrada/saída suave
#     "foco": "personagens",                 camada onde fica o foco
#     "desfoque": 4.0                        f-stop (menor = mais desfoque; 0 = sem desfoque)
#   },
#   "neblina": {"cor": "#CDEBE3", "forca": 0.18},   as camadas mais longe ficam mais "lavadas"
#   "camadas": [                              do fundo para a frente
#     {"nome": "parede", "ficheiro": "camadas/parede.png", "prof": 9.0},
#     {"nome": "chao", "ficheiro": "camadas/chao.png", "prof": 6.0},
#     {"nome": "personagens", "ficheiro": "camadas/personagens/f0001.png", "prof": 5.0, "sequencia": true},
#     {"nome": "frente", "ficheiro": "camadas/frente.png", "prof": 3.2}
#   ]
# }
# "prof" = distância à câmara (metros). Cada PNG de 1080x1920 enche o quadro exatamente no fotograma 0;
# PNGs maiores (pintados com margem) prolongam-se para fora do quadro. O script avisa se o movimento
# da câmara deixar ver a borda de alguma camada opaca ("cobrir": true por defeito no fundo).
import bpy, sys, os, json, math, shutil, subprocess

W, H = 1080, 1920
MAX_ZOOM = 1.05            # regra Palitoons (23/11/2026): zooms pequenos, máx. 5%

def args():
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    o = {"config": None, "preview": "--preview" in a, "so_blend": "--so-blend" in a, "sem_limite": "--sem-limite" in a}
    if "--config" in a: o["config"] = a[a.index("--config") + 1]
    if not o["config"]: sys.exit("Falta --config cena.json")
    return o

def hex2rgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

def srgb2lin(c):
    return tuple((x / 12.92) if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)

def png_size(path):
    import struct
    with open(path, "rb") as f:
        h = f.read(24)
    if h[:8] == b"\x89PNG\r\n\x1a\n": return struct.unpack(">II", h[16:24])
    return None

def alpha_bbox(img):
    """Caixa (px, origem no canto superior esquerdo) da parte visível de um PNG com transparência."""
    try:
        import numpy as np
        w, h = img.size
        a = np.empty(w * h * 4, dtype=np.float32); img.pixels.foreach_get(a)
        al = a.reshape(h, w, 4)[::-1, :, 3] > 0.05
        ys, xs = np.nonzero(al)
        if len(xs) == 0 or (al.all()): return None
        return (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max()))
    except Exception as e:
        print("bbox:", e); return None

def limpar():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def material_png(nome, img, haze, k_haze, sequencia, nframes):
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = img; tex.interpolation = "Linear"
    tex.extension = "CLIP"
    if sequencia:
        tex.image_user.frame_duration = nframes
        tex.image_user.frame_start = 1
        tex.image_user.frame_offset = 0
        tex.image_user.use_auto_refresh = True
        tex.image_user.use_cyclic = False
    col = tex.outputs["Color"]
    if k_haze > 0:     # neblina: mistura a cor da camada com a cor do ar, mais nas camadas distantes
        mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MIX"
        mix.inputs["Factor"].default_value = k_haze
        nt.links.new(col, mix.inputs["A"])
        mix.inputs["B"].default_value = (*srgb2lin(haze), 1.0)
        col = mix.outputs["Result"]
    emi = nt.nodes.new("ShaderNodeEmission"); emi.inputs["Strength"].default_value = 1.0   # sem luz: cores iguais ao PNG
    nt.links.new(col, emi.inputs["Color"])
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mx = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(tex.outputs["Alpha"], mx.inputs["Fac"])
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(emi.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs["Surface"])
    # DITHERED escreve profundidade (o desfoque do EEVEE precisa dela); com 16+ amostras as bordas ficam limpas
    if hasattr(m, "surface_render_method"): m.surface_render_method = "DITHERED"
    elif hasattr(m, "blend_method"): m.blend_method = "HASHED"
    if hasattr(m, "use_transparency_overlap"): m.use_transparency_overlap = False
    return m

def plano(nome, largura, altura, prof, mat):
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0, prof, 0), rotation=(math.radians(90), 0, 0))
    ob = bpy.context.active_object; ob.name = nome
    ob.scale = (largura, altura, 1.0)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    ob.data.materials.append(mat)
    ob.visible_shadow = False
    return ob

def main():
    A = args()
    cfg_path = os.path.abspath(A["config"]); base = os.path.dirname(cfg_path)
    C = json.load(open(cfg_path, encoding="utf-8"))
    fps = int(C.get("fps", 30)); dur = float(C.get("duracao", 4.0)); nfr = max(1, round(dur * fps))
    cam_cfg = C.get("camara", {}); haze_cfg = C.get("neblina", {})
    camadas = C["camadas"]
    if not camadas: sys.exit("Sem camadas")

    limpar()
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = W, H
    sc.render.resolution_percentage = 50 if A["preview"] else 100
    sc.render.fps = fps; sc.frame_start = 1; sc.frame_end = nfr
    sc.render.film_transparent = False
    try: sc.view_settings.view_transform = "Standard"     # cores iguais às do PNG (AgX/Filmic lavam as cores)
    except TypeError: pass
    try: sc.view_settings.look = "None"
    except TypeError: pass
    motor = C.get("motor", "EEVEE").upper()
    if motor == "CYCLES":
        sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
        sc.cycles.samples = 16 if cam_cfg.get("desfoque", 0) else 4
        sc.cycles.use_denoising = bool(cam_cfg.get("desfoque", 0))
        sc.cycles.transparent_max_bounces = 32; sc.cycles.max_bounces = 0
        if hasattr(sc.cycles, "filter_width"): sc.cycles.filter_width = 1.0
    else:
        sc.render.engine = "BLENDER_EEVEE"
        sc.eevee.taa_render_samples = 8 if A["preview"] else 32
    if sc.world is None: sc.world = bpy.data.worlds.new("Mundo")
    sc.world.color = (0, 0, 0)

    # ---- câmara: lente 50 mm, sensor ajustado à altura do quadro
    cd = bpy.data.cameras.new("Camara"); cd.lens = 50.0; cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36.0
    cam = bpy.data.objects.new("Camara", cd); sc.collection.objects.link(cam); sc.camera = cam
    cam.location = (0, 0, 0); cam.rotation_euler = (math.radians(90), 0, 0)   # olha para +Y
    tan_v = (cd.sensor_height / 2) / cd.lens                     # meia-altura / distância
    def quadro_em(d): return (2 * d * tan_v * W / H, 2 * d * tan_v)   # largura, altura do quadro à distância d

    foco_nome = cam_cfg.get("foco")
    foco = next((c for c in camadas if c["nome"] == foco_nome), camadas[len(camadas) // 2])
    d_ref = float(foco["prof"])

    # ---- movimento: pan (px no plano de foco) e zoom
    z0, z1 = cam_cfg.get("zoom", [1.0, 1.0])
    if not A["sem_limite"] and max(z0, z1) > MAX_ZOOM:
        print(f"AVISO: zoom {max(z0, z1)} acima da regra ({MAX_ZOOM}); limitado. Usa --sem-limite para forçar.")
        z0, z1 = min(z0, MAX_ZOOM), min(z1, MAX_ZOOM)
    p0, p1 = cam_cfg.get("pan_px", [[0, 0], [0, 0]])
    u_px = quadro_em(d_ref)[1] / H                               # metros por px no plano de foco
    tipo = cam_cfg.get("zoom_tipo", "dolly")
    def pose(z, p):
        x = p[0] * u_px; zc = -p[1] * u_px                       # y do ecrã para baixo = z para baixo
        y = d_ref * (1 - 1 / z) if tipo == "dolly" else 0.0
        lens = 50.0 * (z if tipo == "lente" else 1.0)
        return (x, y, zc), lens
    (l0, f0), (l1, f1) = pose(z0, p0), pose(z1, p1)
    for fr, loc, lens in ((1, l0, f0), (nfr, l1, f1)):
        cam.location = loc; cam.keyframe_insert("location", frame=fr)
        cd.lens = lens; cd.keyframe_insert("lens", frame=fr)
    ad = cam.animation_data
    if ad and ad.action and not cam_cfg.get("suavizar", True):
        for fc in getattr(ad.action, "fcurves", []):
            for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
    f_ad = cd.animation_data
    # ---- profundidade: desfoque de campo
    fst = float(cam_cfg.get("desfoque", 0))
    if fst > 0:
        cd.dof.use_dof = True; cd.dof.aperture_fstop = fst
        for fr, loc in ((1, l0), (nfr, l1)):     # o foco acompanha a câmara quando ela avança
            cd.dof.focus_distance = d_ref - loc[1]; cd.dof.keyframe_insert("focus_distance", frame=fr)

    # ---- camadas
    haze = hex2rgb(haze_cfg.get("cor", "#FFFFFF")); hz = float(haze_cfg.get("forca", 0.0))
    dmin = min(float(c["prof"]) for c in camadas); dmax = max(float(c["prof"]) for c in camadas)
    max_dx = max(abs(l0[0]), abs(l1[0])); max_dz = max(abs(l0[2]), abs(l1[2])); max_fwd = max(l0[1], l1[1])
    avisos = []
    for i, c in enumerate(camadas):
        path = os.path.join(base, c["ficheiro"])
        if not os.path.exists(path): sys.exit(f"Não existe: {path}")
        img = bpy.data.images.load(path, check_existing=True)
        seq = bool(c.get("sequencia"))
        if seq: img.source = "SEQUENCE"
        pw, ph = png_size(path) or tuple(img.size)
        d = float(c["prof"])
        fw, fh = quadro_em(d)                                     # o PNG de 1080x1920 enche o quadro a esta distância
        larg, alt = fw * pw / W, fh * ph / H
        k = hz * ((d - d_ref) / (dmax - d_ref)) if (dmax > d_ref and d > d_ref) else 0.0   # só atrás do foco
        mat = material_png(f"M_{c['nome']}", img, haze, k, seq, nfr)
        ob = plano(c["nome"], larg, alt, d, mat)
        dx, dz = c.get("offset_px", [0, 0])
        ob.location.x += dx * fw / W; ob.location.z -= dz * fh / H
        # a câmara mexe-se: a borda da camada aparece? (só importa nas camadas opacas que devem cobrir o quadro)
        if c.get("cobrir", i == 0):
            vis_w, vis_h = quadro_em(d - max_fwd if tipo == "dolly" else d)
            if tipo == "lente": vis_w, vis_h = vis_w / min(z0, z1), vis_h / min(z0, z1)
            if larg / 2 < vis_w / 2 + max_dx - 1e-6 or alt / 2 < vis_h / 2 + max_dz - 1e-6:
                esc = max((vis_w / 2 + max_dx) / (larg / 2), (vis_h / 2 + max_dz) / (alt / 2)) * 1.01
                ob.scale = (esc, 1, esc)
                avisos.append(f"'{c['nome']}': PNG sem margem para o movimento; esticado {esc:.3f}x (pinta com margem para não perder a borda).")
        # regra "nada cortado": o desenho de uma camada que não cobre o quadro (ex.: vaso à frente) tem de ficar dentro do quadro
        if not c.get("cobrir", i == 0) and not seq:
            bb = alpha_bbox(img)
            if bb:
                for loc, lens in ((l0, f0), (l1, f1)):
                    for u, v in ((bb[0], bb[1]), (bb[2], bb[1]), (bb[0], bb[3]), (bb[2], bb[3])):
                        x = ob.location.x + (u / pw - 0.5) * larg; zz = ob.location.z + (0.5 - v / ph) * alt
                        t = tan_v * 50.0 / lens; dist = d - loc[1]
                        sx = W / 2 + (x - loc[0]) / (dist * t * W / H) * W / 2
                        sy = H / 2 - (zz - loc[2]) / (dist * t) * H / 2
                        if not (-1 <= sx <= W + 1 and -1 <= sy <= H + 1):
                            avisos.append(f"'{c['nome']}': o desenho sai do quadro ({sx:.0f},{sy:.0f}) com este movimento — afasta-o da borda ou reduz o movimento.")
                            break
                    else: continue
                    break
        print(f"camada {c['nome']}: prof {d} m, {pw}x{ph}px, plano {larg:.2f}x{alt:.2f} m, neblina {k:.2f}{', sequência' if seq else ''}")
    for a_ in avisos: print("AVISO:", a_)

    # ---- saída
    out_dir = os.path.join(base, C.get("saida", "render"))
    os.makedirs(out_dir, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out_dir, "cena_parallax.blend"))
    if A["so_blend"]: print("Só .blend:", out_dir); return
    fmt = C.get("formato", "mp4").lower()
    ims = sc.render.image_settings
    if fmt == "mp4":
        try:
            if hasattr(ims, "media_type"): ims.media_type = "VIDEO"
            ims.file_format = "FFMPEG"
            sc.render.ffmpeg.format = "MPEG4"; sc.render.ffmpeg.codec = "H264"
            sc.render.ffmpeg.constant_rate_factor = "HIGH"; sc.render.ffmpeg.ffmpeg_preset = "GOOD"
            sc.render.ffmpeg.audio_codec = "NONE"
            sc.render.filepath = os.path.join(out_dir, "parallax.mp4")
        except Exception as e:
            print("Sem saída de vídeo no Blender (", e, ") — a renderizar PNG."); fmt = "png"
    if fmt == "png":
        if hasattr(ims, "media_type"): ims.media_type = "IMAGE"
        ims.file_format = "PNG"; ims.color_mode = "RGB"
        sc.render.filepath = os.path.join(out_dir, "frames", "f")
    bpy.ops.render.render(animation=True)
    print("Feito:", sc.render.filepath, f"({nfr} fotogramas, {sc.render.resolution_x * sc.render.resolution_percentage // 100}x{sc.render.resolution_y * sc.render.resolution_percentage // 100})")

if __name__ == "__main__":
    main()
