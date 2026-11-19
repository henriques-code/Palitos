# Palitoons — candidatos a novas personagens ("coisas espetadas num palito"). Registam-se em rig.CHARS.
import math, sys, os, subprocess
from premium import K, OW, WOOD, WOODSH, defs
import rig
from rig import CHARS, character, RINGGLOW

def _outline_shape(d,fill,shade,uid,clipd=None):
    return (f'<clipPath id="c{uid}"><path d="{d}"/></clipPath><path d="{d}" fill="{fill}"/>'
            f'<g clip-path="url(#c{uid})"><path d="{d}" fill="none" stroke="{shade}" stroke-width="44" transform="translate(26,-8)"/></g>'
            f'<path d="{d}" fill="none" stroke="{K}" stroke-width="{OW}" stroke-linejoin="round"/>')

# 1. COCO SWAB (cotonete) — cabeça de algodão fofa
def h_swab(hx,hy,uid):
    puffs="".join(f'<circle cx="{hx+math.cos(a)*118:.0f}" cy="{hy+math.sin(a)*112:.0f}" r="40" fill="#FFFFFF" stroke="{K}" stroke-width="{OW}"/>' for a in [i*math.pi/7 for i in range(14)])
    return puffs+f'<ellipse cx="{hx}" cy="{hy}" rx="128" ry="122" fill="#FFFFFF"/><ellipse cx="{hx+40}" cy="{hy+30}" rx="90" ry="80" fill="#EEF0F6"/>'
def a_swab(hx,hy,e,front):
    if not front: return ""
    return f'<path d="M{hx-70},{hy-112} q30,-30 60,0 q30,-30 60,0" stroke="#C9CEDB" stroke-width="7" fill="none"/><circle cx="{hx+95}" cy="{hy+50}" r="12" fill="#C9CEDB"/>'

# 2. FREEZY (gelado de palito) — retângulo arredondado com dentada e pingos
def h_freezy(hx,hy,uid):
    d=f"M{hx-115},{hy-150} Q{hx-115},{hy-185} {hx-80},{hy-185} L{hx+20},{hy-185} q10,30 40,28 q20,-2 25,-28 L{hx+80},{hy-185} Q{hx+115},{hy-185} {hx+115},{hy-150} L{hx+115},{hy+120} Q{hx+115},{hy+150} {hx+85},{hy+150} L{hx-85},{hy+150} Q{hx-115},{hy+150} {hx-115},{hy+120}Z"
    drips=f'<path d="M{hx-80},{hy+150} q0,34 14,34 q14,0 14,-34 M{hx+30},{hy+150} q0,22 10,22 q10,0 10,-22" fill="#7FD3F5" stroke="{K}" stroke-width="7"/>'
    return _outline_shape(d,"#7FD3F5","#4FB4DE",uid)+drips+f'<rect x="{hx-90}" y="{hy-160}" width="22" height="120" rx="11" fill="#C9F0FF" opacity=".8"/>'
def a_freezy(hx,hy,e,front): return ""

# 3. LOLLY (chupa-chupa) — espiral colorida
def h_lolly(hx,hy,uid):
    sp="".join(f'<path d="M{hx},{hy} m{-r},0 a{r},{r} 0 1,1 {2*r},0" fill="none" stroke="{c}" stroke-width="26"/>' for r,c in((105,"#FF5DA2"),(70,"#FFD23F"),(36,"#3EC1D3")))
    return f'<circle cx="{hx}" cy="{hy}" r="130" fill="#FFF3F8"/>'+sp+f'<circle cx="{hx}" cy="{hy}" r="130" fill="none" stroke="{K}" stroke-width="{OW}"/><path d="M{hx-80},{hy-80} q20,-22 50,-26" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".8"/>'
def a_lolly(hx,hy,e,front): return ""

# 4. PROF. PENCIL (lápis) — corpo amarelo, anel metálico e borracha rosa no topo
def h_pencil(hx,hy,uid):
    d=f"M{hx-112},{hy-110} L{hx+112},{hy-110} L{hx+112},{hy+125} Q{hx},{hy+150} {hx-112},{hy+125}Z"
    return (_outline_shape(d,"#FFC93C","#E8A81F",uid)+
            f'<path d="M{hx-36},{hy-110} V{hy+138} M{hx+36},{hy-110} V{hy+138}" stroke="#E8A81F" stroke-width="6"/>')
def a_pencil(hx,hy,e,front):
    if not front: return ""
    return (f'<rect x="{hx-118}" y="{hy-160}" width="236" height="56" rx="8" fill="#C7CCD3" stroke="{K}" stroke-width="{OW}"/>'
            f'<path d="M{hx-118},{hy-142} h236 M{hx-118},{hy-124} h236" stroke="#8E959E" stroke-width="5"/>'
            f'<path d="M{hx-112},{hy-160} Q{hx-112},{hy-225} {hx},{hy-228} Q{hx+112},{hy-225} {hx+112},{hy-160}Z" fill="#FF8FA3" stroke="{K}" stroke-width="{OW}"/>'
            f'<g fill="none" stroke="{K}" stroke-width="6"><rect x="{hx-92}" y="{hy-30}" width="74" height="54" rx="10"/><rect x="{hx+18}" y="{hy-30}" width="74" height="54" rx="10"/><path d="M{hx-18},{hy-4} h36"/></g>')

# 5. CHEF KEBAB (espetada) — pedaços de carne e pimento no palito + chapéu de chef
def h_kebab(hx,hy,uid):
    return (f'<rect x="{hx-125}" y="{hy-120}" width="250" height="250" rx="70" fill="#A0603A"/>'
            f'<path d="M{hx-125},{hy-30} h250" stroke="#4FA34A" stroke-width="40"/><path d="M{hx-125},{hy+55} h250" stroke="#E2483E" stroke-width="34"/>'
            f'<rect x="{hx-125}" y="{hy-120}" width="250" height="250" rx="70" fill="none" stroke="{K}" stroke-width="{OW}"/>'
            f'<path d="M{hx-125},{hy-50} h250 M{hx-125},{hy-10} h250 M{hx-125},{hy+38} h250 M{hx-125},{hy+72} h250" stroke="{K}" stroke-width="5" opacity=".5"/>')
def a_kebab(hx,hy,e,front):
    if not front: return ""
    return (f'<path d="M{hx-95},{hy-112} q-40,-60 10,-90 q20,-60 85,-40 q65,-20 85,40 q50,30 10,90Z" fill="#fff" stroke="{K}" stroke-width="{OW}"/>'
            f'<path d="M{hx-80},{hy-120} h160" stroke="{K}" stroke-width="6"/>'
            f'<path d="M{hx-75},{hy+60} q35,-26 75,-2 q40,-24 75,2" stroke="{K}" stroke-width="12" fill="none" stroke-linecap="round"/>')

# 6. MARSH (marshmallow torrado) — cubo branco tostado no topo; cora muito
def h_marsh(hx,hy,uid):
    return (f'<rect x="{hx-120}" y="{hy-130}" width="240" height="262" rx="78" fill="#FFF8EE"/>'
            f'<path d="M{hx-120},{hy-60} Q{hx-120},{hy-130} {hx-42},{hy-130} L{hx+42},{hy-130} Q{hx+120},{hy-130} {hx+120},{hy-60} q-40,14 -70,-6 q-30,20 -60,0 q-30,20 -60,0 q-30,16 -50,6Z" fill="#C98A4B"/>'
            f'<rect x="{hx-120}" y="{hy-130}" width="240" height="262" rx="78" fill="none" stroke="{K}" stroke-width="{OW}"/>')
def a_marsh(hx,hy,e,front): return ""

# 7. MINT (rebuçado de menta) — par do Gus: hálito fresco
def h_mint(hx,hy,uid):
    stripes="".join(f'<path d="M{hx},{hy} L{hx+math.cos(a)*140:.0f},{hy+math.sin(a)*140:.0f} A140,140 0 0,1 {hx+math.cos(a+0.35)*140:.0f},{hy+math.sin(a+0.35)*140:.0f}Z" fill="#7EE0B5"/>' for a in [i*math.pi/4 for i in range(8)])
    return (f'<clipPath id="m{uid}"><circle cx="{hx}" cy="{hy}" r="130"/></clipPath><circle cx="{hx}" cy="{hy}" r="130" fill="#F2FFF8"/>'
            f'<g clip-path="url(#m{uid})">{stripes}</g><circle cx="{hx}" cy="{hy+10}" r="88" fill="#F2FFF8" opacity=".92"/><circle cx="{hx}" cy="{hy}" r="130" fill="none" stroke="{K}" stroke-width="{OW}"/>')
def a_mint(hx,hy,e,front):
    if not front: return f'<g opacity=".7"><path d="M{hx+150},{hy-60} q20,-10 30,6 M{hx+160},{hy-20} q22,-8 30,10" stroke="#7EE0B5" stroke-width="8" fill="none" stroke-linecap="round"/></g>'
    return f'<path d="M{hx-40},{hy-150} q18,-34 40,-10 q22,-24 40,10 q-10,30 -40,40 q-30,-10 -40,-40Z" fill="#FF6F91" stroke="{K}" stroke-width="7"/>'

# 8. CORNY (cachorro de milho / corn dog) — o desportista, mostarda em zigue-zague
def h_corny(hx,hy,uid):
    d=f"M{hx-100},{hy-150} Q{hx},{hy-205} {hx+100},{hy-150} Q{hx+130},{hy} {hx+100},{hy+140} Q{hx},{hy+175} {hx-100},{hy+140} Q{hx-130},{hy} {hx-100},{hy-150}Z"
    dots="".join(f'<circle cx="{hx+dx}" cy="{hy+dy}" r="5" fill="#C48A2E"/>' for dx,dy in((-60,-120),(50,-130),(80,100),(-80,110),(0,130)))
    return _outline_shape(d,"#F2B84B","#D9952C",uid)+dots
def a_corny(hx,hy,e,front):
    if not front: return ""
    return (f'<path d="M{hx-90},{hy-110} l30,-20 l30,20 l30,-20 l30,20 l30,-20 l30,20" stroke="#FFE14D" stroke-width="16" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<rect x="{hx-110}" y="{hy-82}" width="220" height="26" rx="13" fill="#E2483E" stroke="{K}" stroke-width="6"/>')

NEW={
 "coco": dict(name="COCO SWAB",pt="Cotonete",role="a vizinha cusca: sabe tudo de toda a gente",custom_head=h_swab,acc=a_swab,rx=130,ry=125,hyo=160,eye=(48,-5,36),mdy=62,base="#FFFFFF",shade="#EEF0F6",
              shirt="#C77DBA",shirt_sh="#A65E9A",pants="#5A5470",skin=WOOD,neck=62,idle=("hip","down"),bg="#F5E9F3"),
 "freezy":dict(name="FREEZY",pt="Gelado de palito",role="o mais descontraído do mundo: nunca se enerva (até derreter)",custom_head=h_freezy,acc=a_freezy,rx=115,ry=150,hyo=160,eye=(42,-30,34),mdy=50,base="#7FD3F5",shade="#4FB4DE",
              shirt="#F4F1E8",shirt_sh="#D9D3C2",pants="#3D7FB0",skin=WOOD,neck=62,idle=("hip","down"),bg="#E4F5FC"),
 "lolly": dict(name="LOLLY",pt="Chupa-chupa",role="a prima pequena com excesso de açúcar: hiperativa",custom_head=h_lolly,acc=a_lolly,rx=130,ry=130,hyo=160,eye=(45,-5,36),mdy=58,base="#FFF3F8",shade="#FFD6E8",
              shirt="#3EC1D3",shirt_sh="#2A9FB0",pants="#FF5DA2",skin=WOOD,neck=62,idle=("wave","down"),bg="#FFF0F6"),
 "pencil":dict(name="PROF. PENCIL",pt="Lápis",role="o professor/chefe: tudo tem de estar certinho",custom_head=h_pencil,acc=a_pencil,rx=112,ry=130,hyo=170,eye=(55,-3,24),mdy=70,base="#FFC93C",shade="#E8A81F",
              shirt="#3B4A6B",shirt_sh="#2A3650",pants="#2B2B2E",skin=WOOD,neck=62,idle=("behind","behind"),bg="#FFF6DD"),
 "kebab": dict(name="CHEF KEBAB",pt="Espetada",role="o chef e empregado de mesa: dramático com a comida",custom_head=h_kebab,acc=a_kebab,rx=125,ry=125,hyo=170,eye=(48,-60,30),mdy=88,base="#A0603A",shade="#7E4628",
              shirt="#FFFFFF",shirt_sh="#E2E2E2",pants="#2B2B2E",skin=WOOD,neck=62,idle=("hip","talk"),bg="#FBEDE3"),
 "marsh": dict(name="MARSH",pt="Marshmallow",role="o tímido: quando fica nervoso, tosta",custom_head=h_marsh,acc=a_marsh,rx=120,ry=130,hyo=160,eye=(45,0,36),mdy=60,base="#FFF8EE",shade="#F0E2CC",
              shirt="#9BB7D4",shirt_sh="#7A98B8",pants="#5A4A3A",skin=WOOD,neck=62,idle=("down","down"),bg="#FBF4EA"),
 "mint":  dict(name="MINT",pt="Menta",role="o par do Gus: hálito sempre fresco",custom_head=h_mint,acc=a_mint,rx=130,ry=130,hyo=160,eye=(45,-5,36),mdy=60,base="#F2FFF8",shade="#DDF5EA",
              shirt="#7EE0B5",shirt_sh="#5CC497",pants="#F4F1E8",skin=WOOD,neck=62,idle=("down","down"),bg="#EAFBF3"),
 "corny": dict(name="CORNY",pt="Cachorro de milho",role="o desportista: tudo é competição",custom_head=h_corny,acc=a_corny,rx=118,ry=155,hyo=160,eye=(42,-20,34),mdy=60,base="#F2B84B",shade="#D9952C",
              shirt="#E2483E",shirt_sh="#B8342C",pants="#2D4B7A",skin=WOOD,neck=62,idle=("fist","fist"),bg="#FFF2DC"),
}
CHARS.update(NEW)

if __name__=='__main__':
    import rig2  # regista braços/pernas extra (wave, fist, behind...)
    rig.ARMS.update(rig2.ARMS)
    out=sys.argv[1] if len(sys.argv)>1 else '.'
    cw,ch=540,820; W,H=cw*4+40,ch*2+170; parts=[]
    exprs=["happy","suspicious","laugh","neutral","happy","embarrassed","happy","determined"]
    for k,(c,C) in enumerate(NEW.items()):
        x0=20+(k%4)*cw; y0=130+(k//4)*ch
        parts.append(f'<rect x="{x0+8}" y="{y0}" width="{cw-16}" height="{ch-16}" rx="26" fill="{C["bg"]}"/>')
        parts.append(f'<g transform="translate({x0+cw/2},{y0+120}) scale(0.72)">{character(c,exprs[k],"idle",0,0,0,f"n{k}")}</g>')
        parts.append(f'<text x="{x0+cw/2}" y="{y0+ch-120}" text-anchor="middle" font-family="Archivo Black" font-size="38" fill="{K}">{k+1}. {C["name"]}</text>')
        parts.append(f'<text x="{x0+cw/2}" y="{y0+ch-78}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="26" fill="#6B625A">{C["pt"]}</text>')
        role=C["role"]; w=role.split(); l1=[];l2=[]
        for x in w: (l1 if len(" ".join(l1+[x]))<=34 and not l2 else l2).append(x)
        parts.append(f'<text x="{x0+cw/2}" y="{y0+ch-44}" text-anchor="middle" font-family="Poppins" font-size="22" fill="{K}">{" ".join(l1)}</text>')
        if l2: parts.append(f'<text x="{x0+cw/2}" y="{y0+ch-18}" text-anchor="middle" font-family="Poppins" font-size="22" fill="{K}">{" ".join(l2)}</text>')
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs()}{RINGGLOW}<rect width="{W}" height="{H}" fill="#F6F1E9"/>'
         f'<text x="{W/2}" y="86" text-anchor="middle" font-family="Archivo Black" font-size="56" fill="{K}">PALITOONS — NOVAS PERSONAGENS (escolhe)</text>{"".join(parts)}</svg>')
    open('_c.svg','w').write(svg); subprocess.run(['rsvg-convert','_c.svg','-o',os.path.join(out,'Palitoons_candidatos_personagens.png')],check=True); os.remove('_c.svg')
