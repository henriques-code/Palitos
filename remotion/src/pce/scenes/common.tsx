// Peças reutilizáveis dos cenários (estilo Palitoons: contorno grosso #1B1B1B, cor chapada, sombra suave).
import React from "react";
import { random } from "remotion";
import type { Beat, Episode } from "../types";
import type { Light } from "../lighting";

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
