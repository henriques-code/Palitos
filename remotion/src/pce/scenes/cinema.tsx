// Cinema Stickplex — 7 camadas, luz LIGHT_CINEMA. A câmara é o ECRÃ: vemos a plateia de frente.
// Movimento ambiente: feixe do projetor a cintilar, luz do filme a mudar de cor, cabeças do público a mexer.
import React from "react";
import { BackWall, Ceiling, Floor, LeftWall, Mote, RD, RH, RightWall, RW, Standee } from "../Set3D";
import { PushDoor, INK, SceneDef, SceneProps, dustMotes } from "./common";

const Seat: React.FC<{ w?: number; h?: number; col?: string }> = ({ w = 220, h = 300, col = "#B3242E" }) => (
  <>
    <rect x={10} y={0} width={w - 20} height={h * 0.72} rx={40} fill={col} stroke={INK} strokeWidth={7} />
    <rect x={26} y={18} width={w - 52} height={h * 0.5} rx={30} fill="#D23A44" />
    <rect x={0} y={h * 0.62} width={w} height={h * 0.2} rx={20} fill={col} stroke={INK} strokeWidth={7} />
    <rect x={w * 0.2} y={h * 0.82} width={w * 0.6} height={h * 0.18} fill="#3A1418" stroke={INK} strokeWidth={6} />
  </>
);

const Row: React.FC<{ n: number; t: number; seed: number; heads: boolean }> = ({ n, t, seed, heads }) => (
  <>
    {Array.from({ length: n }, (_, i) => {
      const x = i * 230;
      const head = heads && (i * 7 + seed) % 3 !== 0;
      const bob = 4 * Math.sin(t * 2 + i * 1.7 + seed);
      return <g key={i} transform={`translate(${x},0)`}>
        {head && <g transform={`translate(0,${bob})`}>
          <ellipse cx={110} cy={70} rx={70} ry={66} fill="#20253A" />
          <rect x={80} y={120} width={60} height={60} fill="#20253A" />
        </g>}
        <g transform="translate(0,110)"><Seat /></g>
      </g>;
    })}
  </>
);

const Render = ({ t, setFilter, beats }: SceneProps) => {
  const hue = (t * 40) % 360;
  const beam = 0.16 + 0.05 * Math.sin(t * 23) + 0.03 * Math.sin(t * 7);
  return (
    <>
      {/* L1 — fundo: parede escura, janela do projetor, EXIT */}
      <BackWall filter={setFilter}>
        <rect width={RW} height={RH} fill="#1B1E2E" />
        {Array.from({ length: 12 }, (_, i) => <rect key={i} x={i * 150} y={0} width={70} height={RH} fill="#22263A" />)}
        <rect x={780} y={300} width={200} height={110} rx={10} fill="#FFF7D0" stroke={INK} strokeWidth={8} />
        <rect x={250} y={260} width={240} height={90} rx={12} fill="#0E3B1E" stroke={INK} strokeWidth={6} />
        <text x={370} y={322} textAnchor="middle" fontFamily="Archivo Black" fontSize={50} fill="#4CFF7A">EXIT</text>
      </BackWall>
      <Ceiling filter={setFilter}>
        <rect width={RW} height={RD} fill="#121522" />
        {Array.from({ length: 40 }, (_, i) => <circle key={i} cx={(i * 397) % RW} cy={(i * 211) % RD} r={5} fill="#FFF3C4" opacity={0.5 + 0.5 * Math.sin(t * 3 + i)} />)}
      </Ceiling>
      {/* L2 — paredes laterais: painéis acústicos + arandelas */}
      <LeftWall filter={setFilter}>
        <rect width={RD} height={RH} fill="#3A1C2A" />
        {Array.from({ length: 7 }, (_, i) => <rect key={i} x={80 + i * 260} y={300} width={200} height={1100} rx={20} fill="#4E2436" stroke={INK} strokeWidth={6} />)}
        {Array.from({ length: 4 }, (_, i) => <g key={i}><path d={`M${210 + i * 480},560 l-40,70 h80 z`} fill="#FFD27A" stroke={INK} strokeWidth={5} />
          <ellipse cx={210 + i * 480} cy={600} rx={90} ry={110} fill="#FFD27A" opacity={0.18} /></g>)}
      </LeftWall>
      <RightWall filter={setFilter}>
        <rect width={RD} height={RH} fill="#3A1C2A" />
        {Array.from({ length: 7 }, (_, i) => <rect key={i} x={80 + i * 260} y={300} width={200} height={1100} rx={20} fill="#4E2436" stroke={INK} strokeWidth={6} />)}
      </RightWall>
      {/* L4 — chão: alcatifa com luzes de corredor */}
      <Floor filter={setFilter}>
        <rect width={RW} height={RD} fill="#2A1A3A" />
        {Array.from({ length: 30 }, (_, i) => <circle key={i} cx={(i * 113) % RW} cy={(i * 271) % RD} r={14} fill="#3B2752" />)}
        {Array.from({ length: 8 }, (_, i) => <circle key={i} cx={RW / 2 - 40} cy={i * 240 + 60} r={10} fill="#FFC94D" />)}
      </Floor>
      {/* L3 — meio: filas de cadeiras em degraus com público (cabeças a mexer) */}
      {[{ z: -900, y: 1250, s: 0 }, { z: -650, y: 1350, s: 1 }, { z: -400, y: 1450, s: 2 }].map((r) => (
        <Standee key={r.z} x={540} z={r.z} w={1840} h={420} y={r.y + 120} filter={setFilter}>
          <rect x={0} y={330} width={1840} height={90} fill="#1A1424" stroke={INK} strokeWidth={6} />
          <Row n={8} t={t} seed={r.s} heads />
        </Standee>
      ))}
      {/* cadeiras onde a Olive e o Gus estão sentados (atrás deles) */}
      {[330, 720].map((x) => <Standee key={x} x={x} z={-40} w={300} h={520} filter={setFilter}>
        <rect x={20} y={0} width={260} height={400} rx={60} fill="#B3242E" stroke={INK} strokeWidth={8} />
        <rect x={40} y={26} width={220} height={300} rx={46} fill="#D23A44" />
        <rect x={0} y={360} width={300} height={100} rx={26} fill="#B3242E" stroke={INK} strokeWidth={8} />
      </Standee>)}
      {/* L6 — primeiro plano: braços da cadeira com pipocas e bebida */}
      <Standee x={-30} z={420} w={300} h={420} filter={setFilter}>
        <rect x={0} y={260} width={300} height={160} rx={30} fill="#7A1820" stroke={INK} strokeWidth={8} />
        <path d="M60,260 L80,40 H220 L240,260 Z" fill="#FFFFFF" stroke={INK} strokeWidth={7} />
        {[0, 1, 2, 3].map((i) => <path key={i} d={`M${90 + i * 36},40 l-6,220`} stroke="#E2232E" strokeWidth={14} />)}
        {Array.from({ length: 9 }, (_, i) => <circle key={i} cx={90 + (i % 5) * 30} cy={30 - Math.floor(i / 5) * 24} r={22} fill="#FFF6DA" stroke={INK} strokeWidth={4} />)}
      </Standee>
      <Standee x={1130} z={420} w={260} h={460} filter={setFilter}>
        <rect x={0} y={300} width={260} height={160} rx={30} fill="#7A1820" stroke={INK} strokeWidth={8} />
        <path d="M70,300 L60,90 H200 L190,300 Z" fill="#4FA3D9" stroke={INK} strokeWidth={7} />
        <rect x={52} y={70} width={156} height={30} rx={8} fill="#F4F6FA" stroke={INK} strokeWidth={6} />
        <path d="M150,70 L190,0" stroke="#FF7EB6" strokeWidth={10} />
      </Standee>
      {/* L7 — atmosfera: feixe do projetor (cintila) + luz do filme a mudar de cor + pó no feixe */}
      <PushDoor x={600} t={t} beats={beats} filter={setFilter} leaf="#8E1F2B" trim="#3A1418" above="EXIT" signY={120} />
      <Standee x={880} z={-1000} w={1500} h={1500} y={1500} opacity={beam}>
        <polygon points="740,0 800,0 1500,1500 0,1500" fill="#DDEBFF" />
      </Standee>
      <Standee x={540} z={300} w={2600} h={2100} opacity={0.12}>
        <rect width={2600} height={2100} fill={`hsl(${hue},80%,60%)`} />
      </Standee>
      {dustMotes("cin", 20, t, 400, 1300, 300, 1200, -900, -200).map((m, i) => (
        <Mote key={i} x={m.x} y={m.y} z={m.z} size={m.s * 2}><circle cx={m.s} cy={m.s} r={m.s / 2} fill="#DDEBFF" opacity={0.7} /></Mote>
      ))}
    </>
  );
};

export const cinema: SceneDef = {
  id: "cinema", name: "Cinema Stickplex", district: "Avenida", defaultLight: "LIGHT_CINEMA",
  layers: ["L1 parede escura, janela do projetor, EXIT + teto estrelado", "L2 painéis acústicos e arandelas", "L3 3 filas de cadeiras com público",
           "L4 alcatifa + luzes do corredor + sombras", "L5 personagens sentadas", "L6 pipocas e bebida nos braços da cadeira", "L7 feixe do projetor + luz do filme + pó"],
  ambient: ["feixe a cintilar", "luz do filme a mudar de cor", "cabeças do público a mexer", "estrelas do teto"],
  render: Render,
};
