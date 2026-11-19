# Gera as folhas de expressões e de poses de cada personagem (PNG).
import sys, os, subprocess
from premium import defs, K
from rig import CHARS, EXPRS, EXPR_PT, POSES, POSE_PT, face, character, RINGGLOW
out=sys.argv[1] if len(sys.argv)>1 else 'folhas'; os.makedirs(out,exist_ok=True)
def svg(W,H,bg,body,title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs()}{RINGGLOW}'
            f'<rect width="{W}" height="{H}" fill="{bg}"/><text x="{W/2}" y="78" text-anchor="middle" font-family="Archivo Black" font-size="54" fill="{K}">{title}</text>{body}</svg>')
def render(s,path):
    open('_f.svg','w').write(s); subprocess.run(['rsvg-convert','_f.svg','-o',path],check=True)
for i,(c,C) in enumerate(CHARS.items()):
    # expressões 5x2
    cw,ch=420,520; W,H=cw*5+40,ch*2+150; parts=[]
    for k,e in enumerate(EXPRS):
        x0=20+(k%5)*cw; y0=120+(k//5)*ch
        parts.append(f'<rect x="{x0+8}" y="{y0}" width="{cw-16}" height="{ch-16}" rx="26" fill="#ffffff" opacity=".55"/>')
        parts.append(f'<g transform="translate({x0+cw/2},{y0+250}) scale(0.78)">{face(c,e,0,0,0,f"{c}{k}")}</g>')
        parts.append(f'<text x="{x0+cw/2}" y="{y0+ch-40}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="30" fill="{K}">{EXPR_PT[e]}</text>')
    render(svg(W,H,C["bg"],"".join(parts),f'{C["name"]} ({C["pt"]}) — EXPRESSÕES'),f'{out}/{i+1:02d}_{c}_expressoes.png')
    # poses 4x2
    cw,ch=520,800; W,H=cw*4+40,ch*2+150; parts=[]
    for k,p in enumerate(POSES):
        x0=20+(k%4)*cw; y0=120+(k//4)*ch
        from rig import POSE_DEF
        ex=POSE_DEF[p][3] or "neutral"
        if c=="gus" and p=="idle": ex="sick"
        parts.append(f'<rect x="{x0+8}" y="{y0}" width="{cw-16}" height="{ch-16}" rx="26" fill="#ffffff" opacity=".55"/>')
        parts.append(f'<ellipse cx="{x0+cw/2}" cy="{y0+ch-110}" rx="110" ry="15" fill="#000" opacity=".08"/>')
        parts.append(f'<g transform="translate({x0+cw/2},{y0+140}) scale(0.78)">{character(c,ex,p,0,0,0,f"{c}p{k}")}</g>')
        parts.append(f'<text x="{x0+cw/2}" y="{y0+ch-50}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="30" fill="{K}">{POSE_PT[p]}</text>')
    render(svg(W,H,C["bg"],"".join(parts),f'{C["name"]} ({C["pt"]}) — POSES'),f'{out}/{i+1:02d}_{c}_poses.png')
os.remove('_f.svg'); print(sorted(os.listdir(out)))
