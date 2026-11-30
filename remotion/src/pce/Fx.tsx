// Efeitos visuais por beat (YAML `fx:`): no espaço 3D, determinísticos (mesma semente → mesmo resultado).
import React from "react";
import { random } from "remotion";
import { FLOOR_Y } from "./camera";
import { Mote } from "./Set3D";

type FxProps = { t: number; x: number; y: number; seed: string };

const gravityPath = (seed: string, i: number, t: number, x: number, y: number, spread: number, up: number) => {
  const vx = (random(`${seed}-vx-${i}`) - 0.5) * spread;
  const vy = -up * (0.6 + 0.6 * random(`${seed}-vy-${i}`));
  const vz = (random(`${seed}-vz-${i}`) - 0.3) * 500;
  return { px: x + vx * t, py: Math.min(FLOOR_Y - 10, y + vy * t + 1400 * t * t), pz: vz * t, rot: 400 * t * (random(`${seed}-r-${i}`) - 0.5) };
};

export const PopcornBurst = ({ t, x, y, seed }: FxProps) => (
  <>{Array.from({ length: 28 }, (_, i) => {
    const p = gravityPath(seed, i, t, x, y, 1500, 1500);
    return <Mote key={i} x={p.px} y={p.py} z={p.pz} size={46} rot={p.rot}>
      <path d="M23,6 c8,-6 18,2 14,10 c10,2 8,16 -2,16 c0,10 -14,12 -18,4 c-10,4 -16,-8 -8,-14 c-6,-8 4,-18 14,-16z" fill="#FFF6DA" stroke="#1B1B1B" strokeWidth={3} />
    </Mote>;
  })}</>
);

export const BooksFly = ({ t, x, y, seed }: FxProps) => (
  <>{Array.from({ length: 9 }, (_, i) => {
    const p = gravityPath(seed, i, t, x, y - 200, 1300, 1300);
    const col = ["#E2402F", "#4FA3D9", "#7FA03A", "#FFD23F"][i % 4];
    return <Mote key={i} x={p.px} y={p.py} z={p.pz - 300} size={90} rot={p.rot * 2}>
      <rect x={10} y={25} width={70} height={42} rx={4} fill={col} stroke="#1B1B1B" strokeWidth={5} />
      <path d="M45,25 v42" stroke="#F4EFE0" strokeWidth={6} />
    </Mote>;
  })}</>
);

export const Confetti = ({ t, seed }: FxProps) => (
  <>{Array.from({ length: 60 }, (_, i) => {
    const x0 = random(`${seed}-cx-${i}`) * 1400 - 160;
    const z = -random(`${seed}-cz-${i}`) * 900 + 200;
    const y = -200 + (t * (420 + 300 * random(`${seed}-cs-${i}`))) % 1900;
    const col = ["#FF4F8B", "#FFD23F", "#4FC3F7", "#43D17A", "#B388FF"][i % 5];
    return <Mote key={i} x={x0 + 40 * Math.sin(t * 4 + i)} y={y} z={z} size={26} rot={t * 500 + i * 33}>
      <rect x={4} y={8} width={18} height={10} fill={col} />
    </Mote>;
  })}</>
);

export const TinyPuff = ({ t, x, y }: FxProps) => {
  const k = Math.min(1, t / 0.5);
  return <Mote x={x + 120 + 60 * k} y={y - 40 * k} z={-20} size={120}>
    <g opacity={1 - k * 0.7}>
      <circle cx={60} cy={60} r={18 + 16 * k} fill="#B9D77A" stroke="#6E8C2E" strokeWidth={4} />
      <circle cx={84} cy={66} r={10 + 10 * k} fill="#B9D77A" stroke="#6E8C2E" strokeWidth={3} />
    </g>
  </Mote>;
};

/** Onda de choque no ecrã (2D), centrada no ponto projetado da personagem. */
export const Shockwave: React.FC<{ t: number; sx: number; sy: number }> = ({ t, sx, sy }) => {
  if (t > 0.45) return null;
  const k = t / 0.45;
  return <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
    <circle cx={sx} cy={sy} r={60 + 900 * k} fill="none" stroke="#FFFFFF" strokeWidth={40 * (1 - k)} opacity={0.75 * (1 - k)} />
    <circle cx={sx} cy={sy} r={30 + 620 * k} fill="none" stroke="#B9D77A" strokeWidth={22 * (1 - k)} opacity={0.6 * (1 - k)} />
  </svg>;
};

export const FX3D: Record<string, (p: FxProps) => React.ReactElement> = {
  popcorn_burst: PopcornBurst, books_fly: BooksFly, confetti: Confetti, tiny_puff: TinyPuff,
};

/** Comando de consola a voar (E5): parte da mão de quem o segurava, em arco, a rodar; fica em cima de tudo (z grande). */
export const Flyer: React.FC<{ t: number; x: number; y: number; vx: number; vy: number; g: number; spin: number }> = ({ t, x, y, vx, vy, g, spin }) => {
  const px = x + vx * t, py = y + vy * t + 0.5 * g * t * t;
  return (
    <Mote x={px} y={py} z={260 + 120 * t} size={190} rot={spin * t}>
      <g transform="translate(95,95) scale(1.5) translate(-60,-40)">
        <path d="M18,14 H102 Q118,14 118,34 Q118,70 98,70 Q84,70 76,56 H44 Q36,70 22,70 Q2,70 2,34 Q2,14 18,14 Z" fill="#E8E8EE" stroke="#1B1B1B" strokeWidth={6} strokeLinejoin="round" />
        <path d="M24,30 V52 M13,41 H35" stroke="#1B1B1B" strokeWidth={7} strokeLinecap="round" />
        <circle cx={92} cy={32} r={7} fill="#E2402F" stroke="#1B1B1B" strokeWidth={3} />
        <circle cx={104} cy={44} r={7} fill="#4FA3D9" stroke="#1B1B1B" strokeWidth={3} />
        <circle cx={80} cy={44} r={7} fill="#FFD23F" stroke="#1B1B1B" strokeWidth={3} />
      </g>
    </Mote>
  );
};
