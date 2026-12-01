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


/** Submarino de brinquedo amarelo (EP06, fundo do mar): desce do topo e fica a balançar ao lado da personagem. */
const Sub = ({ x, y, rot, flame }: { x: number; y: number; rot: number; flame: number }) => (
  <Mote x={x} y={y} z={-40} size={320} rot={rot}>
    <g transform="translate(160,170)">
      {flame > 0 && <path d={`M-105,0 q${-60 * flame},-26 ${-130 * flame},0 q${-70 * flame},26 ${-130 * flame},0 z`} fill="#FF8A2A" stroke="#1B1B1B" strokeWidth={5} transform="scale(1,1)" />}
      <path d="M-118,-8 l-30,-30 v76 z" fill="#E2402F" stroke="#1B1B1B" strokeWidth={7} strokeLinejoin="round" />
      <ellipse cx={0} cy={0} rx={125} ry={62} fill="#FFD23F" stroke="#1B1B1B" strokeWidth={8} />
      <path d="M-20,-60 v-34 h54" stroke="#1B1B1B" strokeWidth={13} fill="none" strokeLinecap="round" />
      <path d="M-20,-60 v-34 h54" stroke="#9AA3AD" strokeWidth={6} fill="none" strokeLinecap="round" />
      <circle cx={30} cy={-4} r={26} fill="#9CD8F5" stroke="#1B1B1B" strokeWidth={7} />
      <circle cx={-48} cy={-4} r={16} fill="#9CD8F5" stroke="#1B1B1B" strokeWidth={6} />
      <path d="M92,-6 l22,-14 M92,10 l22,14" stroke="#1B1B1B" strokeWidth={8} strokeLinecap="round" />
      <path d="M-70,44 q60,16 140,0" stroke="#E2402F" strokeWidth={9} fill="none" />
      <ellipse cx={-30} cy={-34} rx={40} ry={9} fill="#FFF3C4" opacity={0.7} />
    </g>
  </Mote>
);

export const ToySub = ({ t, x, y }: FxProps) => {
  const k = Math.min(1, t / 0.9), e = 1 - Math.pow(1 - k, 3);
  const bob = k >= 1 ? 10 * Math.sin((t - 0.9) * 5) : 0;
  return <Sub x={x + 330} y={y - 900 + 1010 * e + bob} rot={-8 + 6 * Math.sin(t * 4)} flame={0} />;
};

/** O submarino sai disparado como foguete com a explosão do Matchy. */
export const SubRocket = ({ t, x, y }: FxProps) => {
  const py = y + 110 - 2600 * t * t * 0.9;
  return <>
    <Sub x={x + 330 - 80 * t} y={py} rot={-30 - 60 * t} flame={0.8 + 0.2 * Math.sin(t * 60)} />
    {Array.from({ length: 10 }, (_, i) => (
      <Mote key={i} x={x + 330 + 14 * Math.sin(i * 3 + t * 20)} y={py + 90 + i * 55 * t} z={-30} size={70}>
        <circle cx={35} cy={35} r={14 + 10 * ((i * 7) % 3)} fill="#E8F7FF" stroke="#7FBBD8" strokeWidth={4} opacity={Math.max(0, 1 - i * 0.09)} />
      </Mote>
    ))}
  </>;
};

/** Peixe-balão com detetor de fumo na barbatana: nada para dentro, enche, LED a piscar e alarme. */
export const Puffer = ({ t, x, y }: FxProps) => {
  const inflate = Math.min(1, Math.max(0, (t - 0.15) / 0.55));
  const sc = 0.7 + 0.85 * (1 - Math.pow(1 - inflate, 3)) + (inflate >= 1 ? 0.05 * Math.sin(t * 24) : 0);
  const px = x - 380 + 140 * Math.min(1, t / 0.5) + 10 * Math.sin(t * 6), py = y - 40 + 14 * Math.sin(t * 5);
  const led = Math.sin(t * 30) > 0;
  return <>
    <Mote x={px} y={py} z={-30} size={360} rot={-4 + 3 * Math.sin(t * 7)}>
      <g transform={`translate(180,180) scale(${sc.toFixed(3)})`}>
        {inflate > 0.4 && [-70, -35, 0, 35, 70].map((a) => (
          <path key={a} d={`M${Math.sin((a * Math.PI) / 180) * 78},${-Math.cos((a * Math.PI) / 180) * 78} l${Math.sin((a * Math.PI) / 180) * 24},${-Math.cos((a * Math.PI) / 180) * 24}`} stroke="#1B1B1B" strokeWidth={8} strokeLinecap="round" />))}
        <path d="M-84,0 l-46,-30 v60 z" fill="#E8913A" stroke="#1B1B1B" strokeWidth={7} strokeLinejoin="round" />
        <ellipse cx={0} cy={0} rx={86} ry={78} fill="#F6C75A" stroke="#1B1B1B" strokeWidth={8} />
        <path d="M-60,34 q60,36 120,0" stroke="#FFF3C4" strokeWidth={10} fill="none" strokeLinecap="round" />
        <circle cx={34} cy={-20} r={20} fill="#FFFFFF" stroke="#1B1B1B" strokeWidth={6} /><circle cx={40} cy={-18} r={8} fill="#1B1B1B" />
        <path d="M18,-46 l34,10" stroke="#1B1B1B" strokeWidth={7} strokeLinecap="round" />
        <path d="M44,22 q14,10 28,0" stroke="#1B1B1B" strokeWidth={6} fill="none" strokeLinecap="round" />
        <g transform="translate(-8,-92)">
          <ellipse rx={30} ry={13} fill="#F4F4F0" stroke="#1B1B1B" strokeWidth={6} />
          <circle r={7} fill={led ? "#E2232E" : "#7a1b1b"} stroke="#1B1B1B" strokeWidth={3} />
        </g>
      </g>
    </Mote>
    {inflate >= 1 && [0, 1, 2].map((i) => {
      const k = ((t * 2 + i / 3) % 1);
      return <Mote key={i} x={px} y={py - 140 * sc} z={-30} size={400}>
        <circle cx={200} cy={200} r={30 + 150 * k} fill="none" stroke="#E2232E" strokeWidth={9 * (1 - k)} opacity={0.8 * (1 - k)} />
      </Mote>;
    })}
  </>;
};

export const FX3D: Record<string, (p: FxProps) => React.ReactElement> = {
  popcorn_burst: PopcornBurst, books_fly: BooksFly, confetti: Confetti, tiny_puff: TinyPuff,
  toy_sub: ToySub, sub_rocket: SubRocket, puffer: Puffer,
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
