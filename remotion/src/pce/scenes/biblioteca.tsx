// Biblioteca Municipal de Stickville — 7 camadas, luz LIGHT_COMEDY.
// Movimento ambiente: candeeiros a balançar, ponteiro do relógio, pó nos raios de sol, página a virar.
import { BackWall, Ceiling, Floor, FloorDecal, LeftWall, Mote, RD, RH, RightWall, RW, Standee } from "../Set3D";
import { PushDoor, BookShelf, dustMotes, HangingLamp, INK, Parquet, SceneDef, SceneProps } from "./common";

const Render = ({ t, setFilter, beats }: SceneProps) => {
  const sec = (t * 6) % 360;
  return (
    <>
      {/* L1 — parede do fundo: janela em arco com sol, letreiro SILENCE, relógio */}
      <BackWall filter={setFilter}>
        <rect width={RW} height={RH} fill="#F1E3C4" />
        <rect y={RH - 420} width={RW} height={420} fill="#B7864F" />
        <path d={`M0,${RH - 420} H${RW}`} stroke={INK} strokeWidth={10} />
        {Array.from({ length: 14 }, (_, i) => <path key={i} d={`M${i * 130},${RH - 420} v420`} stroke="#00000022" strokeWidth={4} />)}
        <g transform="translate(700,330)">
          <path d="M0,520 V180 A180,180 0 0 1 360,180 V520 Z" fill="#FFF6D8" stroke={INK} strokeWidth={10} />
          <path d="M20,500 V185 A160,160 0 0 1 340,185 V500 Z" fill="#9CD8F5" />
          <circle cx={250} cy={170} r={55} fill="#FFE27A" />
          <path d="M180,40 V520 M20,300 H340" stroke={INK} strokeWidth={8} />
        </g>
        <g transform="translate(372,700) rotate(-2)">
          <rect width={340} height={120} rx={16} fill="#2E7D4F" stroke={INK} strokeWidth={8} />
          <text x={170} y={80} textAnchor="middle" fontFamily="Archivo Black" fontSize={60} fill="#FFF6D8">SILENCE</text>
        </g>
        <g transform="translate(372,850) rotate(-2)">
          <rect width={340} height={74} rx={12} fill="#FFF6D8" stroke={INK} strokeWidth={7} />
          <text x={170} y={50} textAnchor="middle" fontFamily="Archivo Black" fontSize={25} fill="#B3261E">NO FIRE · NO MATCHES</text>
        </g>
        <g transform="translate(1150,560)">
          <circle r={78} fill="#FFFDF5" stroke={INK} strokeWidth={9} />
          {Array.from({ length: 12 }, (_, i) => <path key={i} d={`M0,-62 v12`} stroke={INK} strokeWidth={5} transform={`rotate(${i * 30})`} />)}
          <path d="M0,0 V-42" stroke={INK} strokeWidth={8} strokeLinecap="round" transform="rotate(-60)" />
          <path d="M0,0 V-56" stroke="#E2232E" strokeWidth={4} strokeLinecap="round" transform={`rotate(${sec})`} />
        </g>
        {/* cartaz SHHH! com palito a pedir silêncio */}
        <g transform="translate(1330,640) rotate(3)">
          <rect width={250} height={330} rx={12} fill="#FFD23F" stroke={INK} strokeWidth={8} />
          <circle cx={125} cy={130} r={52} fill="#F6D7A8" stroke={INK} strokeWidth={7} />
          <path d="M125,182 V270 M125,205 L80,250 M125,205 L150,150" stroke={INK} strokeWidth={9} strokeLinecap="round" fill="none" />
          <path d="M120,148 h12" stroke={INK} strokeWidth={7} strokeLinecap="round" />
          <text x={125} y={318} textAnchor="middle" fontFamily="Archivo Black" fontSize={52} fill="#E2232E">SHHH!</text>
        </g>
        {/* easter eggs: ficha de livro em atraso + extintor */}
        <g transform="translate(560,1040) rotate(-4)">
          <rect width={200} height={120} rx={8} fill="#FFFDF5" stroke={INK} strokeWidth={6} />
          <text x={100} y={44} textAnchor="middle" fontFamily="Archivo Black" fontSize={26} fill={INK}>OVERDUE</text>
          <text x={100} y={86} textAnchor="middle" fontFamily="Archivo Black" fontSize={22} fill="#B3261E">SINCE 1987</text>
        </g>
        <g transform="translate(420,1120)">
          <rect width={64} height={170} rx={20} fill="#E2232E" stroke={INK} strokeWidth={7} />
          <rect x={18} y={-30} width={28} height={36} fill="#333" stroke={INK} strokeWidth={5} />
          <text x={32} y={110} textAnchor="middle" fontFamily="Archivo Black" fontSize={20} fill="#FFF6D8" transform="rotate(-90 32 100)">FIRE!</text>
        </g>
      </BackWall>
      <Ceiling filter={setFilter}>
        <rect width={RW} height={RD} fill="#C9A06A" />
        {Array.from({ length: 9 }, (_, i) => <rect key={i} x={0} y={i * 230} width={RW} height={50} fill="#8A5A3C" stroke={INK} strokeWidth={6} />)}
        <rect x={0} y={RD / 2 - 24} width={RW} height={48} fill="#B8BCC4" stroke={INK} strokeWidth={7} />
      </Ceiling>
      {/* L2 — paredes laterais: estantes até ao teto */}
      <LeftWall filter={setFilter}>
        <rect width={RD} height={RH} fill="#E8D6B0" />
        <g transform="translate(120,330)"><BookShelf w={700} h={1350} seed="bl" /></g>
        <g transform="translate(880,330)"><BookShelf w={700} h={1350} seed="bl2" /></g>
      </LeftWall>
      <RightWall filter={setFilter}>
        <rect width={RD} height={RH} fill="#E8D6B0" />
        <g transform="translate(140,330)"><BookShelf w={760} h={1350} seed="br" /></g>
        <g transform="translate(960,330)"><BookShelf w={700} h={1350} seed="br2" /></g>
      </RightWall>
      {/* L4 — chão: soalho + passadeira */}
      <Floor filter={setFilter}>
        <Parquet w={RW} h={RD} a="#C48B52" b="#B67D46" />
      </Floor>
      <FloorDecal x={540} z={-300} w={760} d={1400} filter={setFilter}>
        <rect x={0} y={0} width={760} height={1400} rx={30} fill="#9E2B2B" stroke={INK} strokeWidth={8} />
        <rect x={40} y={40} width={680} height={1320} rx={20} fill="none" stroke="#E6B85C" strokeWidth={10} />
      </FloorDecal>
      {/* L3 — meio: estantes soltas, mesa de leitura com candeeiros verdes, globo */}
      <Standee x={-60} z={-650} w={420} h={760} filter={setFilter}><BookShelf w={420} h={760} seed="m1" /></Standee>
      <Standee x={1140} z={-650} w={420} h={760} filter={setFilter}><BookShelf w={420} h={760} seed="m2" /></Standee>
      <Standee x={540} z={-520} w={640} h={330} filter={setFilter}>
        <rect x={20} y={110} width={600} height={40} rx={8} fill="#8A5A3C" stroke={INK} strokeWidth={7} />
        <path d="M60,150 V330 M580,150 V330" stroke={INK} strokeWidth={22} />
        <path d="M60,150 V330 M580,150 V330" stroke="#8A5A3C" strokeWidth={12} />
        {[150, 470].map((x) => <g key={x}><path d={`M${x},110 V40`} stroke={INK} strokeWidth={8} />
          <path d={`M${x - 55},50 Q${x},-10 ${x + 55},50 Z`} fill="#2E7D4F" stroke={INK} strokeWidth={6} />
          <ellipse cx={x} cy={64} rx={70} ry={26} fill="#FFF3C4" opacity={0.5} /></g>)}
        <text x={305} y={78} textAnchor="middle" fontFamily="Archivo Black" fontSize={14} fill={INK}>HOW TO HIDE</text><rect x={260} y={88} width={90} height={22} fill="#F4EFE0" stroke={INK} strokeWidth={4} transform={`rotate(${-4 + 8 * Math.max(0, Math.sin(t * 2.2))} 305 99)`} />
      </Standee>
      <Standee x={180} z={-260} w={160} h={260} filter={setFilter}>
        <circle cx={80} cy={80} r={64} fill="#4FA3D9" stroke={INK} strokeWidth={7} />
        <path d="M40,60 q30,-20 50,10 q20,20 40,-10 M30,100 q40,10 60,-10" stroke="#7FA03A" strokeWidth={14} fill="none" />
        <path d="M80,144 V240 M40,250 H120" stroke={INK} strokeWidth={12} />
      </Standee>
      {/* candeeiros pendurados (L1/L7) */}
      {[200, 540, 880].map((x, i) => (
        <Standee key={x} x={x} z={-420} w={200} h={520} y={420} filter={setFilter}>
          <HangingLamp t={t} phase={i * 1.3} glow="#FFE9A8" len={400} />
        </Standee>
      ))}
      {/* sprinklers no teto (disparam no plano 7) */}
      {[140, 560, 980].map((x) => (
        <Standee key={x} x={x} z={-120} w={90} h={130} y={-150} filter={setFilter}>
          <path d="M45,0 V60" stroke={INK} strokeWidth={14} /><path d="M45,0 V60" stroke="#B8BCC4" strokeWidth={7} />
          <circle cx={45} cy={76} r={20} fill="#E2232E" stroke={INK} strokeWidth={6} />
          <path d="M20,100 h50" stroke={INK} strokeWidth={8} strokeLinecap="round" />
        </Standee>
      ))}
      {/* escada rolante de estante (onde o Grandpa espreita) */}
      <Standee x={1010} z={-560} w={240} h={640} filter={setFilter}>
        <path d="M50,0 L22,640 M190,0 L218,640" stroke={INK} strokeWidth={22} />
        <path d="M50,0 L22,640 M190,0 L218,640" stroke="#C9A06A" strokeWidth={12} />
        {[110, 250, 390, 530].map((y) => <path key={y} d={`M${50 - y * 0.046},${y} H${190 + y * 0.046}`} stroke={INK} strokeWidth={16} strokeLinecap="round" />)}
      </Standee>
      {/* L6 — primeiro plano: carrinho de livros (esq.), pilha de livros + planta (dir.) */}
      <Standee x={120} z={380} w={300} h={330} y={1900} filter={setFilter}>
        <rect x={10} y={60} width={280} height={190} rx={12} fill="#8A5A3C" stroke={INK} strokeWidth={8} />
        <g transform="translate(20,0)">{["#E2402F", "#4FA3D9", "#FFD23F", "#7FA03A", "#B388FF"].map((c, i) =>
          <rect key={c} x={i * 50} y={14 + (i % 2) * 10} width={42} height={70} fill={c} stroke={INK} strokeWidth={5} />)}</g>
        <circle cx={60} cy={290} r={30} fill="#333" stroke={INK} strokeWidth={6} /><circle cx={240} cy={290} r={30} fill="#333" stroke={INK} strokeWidth={6} />
      </Standee>
      <Standee x={1010} z={360} w={260} h={420} y={1920} filter={setFilter}>
        <path d="M60,250 h140 l-14,170 h-112 z" fill="#C97A4A" stroke={INK} strokeWidth={7} />
        {[[130, 250, -30], [90, 230, -60], [170, 230, 20], [130, 200, -5]].map(([x, y, r], i) =>
          <ellipse key={i} cx={x} cy={y - 70} rx={36} ry={90} fill={i % 2 ? "#5FAE4E" : "#4B8F3C"} stroke={INK} strokeWidth={6}
            transform={`rotate(${r + 3 * Math.sin(t * 1.2 + i)} ${x} ${y})`} />)}
      </Standee>
      <PushDoor x={600} t={t} beats={beats} filter={setFilter} leaf="#B7743F" trim="#6B3E1E" />
      {/* L7 — atmosfera: raios de sol + pó a flutuar */}
      <Standee x={760} z={-700} w={700} h={1500} y={1560} opacity={0.22}>
        <polygon points="300,0 520,0 700,1500 120,1500" fill="#FFF3C4" />
      </Standee>
      {dustMotes("bib", 26, t, 300, 1200, 500, 1400, -600, 200).map((m, i) => (
        <Mote key={i} x={m.x} y={m.y} z={m.z} size={m.s * 2}><circle cx={m.s} cy={m.s} r={m.s / 2} fill="#FFF8DC" opacity={0.85} /></Mote>
      ))}
    </>
  );
};

export const biblioteca: SceneDef = {
  id: "biblioteca", name: "Biblioteca Municipal", district: "Centro", defaultLight: "LIGHT_COMEDY",
  layers: ["L1 fundo (janela, SILENCE, NO FIRE, cartaz SHHH!, relógio) + teto de vigas e tubo de sprinklers", "L2 paredes de estantes", "L3 estantes soltas, mesa de leitura, globo, candeeiros, escada, sprinklers",
           "L4 soalho + passadeira + sombras", "L5 personagens", "L6 carrinho de livros + planta", "L7 raio de sol + pó"],
  ambient: ["candeeiros a balançar", "ponteiro dos segundos", "pó a flutuar", "página a virar", "planta a mexer"],
  render: Render,
};
