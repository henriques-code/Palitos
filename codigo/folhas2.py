# Folhas de poses extra (16 por personagem): lado, costas, deitado, sentado, andar, correr, etc.
import sys, os, subprocess
from premium import defs, K
from rig import CHARS, RINGGLOW
from rig2 import pose2, POSES2_LIST
out=sys.argv[1] if len(sys.argv)>1 else 'folhas'; os.makedirs(out,exist_ok=True)
only=sys.argv[2:] or list(CHARS)
for i,(c,C) in enumerate(CHARS.items()):
    if c not in only: continue
    cw,ch=520,720; W,H=cw*4+40,ch*4+150; parts=[]
    for k,p in enumerate(POSES2_LIST):
        x0=20+(k%4)*cw; y0=120+(k//4)*ch
        parts.append(f'<rect x="{x0+8}" y="{y0}" width="{cw-16}" height="{ch-16}" rx="26" fill="#ffffff" opacity=".55"/>')
        parts.append(f'<ellipse cx="{x0+cw/2}" cy="{y0+150+0.7*556}" rx="110" ry="14" fill="#000" opacity=".08"/>')
        parts.append(f'<g transform="translate({x0+cw/2},{y0+150}) scale(0.7)">{pose2(c,p,cx=0,top=0,uid=f"{c}{k}")}</g>')
        parts.append(f'<text x="{x0+cw/2}" y="{y0+ch-50}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="30" fill="{K}">{p}</text>')
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs()}{RINGGLOW}'
         f'<rect width="{W}" height="{H}" fill="{C["bg"]}"/><text x="{W/2}" y="78" text-anchor="middle" font-family="Archivo Black" font-size="54" fill="{K}">{C["name"]} ({C["pt"]}) — POSES EXTRA</text>{"".join(parts)}</svg>')
    open('_f2.svg','w').write(svg); subprocess.run(['rsvg-convert','_f2.svg','-o',f'{out}/{i+1:02d}_{c}_poses_extra.png'],check=True)
os.remove('_f2.svg')
