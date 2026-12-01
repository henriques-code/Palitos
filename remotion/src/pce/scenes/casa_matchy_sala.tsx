// Sala da casa do Matchy (Stickville / Bairro) — festa de anos. 7 camadas, luz LIGHT_COMEDY. Episódio 6.
// Cor dominante: amarelo + rosa (interior, dia). Elemento recorrente do episódio: o detetor "G.S. SAFETY CO." (o Avô instalou-os todos).
// Movimento ambiente: balões a flutuar, ventoinha do teto, chamas das velas, confetti, raio de sol com pó, nuvens na janela, LED do detetor.
// Eventos (fx dos beats): "alarm" (LED rápido + ondas vermelhas no detetor), "candles_out" (velas apagam-se, fumo).
import React from "react";
import { random } from "remotion";
import { BackWall, Ceiling, Floor, FloorBleed, FloorDecal, LeftWall, Mote, RD, RH, RightWall, RW, Standee } from "../Set3D";
import { INK, Parquet, SceneDef, SceneProps, SmokeDetector, dustMotes, sinceFx } from "./common";

const CAKE_X = 540;                          // mesa do bolo, entre o Matchy (esq.) e a Olive (dir.), ligeiramente atrás
const DET = { x: 540, y: 540, z: -1100 };    // detetor principal na parede do fundo, por cima da mesa (fica no plano médio do frame 0)
const PINK = "#FF7BAC", YEL = "#FFD84A";

/** Letra de uma grinalda (bandeirola triangular) */
const Flag: React.FC<{ x: number; y: number; c: string; ch: string; r: number }> = ({ x, y, c, ch, r }) => (
  <g transform={`translate(${x},${y}) rotate(${r})`}>
    <path d="M-46,0 H46 L0,96 Z" fill={c} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
    <text x={0} y={46} textAnchor="middle" fontFamily="Archivo Black" fontSize={40} fill={INK}>{ch}</text>
  </g>
);

/** Balão com fio (flutua) */
const Balloon: React.FC<{ c: string; t: number; ph: number; len?: number }> = ({ c, t, ph, len = 260 }) => {
  const dy = 14 * Math.sin(t * 1.4 + ph), a = 4 * Math.sin(t * 1.1 + ph);
  return (
    <g transform={`translate(0,${dy}) rotate(${a} 90 ${len + 200})`}>
      <path d={`M90,190 Q${70 + 20 * Math.sin(t * 2 + ph)},${190 + len / 2} 90,${190 + len}`} stroke={INK} strokeWidth={4} fill="none" />
      <ellipse cx={90} cy={95} rx={78} ry={95} fill={c} stroke={INK} strokeWidth={7} />
      <path d="M80,188 L100,188 L90,176 Z" fill={c} stroke={INK} strokeWidth={4} />
      <ellipse cx={62} cy={58} rx={16} ry={26} fill="#FFFFFF" opacity={0.55} />
    </g>
  );
};

const Render = ({ t, setFilter, beats }: SceneProps) => {
  const alarm = sinceFx(beats, t, "alarm");
  const out = sinceFx(beats, t, "candles_out");
  const ledOn = alarm !== null ? Math.sin(t * 28) > 0 : Math.sin(t * 2.2) > 0.85;
  const fan = (t * 220) % 360;
  const cloud = (t * 18) % 520;
  const lit = out === null;

  return (
    <>
      {/* L1 — parede do fundo: papel às riscas amarelo/rosa, janela com a rua de Stickville (dia), grinalda HAPPY B-DAY MATCHY,
          quadros (easter eggs), cómoda com TV, detetor G.S. principal */}
      <BackWall filter={setFilter}>
        <rect width={RW} height={RH} fill={YEL} />
        {Array.from({ length: 22 }, (_, i) => <rect key={i} x={i * 84} y={0} width={34} height={RH} fill="#FFC93A" />)}
        <rect y={1150} width={RW} height={RH - 1150} fill={PINK} stroke={INK} strokeWidth={8} />
        <rect y={1130} width={RW} height={34} fill="#FFF4E0" stroke={INK} strokeWidth={8} />
        {/* janela: Stickville de dia, nuvens a passar */}
        <g transform="translate(980,250)">
          <rect width={460} height={560} rx={18} fill="#FFF4E0" stroke={INK} strokeWidth={10} />
          <svg x={18} y={18} width={424} height={524}>
            <rect width={424} height={524} fill="#8FD3FF" />
            {[0, 1].map((k) => (
              <g key={k} transform={`translate(${((cloud + k * 260) % 520) - 100},${70 + k * 90})`}>
                <ellipse cx={0} cy={0} rx={70} ry={30} fill="#FFFFFF" stroke={INK} strokeWidth={4} />
                <ellipse cx={-40} cy={8} rx={44} ry={22} fill="#FFFFFF" stroke={INK} strokeWidth={4} />
              </g>
            ))}
            {[0, 1, 2, 3].map((i) => <rect key={i} x={10 + i * 104} y={300 - (i % 2) * 70} width={90} height={260} fill={["#FF8A3D", "#7FA03A", "#4FA3D9", "#E2402F"][i]} stroke={INK} strokeWidth={5} />)}
            {/* quartel dos bombeiros ao longe (antecipa o 3.º cenário) */}
            <g transform="translate(250,250)"><rect width={150} height={120} fill="#E2232E" stroke={INK} strokeWidth={5} />
              <text x={75} y={40} textAnchor="middle" fontFamily="Archivo Black" fontSize={22} fill="#FFF4E0">FIRE</text>
              <rect x={30} y={60} width={90} height={60} fill="#FFF4E0" stroke={INK} strokeWidth={4} /></g>
          </svg>
          <path d="M230,18 V542 M18,280 H442" stroke={INK} strokeWidth={10} />
          <path d="M-36,-24 Q24,280 -12,590 H64 Q96,280 64,-24 Z" fill={PINK} stroke={INK} strokeWidth={7} />
          <path d="M496,-24 Q436,280 472,590 H396 Q364,280 396,-24 Z" fill={PINK} stroke={INK} strokeWidth={7} />
          <rect x={-50} y={-44} width={560} height={30} rx={10} fill="#8A5A3C" stroke={INK} strokeWidth={6} />
        </g>
        {/* grinalda HAPPY B-DAY MATCHY! */}
        <path d="M120,330 Q560,510 940,350" stroke={INK} strokeWidth={5} fill="none" />
        {"HAPPY B-DAY".split("").map((ch, i) => {
          const u = i / 10, x = 140 + u * 780, y = 330 + 4 * u * (1 - u) * 160 - 8;
          return ch === " " ? null : <Flag key={i} x={x} y={y} c={i % 2 ? PINK : "#4FA3D9"} ch={ch} r={(u - 0.5) * 24} />;
        })}
        <g transform="translate(220,520) rotate(-3)">
          <rect width={560} height={110} rx={16} fill="#FFF4E0" stroke={INK} strokeWidth={8} />
          <text x={280} y={78} textAnchor="middle" fontFamily="Archivo Black" fontSize={64} fill="#E2402F">MATCHY!</text>
        </g>
        {/* quadros (easter eggs) */}
        <g transform="translate(1470,640) rotate(4) scale(0.8)">
          <rect width={220} height={260} fill="#8A5A3C" stroke={INK} strokeWidth={8} />
          <rect x={18} y={18} width={184} height={170} fill="#FFE9A8" />
          <path d="M70,170 V90 M110,170 V90" stroke={INK} strokeWidth={8} />
          <circle cx={90} cy={78} r={30} fill="#E2402F" stroke={INK} strokeWidth={6} />
          <path d="M80,50 Q90,10 100,50" fill="#FFB12E" stroke={INK} strokeWidth={4} />
          <text x={110} y={232} textAnchor="middle" fontFamily="Archivo Black" fontSize={22} fill="#FFF4E0">1st B-DAY</text>
        </g>
        <g transform="translate(560,680)">
          <rect width={300} height={210} fill="#FFF4E0" stroke={INK} strokeWidth={8} />
          <rect x={14} y={14} width={272} height={182} fill="none" stroke="#C9A227" strokeWidth={5} />
          <text x={150} y={62} textAnchor="middle" fontFamily="Archivo Black" fontSize={24} fill="#E2232E">FIRE DEPT.</text>
          <text x={150} y={100} textAnchor="middle" fontFamily="Archivo Black" fontSize={20} fill={INK}>VISITS THIS YEAR</text>
          <text x={150} y={168} textAnchor="middle" fontFamily="Archivo Black" fontSize={60} fill="#E2232E">47</text>
        </g>
        {/* cómoda com TV (notícias) e caixas de presentes */}
        <g transform="translate(90,900)">
          <rect width={420} height={230} rx={12} fill="#B388FF" stroke={INK} strokeWidth={8} />
          {[0, 1].map((i) => <circle key={i} cx={120 + i * 180} cy={120} r={12} fill={INK} />)}
          <rect x={40} y={-250} width={340} height={230} rx={16} fill="#2A2A3A" stroke={INK} strokeWidth={8} />
          <rect x={60} y={-232} width={300} height={170} rx={6} fill="#4FA3D9" />
          <rect x={60} y={-116} width={300} height={54} fill="#E2402F" />
          <text x={210} y={-80} textAnchor="middle" fontFamily="Archivo Black" fontSize={22} fill="#FFF4E0">CANDLE SALES ↑↑↑</text>
          <rect x={60} y={-232} width={300} height={170} rx={6} fill="#FFFFFF" opacity={0.08 + 0.06 * Math.sin(t * 9)} />
          <rect x={190} y={-20} width={40} height={20} fill="#2A2A3A" stroke={INK} strokeWidth={6} />
        </g>
        {/* detetor de parede secundário (canto) */}
        <g transform="translate(1530,140)"><SmokeDetector led={ledOn} s={0.8} /></g>
      </BackWall>
      {/* L3 — teto: ventoinha a rodar, serpentinas, outro detetor G.S. */}
      <Ceiling filter={setFilter}>
        <rect width={RW} height={RD} fill="#FFF1C9" />
        {Array.from({ length: 9 }, (_, i) => (
          <path key={i} d={`M${i * 200},0 Q${i * 200 + 100},${300 + (i % 3) * 60} ${i * 200 + 200},0`} stroke={i % 2 ? PINK : "#4FA3D9"} strokeWidth={14} fill="none" />
        ))}
        <g transform="translate(880,900)">
          <circle r={60} fill="#FFF4E0" stroke={INK} strokeWidth={8} />
          {[0, 1, 2, 3].map((i) => <rect key={i} x={-34} y={-360} width={68} height={300} rx={30} fill="#C98B4E" stroke={INK} strokeWidth={7} transform={`rotate(${fan + i * 90})`} />)}
          <circle r={34} fill="#FFE9A8" stroke={INK} strokeWidth={6} />
        </g>
        <g transform="translate(300,1300)"><SmokeDetector led={ledOn} s={0.9} /></g>
        <g transform="translate(1400,500)"><SmokeDetector led={ledOn} s={0.9} /></g>
      </Ceiling>
      {/* L2 — paredes laterais: estante com troféus e extintor IN CASE OF MATCHY (esq.); porta com EXIT (dir.) */}
      <LeftWall filter={setFilter}>
        <rect width={RD} height={RH} fill="#FFC93A" />
        {Array.from({ length: 24 }, (_, i) => <rect key={i} x={i * 84} y={0} width={34} height={RH} fill="#FFB82E" />)}
        <rect y={1150} width={RD} height={RH - 1150} fill={PINK} stroke={INK} strokeWidth={8} />
        <rect y={1130} width={RD} height={34} fill="#FFF4E0" stroke={INK} strokeWidth={8} />
        {[0, 1].map((r) => <rect key={r} x={500} y={520 + r * 260} width={700} height={26} rx={6} fill="#8A5A3C" stroke={INK} strokeWidth={7} />)}
        {[0, 1, 2].map((i) => (
          <g key={i} transform={`translate(${560 + i * 220},360)`}>
            <path d="M20,0 H120 Q120,110 70,130 Q20,110 20,0 Z" fill="#FFC93A" stroke={INK} strokeWidth={6} />
            <rect x={50} y={130} width={40} height={30} fill="#C9A227" stroke={INK} strokeWidth={5} />
          </g>
        ))}
        <g transform="translate(560,640)"><rect width={600} height={130} rx={10} fill="#FFF4E0" stroke={INK} strokeWidth={6} />
          <text x={300} y={84} textAnchor="middle" fontFamily="Archivo Black" fontSize={44} fill="#E2402F">BEST MATCH 2025</text></g>
        <g transform="translate(1380,560)">
          <rect x={20} y={0} width={110} height={300} rx={44} fill="#E2232E" stroke={INK} strokeWidth={8} />
          <rect x={45} y={-40} width={60} height={50} fill={INK} />
          <rect x={-40} y={320} width={230} height={90} rx={8} fill="#FFF4E0" stroke={INK} strokeWidth={6} />
          <text x={75} y={358} textAnchor="middle" fontFamily="Archivo Black" fontSize={22} fill={INK}>IN CASE OF</text>
          <text x={75} y={392} textAnchor="middle" fontFamily="Archivo Black" fontSize={26} fill="#E2402F">MATCHY</text>
        </g>
      </LeftWall>
      <RightWall filter={setFilter}>
        <rect width={RD} height={RH} fill="#FFC93A" />
        {Array.from({ length: 24 }, (_, i) => <rect key={i} x={i * 84} y={0} width={34} height={RH} fill="#FFB82E" />)}
        <rect y={1150} width={RD} height={RH - 1150} fill={PINK} stroke={INK} strokeWidth={8} />
        <rect y={1130} width={RD} height={34} fill="#FFF4E0" stroke={INK} strokeWidth={8} />
        {/* porta de saída (o Matchy foge por aqui) */}
        <g transform="translate(700,640)">
          <rect width={460} height={950} rx={10} fill="#4FA3D9" stroke={INK} strokeWidth={10} />
          <rect x={50} y={60} width={360} height={360} rx={8} fill="#6FB8E6" stroke={INK} strokeWidth={6} />
          <rect x={50} y={480} width={360} height={400} rx={8} fill="#6FB8E6" stroke={INK} strokeWidth={6} />
          <circle cx={400} cy={480} r={24} fill="#FFD23F" stroke={INK} strokeWidth={6} />
          <rect x={110} y={-130} width={240} height={100} rx={10} fill="#2E9E4F" stroke={INK} strokeWidth={7} />
          <text x={230} y={-60} textAnchor="middle" fontFamily="Archivo Black" fontSize={54} fill="#FFF4E0">EXIT</text>
        </g>
        <g transform="translate(300,330)"><SmokeDetector led={ledOn} s={0.85} /></g>
      </RightWall>
      {/* L4 — chão: soalho + tapete redondo rosa + confetti caído */}
      <FloorBleed color="#C98B4E" />
      <Floor filter={setFilter}>
        <Parquet w={RW} h={RD} a="#D9A066" b="#C98B4E" plank={90} />
        {Array.from({ length: 60 }, (_, i) => (
          <rect key={i} x={random(`cf${i}x`) * RW} y={random(`cf${i}y`) * RD} width={22} height={12}
            fill={[PINK, "#4FA3D9", YEL, "#7FA03A"][i % 4]} transform={`rotate(${random(`cf${i}r`) * 180} ${random(`cf${i}x`) * RW} ${random(`cf${i}y`) * RD})`} />
        ))}
      </Floor>
      <FloorDecal x={700} z={-40} w={1100} d={620} filter={setFilter}>
        <ellipse cx={550} cy={310} rx={540} ry={300} fill={PINK} stroke={INK} strokeWidth={10} />
        <ellipse cx={550} cy={310} rx={460} ry={240} fill="none" stroke="#FFF4E0" strokeWidth={10} strokeDasharray="30 22" />
      </FloorDecal>
      {/* L5 — sofá (fundo), mesa da festa com o bolo, pilha de presentes, balões presos à cadeira */}
      <Standee x={1000} z={-760} w={760} h={420} filter={setFilter}>
        <rect x={20} y={60} width={720} height={260} rx={40} fill="#4FA3D9" stroke={INK} strokeWidth={9} />
        <rect x={0} y={150} width={110} height={220} rx={40} fill="#3B8CC4" stroke={INK} strokeWidth={8} />
        <rect x={650} y={150} width={110} height={220} rx={40} fill="#3B8CC4" stroke={INK} strokeWidth={8} />
        <rect x={100} y={220} width={560} height={140} rx={24} fill="#6FB8E6" stroke={INK} strokeWidth={8} />
        <rect x={140} y={120} width={120} height={100} rx={20} fill={PINK} stroke={INK} strokeWidth={6} transform="rotate(-10 200 170)" />
      </Standee>
      <Standee x={545} z={-40} w={300} h={250} filter={setFilter}>
        {/* presente do Avô no chão, à frente da mesa: uma caixa de detetores (easter egg) */}
        <rect x={20} y={70} width={260} height={175} fill="#7FA03A" stroke={INK} strokeWidth={8} />
        <path d="M150,70 V245" stroke={YEL} strokeWidth={18} />
        <path d="M150,70 Q100,10 80,50 Q110,80 150,70 Q200,10 220,50 Q190,80 150,70 Z" fill={YEL} stroke={INK} strokeWidth={6} />
        <g transform="translate(40,120) rotate(-4)"><rect width={220} height={86} rx={8} fill="#FFF4E0" stroke={INK} strokeWidth={6} />
          <text x={110} y={36} textAnchor="middle" fontFamily="Archivo Black" fontSize={20} fill={INK}>FROM: GRANDPA</text>
          <text x={110} y={70} textAnchor="middle" fontFamily="Archivo Black" fontSize={20} fill="#E2402F">10x DETECTORS</text></g>
      </Standee>
      <Standee x={CAKE_X} z={-220} w={440} h={720} filter={setFilter}>
        {/* mesa com toalha */}
        <path d="M30,440 H410 L430,700 H10 Z" fill="#FFF4E0" stroke={INK} strokeWidth={8} strokeLinejoin="round" />
        {Array.from({ length: 6 }, (_, i) => <circle key={i} cx={50 + i * 68} cy={600} r={14} fill={PINK} />)}
        {/* bolo de 2 andares com velas */}
        <rect x={110} y={330} width={220} height={110} rx={14} fill="#FF9EC4" stroke={INK} strokeWidth={8} />
        <rect x={150} y={250} width={140} height={86} rx={12} fill="#FFF4E0" stroke={INK} strokeWidth={8} />
        <path d="M110,350 Q140,380 165,350 Q195,380 220,350 Q250,380 275,350 Q305,380 330,350" stroke="#FFF4E0" strokeWidth={10} fill="none" />
        {[0, 1, 2, 3].map((i) => {
          const x = 170 + i * 33;
          const fl = 1 + 0.18 * Math.sin(t * 17 + i * 2.1);
          return (
            <g key={i}>
              <rect x={x - 6} y={190} width={12} height={62} fill={i % 2 ? "#4FA3D9" : YEL} stroke={INK} strokeWidth={4} />
              {lit && <g transform={`translate(${x},186) scale(1,${fl})`}>
                <ellipse cx={0} cy={-18} rx={22} ry={30} fill="#FFB12E" opacity={0.35} />
                <path d="M0,-34 Q14,-10 0,4 Q-14,-10 0,-34 Z" fill="#FFB12E" stroke={INK} strokeWidth={3} />
                <path d="M0,-20 Q6,-8 0,0 Q-6,-8 0,-20 Z" fill="#FFF3C4" /></g>}
            </g>
          );
        })}
        <g transform="translate(220,300)"><text x={0} y={22} textAnchor="middle" fontFamily="Archivo Black" fontSize={34} fill="#E2402F">5</text></g>
      </Standee>
      {/* balões presos às costas de uma cadeira */}
      <Standee x={-80} z={-420} w={200} h={1100} filter={setFilter}>
        <g transform="translate(0,0)"><Balloon c={PINK} t={t} ph={0} len={560} /></g>
      </Standee>
      <Standee x={20} z={-480} w={200} h={1000} filter={setFilter}>
        <Balloon c="#4FA3D9" t={t} ph={1.7} len={460} />
      </Standee>
      <Standee x={1290} z={-300} w={200} h={1050} filter={setFilter}>
        <Balloon c={YEL} t={t} ph={3.1} len={510} />
      </Standee>
      {/* L6 — primeiro plano (parallax): braço do cadeirão com chapéus de festa (esq.), canto de mesa com copos e garrafa FIZZ (dir.) */}
      <Standee x={60} z={360} w={500} h={640} y={1940} filter={setFilter}>
        <rect x={0} y={250} width={500} height={390} rx={70} fill="#B388FF" stroke={INK} strokeWidth={11} />
        <rect x={30} y={190} width={440} height={120} rx={50} fill="#C9A6FF" stroke={INK} strokeWidth={10} />
        {[0, 1, 2].map((i) => (
          <g key={i} transform={`translate(${120 + i * 120},190) rotate(${-12 + i * 12})`}>
            <path d="M-40,0 L0,-150 L40,0 Z" fill={[PINK, "#4FA3D9", YEL][i]} stroke={INK} strokeWidth={7} strokeLinejoin="round" />
            <circle cx={0} cy={-156} r={16} fill="#FFF4E0" stroke={INK} strokeWidth={5} />
            <path d="M-26,-50 L26,-60 M-16,-100 L16,-106" stroke="#FFF4E0" strokeWidth={8} />
          </g>
        ))}
      </Standee>
      <Standee x={960} z={380} w={420} h={560} y={1880} filter={setFilter}>
        <rect x={0} y={300} width={420} height={36} rx={10} fill="#FFF4E0" stroke={INK} strokeWidth={10} />
        <rect x={30} y={336} width={360} height={240} fill={PINK} stroke={INK} strokeWidth={10} />
        <path d="M80,300 V130 Q80,90 110,80 V40 H150 V80 Q180,90 180,130 V300 Z" fill="#7FA03A" stroke={INK} strokeWidth={8} />
        <rect x={86} y={170} width={88} height={70} fill="#FFF4E0" stroke={INK} strokeWidth={5} />
        <text x={130} y={216} textAnchor="middle" fontFamily="Archivo Black" fontSize={26} fill={INK}>FIZZ</text>
        {[0, 1].map((i) => <path key={i} d={`M${230 + i * 90},300 L${220 + i * 90},180 H${300 + i * 90} L${290 + i * 90},300 Z`} fill={i ? "#4FA3D9" : YEL} stroke={INK} strokeWidth={7} />)}
      </Standee>
      {/* detetor principal G.S. (parede do fundo, por cima da mesa) */}
      <Mote x={DET.x} y={DET.y} z={DET.z} size={170}><SmokeDetector led={ledOn} s={1.4} label /></Mote>
      {/* L7 — atmosfera: raio de sol da janela com pó, confetti a cair, fumo das velas apagadas, ondas do alarme */}
      <Standee x={1050} z={-500} w={1300} h={1500} y={1560} opacity={0.12}>
        <polygon points="760,0 1180,0 900,1500 0,1500" fill="#FFF3C4" />
      </Standee>
      {dustMotes("sala", 14, t, 500, 1300, 300, 1200, -600, -200).map((m, i) => (
        <Mote key={i} x={m.x} y={m.y} z={m.z} size={m.s * 2}><circle cx={m.s} cy={m.s} r={m.s / 2} fill="#FFF3C4" opacity={0.8} /></Mote>
      ))}
      {Array.from({ length: 18 }, (_, i) => {
        const fall = 7;
        const k = ((t + random(`cfa${i}`) * fall) % fall) / fall;
        const x = -200 + random(`cfx${i}`) * 1500 + 40 * Math.sin(t * 2 + i);
        return (
          <Mote key={`c${i}`} x={x} y={-150 + 1700 * k} z={-100 - random(`cfz${i}`) * 700} size={30} rot={t * 200 + i * 40}>
            <rect x={4} y={9} width={22} height={12} fill={[PINK, "#4FA3D9", YEL, "#7FA03A"][i % 4]} stroke={INK} strokeWidth={2} />
          </Mote>
        );
      })}
      {out !== null && out < 2.5 && [0, 1, 2, 3].map((i) => {
        const k = Math.min(1, out / 2.5);
        const size = 40 + 90 * k;
        return (
          <Mote key={`sm${i}`} x={CAKE_X - 50 + i * 33 + 20 * Math.sin(t * 3 + i)} y={1150 - 380 * k} z={-215} size={size}>
            <circle cx={size / 2} cy={size / 2} r={size / 2.3} fill="#9A9A9A" stroke={INK} strokeWidth={2} opacity={0.5 * (1 - k)} />
          </Mote>
        );
      })}
      {alarm !== null && [0, 1, 2].map((i) => {
        const k = ((alarm * 2 + i / 3) % 1);
        const size = 160 + 420 * k;
        return (
          <Mote key={`w${i}`} x={DET.x} y={DET.y} z={DET.z + 2} size={size}>
            <circle cx={size / 2} cy={size / 2} r={size / 2 - 6} fill="none" stroke="#FF2B2B" strokeWidth={11} opacity={1 - k} />
          </Mote>
        );
      })}
    </>
  );
};

export const casa_matchy_sala: SceneDef = {
  id: "casa_matchy_sala", name: "Sala da casa do Matchy (festa de anos)", district: "Bairro", defaultLight: "LIGHT_COMEDY",
  layers: ["L1 parede às riscas amarelo/rosa, janela para Stickville (nuvens, quartel ao longe), grinalda HAPPY B-DAY MATCHY!, quadros 1st B-DAY e FIRE DEPT. VISITS 47, cómoda com TV CANDLE SALES",
           "L2 paredes laterais: estante com troféus BEST MATCH 2025 e extintor IN CASE OF MATCHY (esq.), porta EXIT (dir.)",
           "L3 teto com serpentinas, ventoinha a rodar e detetores G.S. (easter egg) + detetor principal G.S. SAFETY CO. com LED",
           "L4 soalho com confetti + tapete redondo rosa",
           "L5 sofá azul, mesa com bolo de 2 andares e 4 velas acesas, presentes FROM: GRANDPA 10x DETECTORS, balões",
           "L6 cadeirão com chapéus de festa (esq.), canto de mesa com FIZZ e copos (dir.)",
           "L7 raio de sol com pó, confetti a cair, fumo das velas, ondas vermelhas do alarme"],
  ambient: ["balões a flutuar", "ventoinha do teto", "chamas das velas", "confetti a cair", "nuvens na janela", "LED do detetor", "pó no raio de sol", "TV a tremeluzir"],
  render: Render,
};
