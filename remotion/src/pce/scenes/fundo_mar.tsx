// Fundo do mar (Stickville / Cais) — 7 camadas, luz LIGHT_COMEDY. Episódio 6 (Matchy can't hide from smoke detectors).
// Cor dominante: azul-turquesa. Easter egg: até debaixo de água há um detetor de fumo (à prova de água) e um caranguejo com outro às costas.
// Movimento ambiente: bolhas a subir, cardume, algas a balançar, raios de luz, cáusticas no chão, caranguejo.
// Eventos (fx dos beats): "alarm" (ondas vermelhas no detetor), "boil" (explosão de vapor e bolhas — Matchy a rebentar debaixo de água).
import React from "react";
import { random } from "remotion";
import { BackWall, Ceiling, Floor, FloorBleed, LeftWall, Mote, RD, RH, RightWall, RW, Standee } from "../Set3D";
import { INK, SceneDef, SceneProps, sinceFx } from "./common";

const DET = { x: 960, y: 700, z: -1100 };

const Detector: React.FC<{ led: boolean; s?: number }> = ({ led, s = 1 }) => (
  <g transform={`scale(${s})`}>
    <circle cx={60} cy={60} r={56} fill="#F4F1E8" stroke={INK} strokeWidth={8} />
    <circle cx={60} cy={60} r={34} fill="none" stroke="#C9C3B2" strokeWidth={5} />
    {Array.from({ length: 8 }, (_, i) => <rect key={i} x={57} y={30} width={6} height={14} rx={3} fill="#C9C3B2" transform={`rotate(${i * 45} 60 60)`} />)}
    <circle cx={60} cy={60} r={11} fill={led ? "#FF2B2B" : "#7A1E1E"} stroke={INK} strokeWidth={4} />
  </g>
);

const Fish: React.FC<{ c: string; s?: number }> = ({ c, s = 1 }) => (
  <g transform={`scale(${s})`}>
    <path d="M0,40 L-34,12 L-34,68 Z" fill={c} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
    <ellipse cx={46} cy={40} rx={56} ry={34} fill={c} stroke={INK} strokeWidth={6} />
    <circle cx={72} cy={32} r={9} fill="#FFFDF5" stroke={INK} strokeWidth={4} /><circle cx={75} cy={32} r={4} fill={INK} />
    <path d="M30,14 Q50,-4 70,12" fill={c} stroke={INK} strokeWidth={5} />
  </g>
);

const Kelp: React.FC<{ h: number; t: number; ph: number; c: string }> = ({ h, t, ph, c }) => {
  const sw = 26 * Math.sin(t * 1.2 + ph);
  return (
    <g>
      <path d={`M0,${h} C${-40 + sw},${h * 0.7} ${40 + sw},${h * 0.4} ${sw * 1.6},0 C${sw * 1.6 + 46},${h * 0.4} ${86 + sw},${h * 0.7} 56,${h} Z`} fill={c} stroke={INK} strokeWidth={7} strokeLinejoin="round" />
    </g>
  );
};

const Render = ({ t, setFilter, beats }: SceneProps) => {
  const alarm = sinceFx(beats, t, "alarm");
  const boil = sinceFx(beats, t, "boil");
  const ledOn = alarm !== null ? Math.sin(t * 28) > 0 : Math.sin(t * 2.2) > 0.85;

  return (
    <>
      {/* L1 — água ao fundo: degradé, raios de luz, recife distante, naufrágio, letreiro DEEP SEA DINER */}
      <BackWall filter={setFilter}>
        <defs>
          <linearGradient id="mgA" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#5FE0E8" /><stop offset="0.45" stopColor="#1F9FCF" /><stop offset="1" stopColor="#0E4F8C" />
          </linearGradient>
        </defs>
        <rect width={RW} height={RH} fill="url(#mgA)" />
        {[0, 1, 2, 3, 4].map((i) => (
          <polygon key={i} points={`${160 + i * 340},0 ${300 + i * 340},0 ${120 + i * 340 + 160 * Math.sin(t * 0.5 + i)},1500 ${-100 + i * 340},1500`} fill="#FFFFFF" opacity={0.10 + 0.05 * Math.sin(t * 0.9 + i)} />
        ))}
        {/* recife distante */}
        <path d={`M0,1500 L0,1220 Q120,1100 240,1230 Q340,1050 460,1220 Q560,1120 700,1240 Q800,1000 940,1230 Q1060,1120 1180,1250 Q1300,1060 1420,1240 Q1560,1120 ${RW},1260 V1500 Z`} fill="#1B7FA8" stroke={INK} strokeWidth={8} strokeLinejoin="round" />
        {/* naufrágio distante */}
        <g transform="translate(1180,920)">
          <path d="M0,260 L40,120 H360 L420,260 Z" fill="#7A4A2E" stroke={INK} strokeWidth={8} strokeLinejoin="round" />
          <rect x={150} y={20} width={14} height={120} fill="#5E3A24" stroke={INK} strokeWidth={5} />
          <path d="M164,30 L260,70 L164,110 Z" fill="#E2402F" stroke={INK} strokeWidth={5} />
          {[0, 1, 2].map((i) => <circle key={i} cx={100 + i * 90} cy={190} r={26} fill="#9FE8F0" stroke={INK} strokeWidth={7} />)}
        </g>
        {/* letreiro */}
        <g transform="translate(140,820) rotate(-3)">
          <rect width={640} height={190} rx={18} fill="#FFF4E0" stroke={INK} strokeWidth={10} />
          <text x={320} y={92} textAnchor="middle" fontFamily="Archivo Black" fontSize={74} fill="#E2402F">DEEP SEA</text>
          <text x={320} y={160} textAnchor="middle" fontFamily="Archivo Black" fontSize={60} fill={INK}>DINER · NO FIRE</text>
          <path d="M120,190 V300 M520,190 V300" stroke={INK} strokeWidth={9} />
        </g>
        <g transform="translate(1060,640)">
          <rect width={430} height={150} rx={14} fill="#FFD23F" stroke={INK} strokeWidth={9} />
          <text x={215} y={66} textAnchor="middle" fontFamily="Archivo Black" fontSize={40} fill={INK}>WATERPROOF</text>
          <text x={215} y={118} textAnchor="middle" fontFamily="Archivo Black" fontSize={40} fill="#E2402F">SMOKE ALARM</text>
        </g>
      </BackWall>
      {/* L3 — superfície vista de baixo */}
      <Ceiling filter={setFilter}>
        <rect width={RW} height={RD} fill="#8CEEF2" />
        {Array.from({ length: 9 }, (_, i) => (
          <path key={i} d={`M0,${i * 210 + 60} Q${RW * 0.25},${i * 210 + 10 + 20 * Math.sin(t * 1.4 + i)} ${RW * 0.5},${i * 210 + 60} T${RW},${i * 210 + 60}`} fill="none" stroke="#FFFFFF" strokeWidth={14} opacity={0.6} />
        ))}
        {/* casco de um barco lá em cima */}
        <path d="M520,760 Q700,980 1000,760 Z" fill="#B5513A" stroke={INK} strokeWidth={10} />
      </Ceiling>
      {/* L2 — paredes de rocha: coral, âncora, DEPTH 30 FT; algas e baú */}
      <LeftWall filter={setFilter}>
        <rect width={RD} height={RH} fill="#2A7CA0" />
        <path d={`M0,300 Q260,200 520,340 T1040,300 T${RD},360 V${RH} H0 Z`} fill="#1F6A8B" stroke={INK} strokeWidth={8} />
        {[0, 1, 2, 3].map((i) => (
          <g key={i} transform={`translate(${220 + i * 360},${1100 - (i % 2) * 120})`}>
            <path d="M0,300 Q-40,160 -20,60 M0,300 Q40,160 60,40 M0,300 Q0,200 20,120" stroke={["#FF6F91", "#FFB347", "#B084F0", "#FF6F91"][i]} strokeWidth={36} strokeLinecap="round" fill="none" />
            <path d="M0,300 Q-40,160 -20,60 M0,300 Q40,160 60,40 M0,300 Q0,200 20,120" stroke={INK} strokeWidth={6} strokeLinecap="round" fill="none" opacity={0.5} />
          </g>
        ))}
        <g transform="translate(980,620)">
          <rect width={300} height={170} rx={12} fill="#FFF4E0" stroke={INK} strokeWidth={8} />
          <text x={150} y={72} textAnchor="middle" fontFamily="Archivo Black" fontSize={44} fill={INK}>DEPTH</text>
          <text x={150} y={134} textAnchor="middle" fontFamily="Archivo Black" fontSize={44} fill="#E2402F">30 FT</text>
        </g>
        <rect y={1500} width={RD} height={RH - 1500} fill="#E9C98A" stroke={INK} strokeWidth={8} />
      </LeftWall>
      <RightWall filter={setFilter}>
        <rect width={RD} height={RH} fill="#2A7CA0" />
        <path d={`M0,360 Q300,230 560,330 T1120,290 T${RD},340 V${RH} H0 Z`} fill="#1F6A8B" stroke={INK} strokeWidth={8} />
        {[0, 1, 2, 3, 4].map((i) => (
          <g key={i} transform={`translate(${200 + i * 300},${1500 - 60 * (i % 3)})`}><Kelp h={760 - 80 * (i % 3)} t={t} ph={i * 1.3} c={["#2FA84F", "#3FBF62", "#259441", "#3FBF62", "#2FA84F"][i]} /></g>
        ))}
        {/* baú do tesouro */}
        <g transform="translate(1000,1290)">
          <rect y={60} width={300} height={170} rx={14} fill="#8A5A3C" stroke={INK} strokeWidth={8} />
          <path d="M0,70 Q150,-70 300,70 Z" fill="#A66F44" stroke={INK} strokeWidth={8} />
          <rect x={126} y={90} width={48} height={64} rx={8} fill="#FFD23F" stroke={INK} strokeWidth={6} />
          <text x={150} y={-20} textAnchor="middle" fontFamily="Archivo Black" fontSize={34} fill="#FFF4E0">TOASTS</text>
        </g>
        <rect y={1500} width={RD} height={RH - 1500} fill="#E9C98A" stroke={INK} strokeWidth={8} />
      </RightWall>
      {/* L4 — chão de areia com ondulações e cáusticas */}
      <FloorBleed color="#E9C98A" />
      <Floor filter={setFilter}>
        <rect width={RW} height={RD} fill="#F2D49B" />
        {Array.from({ length: 14 }, (_, i) => (
          <path key={i} d={`M0,${i * 140 + 40} Q${RW * 0.25},${i * 140} ${RW * 0.5},${i * 140 + 40} T${RW},${i * 140 + 40}`} fill="none" stroke="#D9B473" strokeWidth={12} />
        ))}
        {Array.from({ length: 22 }, (_, i) => (
          <ellipse key={i} cx={(random(`cx${i}`) * RW + t * 30 * (1 + random(`cs${i}`))) % RW} cy={random(`cy${i}`) * RD} rx={90 + 60 * random(`cr${i}`)} ry={40 + 20 * random(`cq${i}`)} fill="#FFFFFF" opacity={0.28 + 0.12 * Math.sin(t * 2 + i)} />
        ))}
        {/* conchas e estrelas-do-mar */}
        {[[300, 400], [900, 900], [1400, 500], [700, 1500]].map(([x, y], i) => (
          <circle key={i} cx={x} cy={y} r={26} fill={["#FF6F91", "#FFB347", "#B084F0", "#FF6F91"][i]} stroke={INK} strokeWidth={7} />
        ))}
      </Floor>
      {/* L5 — naufrágio, rocha com detetor, coral */}
      <Standee x={1180} z={-640} w={560} h={640} filter={setFilter}>
        <path d="M20,600 L80,300 H520 L560,600 Z" fill="#7A4A2E" stroke={INK} strokeWidth={9} strokeLinejoin="round" />
        {[0, 1, 2].map((i) => <circle key={i} cx={150 + i * 130} cy={430} r={36} fill="#9FE8F0" stroke={INK} strokeWidth={8} />)}
        <path d="M280,300 V60" stroke={INK} strokeWidth={10} />
        <path d="M280,70 L420,130 L280,190 Z" fill="#E2402F" stroke={INK} strokeWidth={7} />
        <text x={340} y={150} textAnchor="middle" fontFamily="Archivo Black" fontSize={20} fill="#FFF4E0" transform="rotate(8 340 150)">SMOKE</text>
      </Standee>
      <Standee x={-60} z={-620} w={380} h={520} filter={setFilter}>
        <path d="M30,500 Q-10,300 30,150 Q120,60 230,150 Q300,300 340,500 Z" fill="#6E8A9C" stroke={INK} strokeWidth={9} strokeLinejoin="round" />
        <g transform="translate(110,230)"><Detector led={ledOn} s={1.0} /></g>
        <text x={190} y={200} textAnchor="middle" fontFamily="Archivo Black" fontSize={26} fill="#FFF4E0">BLUB</text>
      </Standee>
      <Standee x={430} z={-820} w={420} h={460} filter={setFilter}>
        {[0, 1, 2].map((i) => (
          <path key={i} d={`M${100 + i * 110},460 Q${60 + i * 110},300 ${80 + i * 110},180 Q${120 + i * 110},300 ${140 + i * 110},460 Z`} fill={["#FF6F91", "#FFB347", "#B084F0"][i]} stroke={INK} strokeWidth={8} strokeLinejoin="round" />
        ))}
      </Standee>
      <Mote x={DET.x} y={DET.y} z={DET.z} size={150}><Detector led={ledOn} s={1.25} /></Mote>
      {/* L6 — primeiro plano (parallax): algas grandes à esquerda, rocha com caranguejo à direita */}
      <Standee x={90} z={330} w={420} h={900} y={1860} filter={setFilter}>
        <g transform="translate(120,0)"><Kelp h={900} t={t} ph={0.4} c="#2FA84F" /></g>
        <g transform="translate(250,160)"><Kelp h={740} t={t} ph={2.1} c="#3FBF62" /></g>
      </Standee>
      <Standee x={1040} z={330} w={420} h={420} y={1900} filter={setFilter}>
        <path d="M0,420 Q20,180 160,150 Q320,160 420,420 Z" fill="#5C7A8E" stroke={INK} strokeWidth={10} strokeLinejoin="round" />
        <g transform={`translate(${190 + 40 * Math.sin(t * 1.2)},120)`}>
          <ellipse cx={60} cy={50} rx={70} ry={44} fill="#E2402F" stroke={INK} strokeWidth={8} />
          <path d="M-20,30 Q-60,-20 -20,-40 M140,30 Q180,-20 140,-40" stroke={INK} strokeWidth={9} fill="#E2402F" />
          <circle cx={36} cy={20} r={9} fill="#FFFDF5" stroke={INK} strokeWidth={4} /><circle cx={84} cy={20} r={9} fill="#FFFDF5" stroke={INK} strokeWidth={4} />
          <g transform="translate(18,-60) scale(0.5)"><Detector led={ledOn} /></g>
        </g>
      </Standee>
      {/* L7 — atmosfera: raio de luz, cardume, bolhas, explosão de vapor/bolhas */}
      <Standee x={640} z={-420} w={1200} h={1500} y={1500} opacity={0.12}>
        <polygon points="420,0 700,0 1100,1500 200,1500" fill="#FFFFFF" />
      </Standee>
      {[0, 1, 2, 3, 4, 5].map((i) => {
        const dir = i % 2 ? -1 : 1;
        const x = (((t * (70 + 25 * i) * dir + i * 380) % 2400) + 2400) % 2400 - 500;
        return (
          <Mote key={`fi${i}`} x={x} y={520 + (i * 150) % 760 + 20 * Math.sin(t * 2 + i)} z={-900 + i * 140} size={200}>
            <g transform={dir < 0 ? "translate(200,0) scale(-1,1)" : undefined}><g transform="translate(40,20) scale(0.8)"><Fish c={["#FFB347", "#FF6F91", "#FFD23F", "#7FD66A", "#B084F0", "#FF8F5A"][i]} /></g></g>
          </Mote>
        );
      })}
      {Array.from({ length: 26 }, (_, i) => {
        const life = 5 + 3 * random(`bl${i}`);
        const age = (t + random(`bo${i}`) * life) % life;
        const k = age / life;
        const size = 26 + 50 * random(`bs${i}`);
        return (
          <Mote key={`b${i}`} x={-300 + random(`bx${i}`) * 1700 + 30 * Math.sin(t * 2 + i)} y={1500 - 1700 * k} z={-1000 + random(`bz${i}`) * 1300} size={size}>
            <circle cx={size / 2} cy={size / 2} r={size / 2 - 3} fill="#FFFFFF" fillOpacity={0.18} stroke="#FFFFFF" strokeWidth={3} opacity={0.9} />
          </Mote>
        );
      })}
      {boil !== null && Array.from({ length: 22 }, (_, i) => {
        const k = Math.min(boil / 1.6, 1);
        const a = random(`ba${i}`) * Math.PI * 2;
        const d = (200 + 700 * random(`bd${i}`)) * k;
        const size = 90 + 220 * random(`bq${i}`) * (0.4 + k);
        return (
          <Mote key={`e${i}`} x={540 + Math.cos(a) * d} y={1000 + Math.sin(a) * d * 0.8 - 220 * k} z={-100 + random(`bz2${i}`) * 200} size={size}>
            <circle cx={size / 2} cy={size / 2} r={size / 2 - 4} fill="#FFFFFF" fillOpacity={0.35 * (1 - k)} stroke="#FFFFFF" strokeWidth={6} opacity={1 - k * 0.8} />
          </Mote>
        );
      })}
      {boil !== null && (
        <Mote x={540} y={1000} z={-120} size={1300}>
          <circle cx={650} cy={650} r={640 * Math.min(boil / 0.5, 1)} fill="#FFFFFF" opacity={0.5 * Math.max(0, 1 - boil / 0.9)} />
        </Mote>
      )}
      {alarm !== null && [0, 1, 2].map((i) => {
        const k = ((alarm * 2 + i / 3) % 1);
        const size = 160 + 560 * k;
        return (
          <Mote key={`w${i}`} x={DET.x} y={DET.y} z={DET.z + 6} size={size}>
            <circle cx={size / 2} cy={size / 2} r={size / 2 - 8} fill="none" stroke="#FF2B2B" strokeWidth={14 * (1 - k) + 4} opacity={0.95 * (1 - k)} />
          </Mote>
        );
      })}
    </>
  );
};

export const fundo_mar: SceneDef = {
  id: "fundo_mar", name: "Fundo do mar", district: "Cais", defaultLight: "LIGHT_COMEDY",
  layers: ["L1 água com raios de luz, recife distante, naufrágio, letreiros DEEP SEA DINER e WATERPROOF SMOKE ALARM",
           "L2 paredes de rocha: coral, DEPTH 30 FT; algas e baú TOASTS",
           "L3 superfície vista de baixo com ondas e barco",
           "L4 areia com ondulações, cáusticas animadas, conchas e estrelas-do-mar",
           "L5 naufrágio com bandeira, rocha BLUB com detetor de fumo, coral, detetor principal",
           "L6 algas gigantes a balançar (esq.) e rocha com caranguejo que leva um detetor às costas (dir.)",
           "L7 cardume, bolhas, raio de luz, explosão de bolhas (fx boil), ondas do alarme (fx alarm)"],
  ambient: ["bolhas a subir", "cardume a passar", "algas a balançar", "cáusticas no chão", "caranguejo a andar"],
  render: Render,
};
