// Peças reutilizáveis dos cenários (estilo Palitoons: contorno grosso #1B1B1B, cor chapada, sombra suave).
import React from "react";
import { random } from "remotion";
import type { Beat, Episode } from "../types";
import type { Light } from "../lighting";
import { Standee } from "../Set3D";

export const INK = "#1B1B1B";

export type SceneProps = {
  t: number; frame: number; fps: number; light: Light; ep: Episode;
  setFilter: string;        // filtro do cenário (luz de fundo + foco)
  flick: number;            // oscilação de luz (cinema)
  beats: Beat[];            // beats deste cenário (para eventos)
  meter: number | null;     // valor do medidor (se o cenário tiver)
  focusX: number;           // x da personagem em foco (para focos de luz)
};

export type SceneDef = {
  id: string; name: string; district: string; layers: string[]; ambient: string[];
  defaultLight: string; render: (p: SceneProps) => React.ReactElement;
};

/** Soalho de madeira visto de cima (u × v) */
export const Parquet: React.FC<{ w: number; h: number; a: string; b: string; plank?: number }> = ({ w, h, a, b, plank = 70 }) => (
  <>
    <rect width={w} height={h} fill={a} />
    {Array.from({ length: Math.ceil(h / plank) }, (_, r) => (
      <g key={r}>
        <path d={`M0,${r * plank} H${w}`} stroke="#00000030" strokeWidth={4} />
        {Array.from({ length: Math.ceil(w / 260) + 1 }, (_, c) => {
          const x = c * 260 + (r % 2) * 130;
          return <g key={c}>
            <rect x={x} y={r * plank} width={260} height={plank} fill={(r + c) % 3 === 0 ? b : "none"} />
            <path d={`M${x},${r * plank} v${plank}`} stroke="#00000028" strokeWidth={3} />
          </g>;
        })}
      </g>
    ))}
  </>
);

/** Ladrilho (xadrez) visto de cima */
export const Tiles: React.FC<{ w: number; h: number; a: string; b: string; s?: number }> = ({ w, h, a, b, s = 120 }) => (
  <>
    <rect width={w} height={h} fill={a} />
    {Array.from({ length: Math.ceil(h / s) }, (_, r) => Array.from({ length: Math.ceil(w / s) }, (_, c) =>
      (r + c) % 2 ? <rect key={`${r}-${c}`} x={c * s} y={r * s} width={s} height={s} fill={b} /> : null))}
  </>
);

/** Prateleira cheia de livros (cores determinísticas) */
export const BookShelf: React.FC<{ w: number; h: number; seed: string; wood?: string; rows?: number }> = ({ w, h, seed, wood = "#8A5A3C", rows = 5 }) => {
  const rh = (h - 30) / rows;
  const cols = ["#E2402F", "#4FA3D9", "#7FA03A", "#FFD23F", "#B388FF", "#FF8A3D", "#F4EFE0", "#3B6BD9"];
  return (
    <>
      <rect x={0} y={0} width={w} height={h} rx={10} fill={wood} stroke={INK} strokeWidth={8} />
      {Array.from({ length: rows }, (_, r) => {
        const y0 = 15 + r * rh;
        let x = 22;
        const books = [];
        let i = 0;
        while (x < w - 40) {
          const bw = 22 + random(`${seed}${r}${i}w`) * 26;
          const bh = rh * (0.62 + random(`${seed}${r}${i}h`) * 0.3);
          const tilt = random(`${seed}${r}${i}t`) > 0.9 ? -8 : 0;
          books.push(<rect key={i} x={x} y={y0 + rh - 10 - bh} width={bw} height={bh} fill={cols[Math.floor(random(`${seed}${r}${i}c`) * cols.length)]}
            stroke={INK} strokeWidth={4} transform={tilt ? `rotate(${tilt} ${x} ${y0 + rh - 10})` : undefined} />);
          x += bw + 3; i++;
        }
        return <g key={r}><rect x={14} y={y0} width={w - 28} height={rh - 8} fill="#5B3A24" />{books}
          <rect x={8} y={y0 + rh - 12} width={w - 16} height={14} fill={wood} stroke={INK} strokeWidth={5} /></g>;
      })}
    </>
  );
};

/** Candeeiro pendurado (balança com o tempo) */
export const HangingLamp: React.FC<{ t: number; phase: number; glow: string; len?: number }> = ({ t, phase, glow, len = 300 }) => {
  const a = 3 * Math.sin(t * 1.6 + phase);
  return (
    <g transform={`rotate(${a.toFixed(2)} 100 0)`}>
      <path d={`M100,0 V${len}`} stroke={INK} strokeWidth={6} />
      <ellipse cx={100} cy={len + 70} rx={150} ry={90} fill={glow} opacity={0.25} />
      <path d={`M40,${len + 50} L160,${len + 50} L130,${len} L70,${len} Z`} fill="#2E7D4F" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
      <ellipse cx={100} cy={len + 52} rx={44} ry={12} fill="#FFF3C4" stroke={INK} strokeWidth={4} />
    </g>
  );
};

/** Partículas de pó a flutuar num raio de luz (coordenadas do mundo) */
export const dustMotes = (seed: string, n: number, t: number, x0: number, x1: number, y0: number, y1: number, zMin: number, zMax: number) =>
  Array.from({ length: n }, (_, i) => {
    const bx = x0 + random(`${seed}x${i}`) * (x1 - x0);
    const by = y0 + random(`${seed}y${i}`) * (y1 - y0);
    const z = zMin + random(`${seed}z${i}`) * (zMax - zMin);
    return { x: bx + 30 * Math.sin(t * 0.7 + i), y: by + ((t * 20 + i * 40) % 160) - 80, z, s: 6 + random(`${seed}s${i}`) * 8 };
  });

export const beatAt = (beats: Beat[], t: number) => beats.find((b) => t >= b.t0 && t < b.t1);
export const sinceFx = (beats: Beat[], t: number, fx: string) => {
  const b = beats.filter((x) => x.fx.includes(fx) && t >= x.t0).pop();
  return b ? t - b.t0 : null;
};

/** Detetor de fumo "G.S. SAFETY CO." (o Avô instalou-os todos — elemento recorrente do Episódio 6). label = autocolante legível por baixo. */
export const SmokeDetector: React.FC<{ led: boolean; s?: number; label?: boolean }> = ({ led, s = 1, label = false }) => (
  <g transform={`scale(${s})`}>
    <circle cx={60} cy={60} r={56} fill="#F4F1E8" stroke={INK} strokeWidth={8} />
    <circle cx={60} cy={60} r={34} fill="none" stroke="#C9C3B2" strokeWidth={5} />
    {Array.from({ length: 8 }, (_, i) => <rect key={i} x={57} y={30} width={6} height={14} rx={3} fill="#C9C3B2" transform={`rotate(${i * 45} 60 60)`} />)}
    <circle cx={60} cy={60} r={11} fill={led ? "#FF2B2B" : "#7A1E1E"} stroke={INK} strokeWidth={4} />
    {led && <circle cx={60} cy={60} r={24} fill="#FF2B2B" opacity={0.35} />}
    <text x={60} y={100} textAnchor="middle" fontFamily="Archivo Black" fontSize={13} fill="#E2402F">G.S.</text>
    {label && <g transform="translate(60,128)">
      <rect x={-70} y={0} width={140} height={34} rx={6} fill="#FFD23F" stroke={INK} strokeWidth={4} />
      <text x={0} y={23} textAnchor="middle" fontFamily="Archivo Black" fontSize={15} fill={INK}>G.S. SAFETY CO.</text>
    </g>}
  </g>
);


/** Porta PUSH (Ep. 7): a placa avisa sempre antes do Matchy; abre quando um beat com id "open" começa; a placa pisca no beat "flash". */
export const PushDoor: React.FC<{ x: number; z?: number; t: number; beats: Beat[]; filter?: string; leaf?: string; trim?: string; above?: string; w?: number; h?: number; signY?: number }> = ({
  x, z = -300, t, beats, filter, leaf = "#B7743F", trim = "#6B3E1E", above, w = 440, h = 900, signY = 300,
}) => {
  const openAt = beats.find((b) => b.id.includes("open"))?.t0 ?? 1e9;
  const flashB = beats.find((b) => b.id.includes("flash"));
  const pullAt = beats.find((b) => b.id.includes("pull"))?.t0 ?? 1e9;
  const isPull = t >= pullAt;
  const p = isPull ? 0 : Math.min(1, Math.max(0, (t - openAt) / 0.35));
  const open = 1 - Math.pow(1 - p, 3);
  const rattle = p === 0 ? Math.sin(t * 41) * 1.6 : 0;
  const lw = w - 80;
  const lx = 40 + lw * open * 0.82;       // a folha roda sobre a dobradiça (direita)
  const fl = flashB ? Math.max(0, 1 - (t - flashB.t0) / 0.6) : 0;
  const flashing = flashB && !isPull && t >= flashB.t0 && t < flashB.t1 + 1;
  const pulse = flashing ? 1 + 0.12 * Math.sin((t - flashB!.t0) * 22) : 1;
  const signFill = flashing && Math.floor((t - flashB!.t0) * 8) % 2 === 0 ? "#FFF6D8" : "#FFD23F";
  return (
    <Standee x={x} z={z} w={w} h={h} filter={filter}>
      <rect x={14} y={30} width={w - 28} height={h - 30} rx={16} fill={trim} stroke={INK} strokeWidth={9} />
      {above && <text x={w / 2} y={22} textAnchor="middle" fontFamily="Archivo Black" fontSize={44} fill="#4CFF7A">{above}</text>}
      <rect x={40} y={56} width={lw} height={h - 56} fill="#2A1A33" />
      {open > 0.02 && <rect x={40} y={56} width={lw} height={h - 56} fill="#FFE9A8" opacity={0.55 * open} />}
      <g transform={`translate(${lx - 40 + 40},0)`}>
        <polygon points={`${40 + (lw - lw * open * 0.82) * 0},56 ${40 + lw * (1 - open * 0.82)},${56 + 26 * open} ${40 + lw * (1 - open * 0.82)},${h - 26 * open} 40,${h}`} fill="none" />
      </g>
      <g transform={`rotate(${rattle} ${w - 40} ${h / 2})`}>
        <polygon points={`40,56 ${40 + lw * (1 - open * 0.8)},${56 + 40 * open} ${40 + lw * (1 - open * 0.8)},${h - 40 * open} 40,${h}`} fill={leaf} stroke={INK} strokeWidth={9} strokeLinejoin="round" />
        {open < 0.6 && <>
          <rect x={72} y={110} width={lw - 64} height={250} rx={10} fill="none" stroke="#00000033" strokeWidth={8} />
          <rect x={72} y={430} width={lw - 64} height={380} rx={10} fill="none" stroke="#00000033" strokeWidth={8} />
          {/* maçaneta de puxar: convida a puxar */}
          <rect x={58} y={470} width={22} height={150} rx={10} fill="#D8DCE3" stroke={INK} strokeWidth={7} />
          {/* placa PUSH */}
          <g transform={`translate(${40 + lw * 0.5},${signY}) scale(${pulse})`} opacity={1 - open * 1.6}>
            <rect x={-118} y={-52} width={236} height={104} rx={14} fill={signFill} stroke={INK} strokeWidth={8} />
            <text x={-14} y={22} textAnchor="middle" fontFamily="Archivo Black" fontSize={62} fill="#B3261E">{isPull ? "PULL" : "PUSH"}</text>
            <path d={isPull ? "M-70,0 h-34 m14,-16 l-16,16 l16,16" : "M70,0 h34 m-14,-16 l16,16 l-16,16"} stroke="#B3261E" strokeWidth={9} fill="none" strokeLinecap="round" strokeLinejoin="round" />
          </g>
        </>}
      </g>
      {fl > 0 && <circle cx={w / 2} cy={signY} r={140 * (1 - fl) + 60} fill="none" stroke="#FFD23F" strokeWidth={10} opacity={fl} />}
    </Standee>
  );
};
