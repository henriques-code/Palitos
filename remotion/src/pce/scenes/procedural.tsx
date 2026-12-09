// Cenários procedurais de Stickville — gerados a partir do catálogo (library/scenes_catalog.json) + procedural_specs.ts.
// Cada cenário tem SEMPRE 7 camadas (L1 fundo · L2 laterais · L3 teto/topo · L4 chão + sombras de contacto · L5 meio ·
// L6 primeiro plano · L7 atmosfera) e movimento ambiente. Estado: RASCUNHO — só entra num episódio depois de "OK cenário <nome>".
import React from "react";
import { random } from "remotion";
import { BackWall, Ceiling, Floor, FloorDecal, LeftWall, Mote, RD, RH, RightWall, RW, Standee } from "../Set3D";
import { BookShelf, HangingLamp, INK, Parquet, SceneDef, SceneProps, Tiles, dustMotes } from "./common";
import { SPECS } from "./procedural_specs";

export type Spec = {
  id: string; name: string; district: string; light: string; exterior: boolean; night: boolean;
  wall: string; wall2: string; floorA: string; floorB: string; floor: string; accent: string; sky: [string, string];
  sign: string; egg: string; owner: string;
  back: string[]; side: string[]; far: string;
  mid: { k: string; x: number; z: number; s: number }[];
  fg: { k: string; x: number; s: number }[];
  amb: string[]; layers: string[]; ambient: string[];
};

const WOOD = "#8A5A3C";
const ln = { stroke: INK, strokeWidth: 8, strokeLinejoin: "round" as const };

/** Biblioteca de adereços (SVG numa caixa w×h, base em y = h). */
export const Prop: React.FC<{ k: string; w: number; h: number; c: string; t: number; label?: string }> = ({ k, w, h, c, t, label }) => {
  const txt = (x: number, y: number, s: string, fs: number, fill = INK) => <text x={x} y={y} textAnchor="middle" fontFamily="Archivo Black" fontSize={fs} fill={fill}>{s}</text>;
  switch (k) {
    case "table": return <g><rect x={w * 0.04} y={h * 0.3} width={w * 0.92} height={h * 0.14} rx={10} fill={WOOD} {...ln} />
      <rect x={w * 0.1} y={h * 0.44} width={w * 0.07} height={h * 0.56} fill="#6E452C" {...ln} strokeWidth={6} /><rect x={w * 0.83} y={h * 0.44} width={w * 0.07} height={h * 0.56} fill="#6E452C" {...ln} strokeWidth={6} />
      <ellipse cx={w * 0.3} cy={h * 0.29} rx={w * 0.1} ry={h * 0.04} fill="#FFF4E0" {...ln} strokeWidth={4} /><rect x={w * 0.6} y={h * 0.16} width={w * 0.14} height={h * 0.14} rx={6} fill={c} {...ln} strokeWidth={5} /></g>;
    case "counter": return <g><rect x={4} y={h * 0.25} width={w - 8} height={h * 0.75} rx={10} fill={c} {...ln} /><rect x={-6} y={h * 0.18} width={w + 12} height={h * 0.12} rx={8} fill="#F1E9D8" {...ln} />
      <rect x={w * 0.14} y={h * 0.42} width={w * 0.3} height={h * 0.4} rx={6} fill="#00000022" /><rect x={w * 0.56} y={h * 0.42} width={w * 0.3} height={h * 0.4} rx={6} fill="#00000022" />
      <rect x={w * 0.62} y={h * 0.02} width={w * 0.22} height={h * 0.17} rx={8} fill="#D9DEE8" {...ln} strokeWidth={6} /></g>;
    case "desk": return <g><rect x={4} y={h * 0.38} width={w - 8} height={h * 0.1} rx={8} fill={WOOD} {...ln} /><rect x={w * 0.08} y={h * 0.48} width={w * 0.26} height={h * 0.52} fill="#6E452C" {...ln} strokeWidth={6} />
      <rect x={w * 0.62} y={h * 0.1} width={w * 0.3} height={h * 0.26} rx={8} fill="#2A2F3A" {...ln} /><rect x={w * 0.66} y={h * 0.14} width={w * 0.22} height={h * 0.18} fill={c} opacity={0.8} />
      <rect x={w * 0.1} y={h * 0.28} width={w * 0.22} height={h * 0.1} fill="#FFFDF5" {...ln} strokeWidth={4} /></g>;
    case "sofa": return <g><rect x={w * 0.04} y={h * 0.2} width={w * 0.92} height={h * 0.5} rx={30} fill={c} {...ln} /><rect x={0} y={h * 0.4} width={w * 0.14} height={h * 0.42} rx={20} fill={c} {...ln} />
      <rect x={w * 0.86} y={h * 0.4} width={w * 0.14} height={h * 0.42} rx={20} fill={c} {...ln} /><rect x={w * 0.14} y={h * 0.45} width={w * 0.72} height={h * 0.3} rx={14} fill="#FFFFFF22" />
      <rect x={w * 0.1} y={h * 0.82} width={w * 0.06} height={h * 0.18} fill={INK} /><rect x={w * 0.84} y={h * 0.82} width={w * 0.06} height={h * 0.18} fill={INK} /></g>;
    case "bed": return <g><rect x={0} y={h * 0.2} width={w * 0.1} height={h * 0.8} rx={8} fill={WOOD} {...ln} /><rect x={w * 0.06} y={h * 0.5} width={w * 0.94} height={h * 0.3} rx={14} fill={c} {...ln} />
      <ellipse cx={w * 0.2} cy={h * 0.45} rx={w * 0.12} ry={h * 0.09} fill="#FFFDF5" {...ln} strokeWidth={6} /><rect x={w * 0.9} y={h * 0.8} width={w * 0.06} height={h * 0.2} fill={WOOD} {...ln} strokeWidth={5} /></g>;
    case "bench": return <g><rect x={0} y={h * 0.35} width={w} height={h * 0.14} rx={8} fill={WOOD} {...ln} /><rect x={0} y={h * 0.08} width={w} height={h * 0.18} rx={8} fill={WOOD} {...ln} />
      <rect x={w * 0.1} y={h * 0.49} width={w * 0.06} height={h * 0.51} fill={INK} /><rect x={w * 0.84} y={h * 0.49} width={w * 0.06} height={h * 0.51} fill={INK} /></g>;
    case "locker": return <g>{Array.from({ length: Math.max(2, Math.round(w / 110)) }, (_, i) => { const lw = w / Math.max(2, Math.round(w / 110)); return <g key={i}>
      <rect x={i * lw + 3} y={4} width={lw - 6} height={h - 8} rx={6} fill={i % 2 ? c : "#4FA3D9"} {...ln} strokeWidth={6} /><rect x={i * lw + lw * 0.2} y={h * 0.12} width={lw * 0.6} height={h * 0.14} fill="#00000033" />
      <circle cx={i * lw + lw * 0.78} cy={h * 0.5} r={7} fill="#FFD23F" stroke={INK} strokeWidth={3} /></g>; })}</g>;
    case "machine": return <g><rect x={w * 0.08} y={h * 0.02} width={w * 0.84} height={h * 0.96} rx={18} fill={c} {...ln} /><rect x={w * 0.18} y={h * 0.1} width={w * 0.64} height={h * 0.38} rx={8} fill="#1B2330" {...ln} strokeWidth={6} />
      <rect x={w * 0.24} y={h * 0.16} width={w * 0.52} height={h * 0.26} fill={Math.floor(t * 3) % 2 ? "#4CFF7A" : "#FFD23F"} opacity={0.85} />
      <circle cx={w * 0.3} cy={h * 0.62} r={w * 0.06} fill="#E2402F" stroke={INK} strokeWidth={4} /><circle cx={w * 0.5} cy={h * 0.62} r={w * 0.06} fill="#FFD23F" stroke={INK} strokeWidth={4} />
      <rect x={w * 0.2} y={h * 0.78} width={w * 0.6} height={h * 0.12} rx={6} fill="#00000044" /></g>;
    case "screen": return <g><rect x={4} y={4} width={w - 8} height={h * 0.82} rx={14} fill="#161B26" {...ln} /><rect x={w * 0.05} y={h * 0.07} width={w * 0.9} height={h * 0.68} rx={8} fill={c} opacity={0.92} />
      {txt(w / 2, h * 0.36, label ?? "LIVE", Math.min(46, w / 7), "#FFFDF5")}<path d={`M${w * 0.12},${h * 0.62} l${w * 0.14},-${h * 0.1} l${w * 0.12},${h * 0.06} l${w * 0.16},-${h * 0.14}`} stroke="#FFFDF5" strokeWidth={7} fill="none" strokeLinecap="round" />
      <rect x={w * 0.42} y={h * 0.86} width={w * 0.16} height={h * 0.12} fill="#2A2F3A" {...ln} strokeWidth={5} /></g>;
    case "board": return <g><rect x={4} y={4} width={w - 8} height={h * 0.9} rx={10} fill="#1F5A45" stroke="#C9A06A" strokeWidth={14} />{txt(w / 2, h * 0.42, label ?? "TODAY", Math.min(40, w / 6), "#FFFDF5")}
      <path d={`M${w * 0.14},${h * 0.62} h${w * 0.5} M${w * 0.14},${h * 0.76} h${w * 0.36}`} stroke="#FFFDF5" strokeWidth={6} strokeLinecap="round" opacity={0.8} /></g>;
    case "tank": return <g><rect x={4} y={h * 0.12} width={w - 8} height={h * 0.8} rx={14} fill={c} opacity={0.55} {...ln} /><rect x={4} y={h * 0.45 + Math.sin(t * 2) * 5} width={w - 8} height={h * 0.47} rx={10} fill={c} opacity={0.6} />
      {[0.25, 0.55, 0.75].map((f, i) => <circle key={i} cx={w * f} cy={h * 0.8 - ((t * 60 + i * 70) % (h * 0.5))} r={7 + i * 2} fill="#FFFFFF" opacity={0.7} />)}
      <rect x={0} y={h * 0.9} width={w} height={h * 0.1} rx={6} fill="#555B6B" {...ln} strokeWidth={6} /></g>;
    case "plant": return <g><path d={`M${w * 0.28},${h * 0.7} h${w * 0.44} l-${w * 0.05},${h * 0.3} h-${w * 0.34} z`} fill="#C97A4A" {...ln} strokeWidth={6} />
      {[-30, -8, 14, 34].map((r, i) => <ellipse key={i} cx={w / 2 + r * 1.2} cy={h * 0.42} rx={w * 0.12} ry={h * 0.28} fill={i % 2 ? "#5FAE4E" : "#4B8F3C"} stroke={INK} strokeWidth={6} transform={`rotate(${r + 3 * Math.sin(t * 1.2 + i)} ${w / 2} ${h * 0.7})`} />)}</g>;
    case "bush": return <g>{[0.22, 0.5, 0.78].map((f, i) => <circle key={i} cx={w * f} cy={h * (0.62 - (i % 2) * 0.12)} r={w * 0.22} fill={i % 2 ? "#4B8F3C" : "#5FAE4E"} {...ln} strokeWidth={7} />)}</g>;
    case "tree": return <g><rect x={w * 0.42} y={h * 0.5} width={w * 0.16} height={h * 0.5} fill="#6E452C" {...ln} strokeWidth={7} />
      <circle cx={w * 0.5} cy={h * 0.3} r={w * 0.4} fill={c} {...ln} /><circle cx={w * 0.28} cy={h * 0.42} r={w * 0.26} fill={c} {...ln} /><circle cx={w * 0.72} cy={h * 0.42} r={w * 0.26} fill={c} {...ln} />
      <circle cx={w * 0.5} cy={h * 0.3} r={w * 0.4} fill="#FFFFFF18" /></g>;
    case "building": return <g><rect x={4} y={h * 0.08} width={w - 8} height={h * 0.92} fill={c} {...ln} />{Array.from({ length: Math.floor(h / 150) * 2 }, (_, i) => <rect key={i} x={w * (0.18 + (i % 2) * 0.42)} y={h * 0.16 + Math.floor(i / 2) * 130} width={w * 0.24} height={80} fill={random(`${label}${i}`) > 0.6 ? "#FFE27A" : "#9CD8F5"} {...ln} strokeWidth={5} />)}
      <rect x={-6} y={0} width={w + 12} height={h * 0.08} rx={4} fill="#00000033" {...ln} strokeWidth={6} /></g>;
    case "fence": return <g>{Array.from({ length: Math.round(w / 46) }, (_, i) => <path key={i} d={`M${i * 46 + 23},${h} V${h * 0.2} L${i * 46 + 8},${h * 0.05} H${i * 46 + 38} Z`} fill="#F4EFE0" {...ln} strokeWidth={5} />)}<rect x={0} y={h * 0.4} width={w} height={h * 0.12} fill="#F4EFE0" {...ln} strokeWidth={5} /></g>;
    case "car": return <g><rect x={w * 0.02} y={h * 0.38} width={w * 0.96} height={h * 0.38} rx={22} fill={c} {...ln} /><path d={`M${w * 0.22},${h * 0.4} L${w * 0.3},${h * 0.1} H${w * 0.7} L${w * 0.8},${h * 0.4} Z`} fill={c} {...ln} />
      <path d={`M${w * 0.3},${h * 0.37} L${w * 0.35},${h * 0.16} H${w * 0.48} V${h * 0.37} Z M${w * 0.52},${h * 0.37} V${h * 0.16} H${w * 0.65} L${w * 0.72},${h * 0.37} Z`} fill="#9CD8F5" {...ln} strokeWidth={5} />
      <circle cx={w * 0.26} cy={h * 0.78} r={h * 0.15} fill="#2A2F3A" {...ln} /><circle cx={w * 0.74} cy={h * 0.78} r={h * 0.15} fill="#2A2F3A" {...ln} /></g>;
    case "cart": return <g><rect x={w * 0.05} y={h * 0.25} width={w * 0.9} height={h * 0.45} rx={10} fill={c} {...ln} /><path d={`M${w * 0.05},${h * 0.25} L0,${h * 0.05} H${w * 0.2}`} stroke={INK} strokeWidth={9} fill="none" />
      <circle cx={w * 0.22} cy={h * 0.84} r={h * 0.11} fill="#333" {...ln} strokeWidth={6} /><circle cx={w * 0.78} cy={h * 0.84} r={h * 0.11} fill="#333" {...ln} strokeWidth={6} /></g>;
    case "crates": return <g><rect x={0} y={h * 0.5} width={w * 0.56} height={h * 0.5} fill="#C9A06A" {...ln} /><rect x={w * 0.44} y={h * 0.6} width={w * 0.56} height={h * 0.4} fill="#B58A52" {...ln} /><rect x={w * 0.14} y={h * 0.08} width={w * 0.46} height={h * 0.42} fill="#C9A06A" {...ln} />
      <path d={`M0,${h * 0.5} L${w * 0.56},${h} M${w * 0.56},${h * 0.5} L0,${h}`} stroke="#00000033" strokeWidth={6} /></g>;
    case "stage": return <g><rect x={0} y={h * 0.4} width={w} height={h * 0.6} rx={10} fill={c} {...ln} />{Array.from({ length: 6 }, (_, i) => <circle key={i} cx={w * (0.1 + i * 0.16)} cy={h * 0.52} r={9} fill={Math.floor(t * 4 + i) % 2 ? "#FFD23F" : "#FF5BA8"} stroke={INK} strokeWidth={3} />)}
      <rect x={w * 0.42} y={h * 0.05} width={w * 0.04} height={h * 0.35} fill={INK} /><circle cx={w * 0.44} cy={h * 0.05} r={14} fill="#333" {...ln} strokeWidth={5} /></g>;
    case "trophy": return <g><rect x={w * 0.05} y={h * 0.5} width={w * 0.9} height={h * 0.5} rx={8} fill={WOOD} {...ln} />{[0.25, 0.55, 0.8].map((f, i) => <g key={i} transform={`translate(${w * f},${h * 0.5})`}><path d={`M-18,-60 h36 q0,36 -18,40 q-18,-4 -18,-40 z`} fill="#FFD23F" {...ln} strokeWidth={5} /><rect x={-8} y={-22} width={16} height={22} fill="#FFD23F" {...ln} strokeWidth={4} /><rect x={-20} y={-2} width={40} height={10} fill="#C9A06A" {...ln} strokeWidth={4} /></g>)}</g>;
    case "mirror": return <g><rect x={w * 0.08} y={4} width={w * 0.84} height={h - 8} rx={w * 0.4} fill="#CFEFFF" stroke="#C9A06A" strokeWidth={14} /><path d={`M${w * 0.28},${h * 0.7} L${w * 0.7},${h * 0.2}`} stroke="#FFFFFF" strokeWidth={10} opacity={0.7} strokeLinecap="round" /></g>;
    case "stove": return <g><rect x={w * 0.05} y={h * 0.3} width={w * 0.9} height={h * 0.7} rx={10} fill="#D9DEE8" {...ln} /><rect x={w * 0.14} y={h * 0.5} width={w * 0.72} height={h * 0.38} rx={8} fill="#1B2330" {...ln} strokeWidth={6} />
      <ellipse cx={w * 0.5} cy={h * 0.24} rx={w * 0.3} ry={h * 0.07} fill="#555B6B" {...ln} strokeWidth={6} /><rect x={w * 0.2} y={h * 0.02} width={w * 0.6} height={h * 0.2} rx={10} fill="#8A8F9E" {...ln} /></g>;
    case "fountain": return <g><ellipse cx={w / 2} cy={h * 0.88} rx={w * 0.48} ry={h * 0.1} fill="#9CD8F5" {...ln} /><rect x={w * 0.42} y={h * 0.3} width={w * 0.16} height={h * 0.58} fill="#CFCFCF" {...ln} strokeWidth={6} /><ellipse cx={w / 2} cy={h * 0.3} rx={w * 0.26} ry={h * 0.06} fill="#9CD8F5" {...ln} strokeWidth={6} />
      {[-1, 0, 1].map((d, i) => <path key={i} d={`M${w / 2},${h * 0.3} q${d * 40},-${60 + 12 * Math.sin(t * 5 + i)} ${d * 70},${50}`} stroke="#9CD8F5" strokeWidth={8} fill="none" strokeLinecap="round" />)}</g>;
    case "door": return <g><rect x={w * 0.08} y={4} width={w * 0.84} height={h - 4} rx={14} fill="#6B3E1E" {...ln} /><rect x={w * 0.18} y={h * 0.08} width={w * 0.64} height={h * 0.86} rx={8} fill={c} {...ln} strokeWidth={6} /><circle cx={w * 0.7} cy={h * 0.55} r={9} fill="#FFD23F" stroke={INK} strokeWidth={4} />
      {label && txt(w / 2, h * 0.28, label, Math.min(30, w / 5), "#FFFDF5")}</g>;
    case "window": return <g><rect x={4} y={4} width={w - 8} height={h - 8} rx={12} fill="#9CD8F5" {...ln} /><path d={`M${w / 2},4 V${h - 4} M4,${h / 2} H${w - 4}`} stroke={INK} strokeWidth={8} /><circle cx={w * 0.7} cy={h * 0.28} r={w * 0.1} fill="#FFE27A" opacity={0.9} /></g>;
    case "stool": return <g><ellipse cx={w / 2} cy={h * 0.3} rx={w * 0.4} ry={h * 0.08} fill={c} {...ln} strokeWidth={6} /><path d={`M${w * 0.2},${h * 0.32} L${w * 0.12},${h} M${w * 0.8},${h * 0.32} L${w * 0.88},${h}`} stroke={INK} strokeWidth={9} /></g>;
    case "cone": return <g><path d={`M${w * 0.5},${h * 0.05} L${w * 0.8},${h * 0.92} H${w * 0.2} Z`} fill="#FF8A3D" {...ln} /><rect x={w * 0.1} y={h * 0.88} width={w * 0.8} height={h * 0.1} rx={4} fill="#FF8A3D" {...ln} strokeWidth={6} /><rect x={w * 0.34} y={h * 0.42} width={w * 0.32} height={h * 0.12} fill="#FFFDF5" /></g>;
    case "barrel": return <g><rect x={w * 0.1} y={h * 0.05} width={w * 0.8} height={h * 0.92} rx={w * 0.2} fill={c} {...ln} /><path d={`M${w * 0.1},${h * 0.3} H${w * 0.9} M${w * 0.1},${h * 0.7} H${w * 0.9}`} stroke={INK} strokeWidth={7} /></g>;
    case "statue": return <g><rect x={w * 0.2} y={h * 0.78} width={w * 0.6} height={h * 0.22} fill="#CFCFCF" {...ln} /><circle cx={w / 2} cy={h * 0.16} r={w * 0.13} fill="#E8E2D4" {...ln} /><path d={`M${w / 2},${h * 0.29} V${h * 0.62} M${w / 2},${h * 0.36} L${w * 0.28},${h * 0.5} M${w / 2},${h * 0.36} L${w * 0.72},${h * 0.22} M${w / 2},${h * 0.62} L${w * 0.36},${h * 0.78} M${w / 2},${h * 0.62} L${w * 0.64},${h * 0.78}`} stroke={INK} strokeWidth={14} strokeLinecap="round" fill="none" /></g>;
    case "clock": return <g><circle cx={w / 2} cy={h / 2} r={Math.min(w, h) / 2 - 6} fill="#FFFDF5" {...ln} />{Array.from({ length: 12 }, (_, i) => <path key={i} d="M0,-36 v8" stroke={INK} strokeWidth={4} transform={`translate(${w / 2},${h / 2}) rotate(${i * 30}) scale(${Math.min(w, h) / 90})`} />)}
      <path d={`M${w / 2},${h / 2} v-${h * 0.22}`} stroke={INK} strokeWidth={7} strokeLinecap="round" transform={`rotate(-50 ${w / 2} ${h / 2})`} /><path d={`M${w / 2},${h / 2} v-${h * 0.34}`} stroke="#E2232E" strokeWidth={4} strokeLinecap="round" transform={`rotate(${(t * 36) % 360} ${w / 2} ${h / 2})`} /></g>;
    case "poster": return <g transform={`rotate(${label ? 2 : -2} ${w / 2} ${h / 2})`}><rect x={4} y={4} width={w - 8} height={h - 8} rx={8} fill={c} {...ln} />{txt(w / 2, h * 0.5, label ?? "WOW!", Math.min(44, w / 4), "#FFFDF5")}<circle cx={w / 2} cy={h * 0.24} r={w * 0.12} fill="#F6D7A8" {...ln} strokeWidth={5} /></g>;
    case "neon": { const on = Math.sin(t * 7 + w) > -0.6; return <g><rect x={6} y={6} width={w - 12} height={h - 12} rx={20} fill="#10131C" {...ln} />{txt(w / 2, h * 0.64, label ?? "OPEN", Math.min(60, w / 5), on ? c : "#5A5A66")}{on && <rect x={6} y={6} width={w - 12} height={h - 12} rx={20} fill={c} opacity={0.18} />}</g>; }
    case "banner": return <g><path d={`M${w * 0.1},0 H${w * 0.9} V${h * 0.85} L${w / 2},${h * 0.7} L${w * 0.1},${h * 0.85} Z`} fill={c} {...ln} />{txt(w / 2, h * 0.4, label ?? "GO!", Math.min(40, w / 4), "#FFFDF5")}</g>;
    case "shelf": return <BookShelf w={w} h={h} seed={label ?? "sh"} rows={Math.max(3, Math.round(h / 150))} />;
    case "arch": return <g><path d={`M0,${h} V${h * 0.35} A${w / 2},${h * 0.35} 0 0 1 ${w},${h * 0.35} V${h} H${w * 0.82} V${h * 0.38} A${w * 0.32},${h * 0.28} 0 0 0 ${w * 0.18},${h * 0.38} V${h} Z`} fill={c} {...ln} /></g>;
    case "ball": return <g><circle cx={w / 2} cy={h / 2} r={Math.min(w, h) / 2 - 6} fill="#FF8A3D" {...ln} /><path d={`M${w / 2},6 V${h - 6} M6,${h / 2} H${w - 6}`} stroke={INK} strokeWidth={5} /></g>;
    case "lamp": return <g><rect x={w * 0.46} y={h * 0.15} width={w * 0.08} height={h * 0.85} fill={INK} /><ellipse cx={w / 2} cy={h * 0.12} rx={w * 0.3} ry={h * 0.07} fill="#FFE9A8" {...ln} strokeWidth={6} /></g>;
    case "rug": return <g><rect x={0} y={0} width={w} height={h} rx={20} fill={c} {...ln} /><rect x={w * 0.08} y={h * 0.1} width={w * 0.84} height={h * 0.8} rx={12} fill="none" stroke="#FFFDF5" strokeWidth={8} opacity={0.7} /></g>;
    default: return <g><rect x={w * 0.1} y={h * 0.2} width={w * 0.8} height={h * 0.8} rx={12} fill={c} {...ln} /></g>;
  }
};

const BACK_SLOTS = [{ u: 400, v: 700, w: 360, h: 520 }, { u: 820, v: 700, w: 380, h: 520 }, { u: 1250, v: 700, w: 200, h: 520 }];
const SIDE_SLOTS = [{ u: 160, v: 380, w: 520, h: 1100 }, { u: 780, v: 380, w: 520, h: 1100 }, { u: 1400, v: 380, w: 520, h: 1100 }];
const KIND_COLOR = (s: Spec, i: number) => [s.accent, s.wall2, "#FFD23F", "#4FA3D9", "#E2402F", "#7FA03A"][i % 6];

const ProcRender: React.FC<SceneProps & { s: Spec }> = ({ s, t, setFilter, beats }) => {
  const ext = s.exterior;
  const has = (k: string) => s.amb.includes(k);
  const gid = `sky_${s.id}`;
  const skyline = Array.from({ length: 11 }, (_, i) => ({ x: i * 170 - 40, h: 360 + random(`${s.id}b${i}`) * 520, w: 150 + random(`${s.id}w${i}`) * 40, c: ["#C9B6A3", "#B5C7D6", "#D8C3A5", "#A9BFB0"][i % 4] }));
  return (
    <>
      {/* L1 — fundo */}
      <BackWall filter={setFilter}>
        {ext ? <>
          <defs><linearGradient id={gid} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={s.sky[0]} /><stop offset="1" stopColor={s.sky[1]} /></linearGradient></defs>
          <rect width={RW} height={RH} fill={`url(#${gid})`} />
          {s.night && Array.from({ length: 34 }, (_, i) => <circle key={i} cx={random(`${s.id}sx${i}`) * RW} cy={random(`${s.id}sy${i}`) * 900} r={3 + random(`${s.id}ss${i}`) * 4} fill="#FFF8DC" opacity={0.5 + 0.5 * Math.sin(t * 3 + i)} />)}
          <circle cx={1180} cy={520} r={90} fill={s.night ? "#F4F1E8" : "#FFE27A"} opacity={0.95} />
          <path d={`M0,${RH - 520} Q400,${RH - 760} 900,${RH - 560} T${RW},${RH - 600} V${RH} H0 Z`} fill={s.far === "trees" ? "#6FA866" : "#9DB6A0"} {...ln} strokeWidth={6} />
          {s.far === "city"
            ? skyline.map((b, i) => <g key={i} transform={`translate(${b.x},${RH - 420 - b.h})`}><Prop k="building" w={b.w} h={b.h + 60} c={b.c} t={t} label={`${s.id}${i}`} /></g>)
            : Array.from({ length: 9 }, (_, i) => <g key={i} transform={`translate(${i * 200},${RH - 600 - (i % 3) * 40})`}><Prop k="tree" w={170} h={260} c={i % 2 ? "#4B8F3C" : "#5FAE4E"} t={t} /></g>)}
          <rect y={RH - 430} width={RW} height={430} fill={s.floorA} />
        </> : <>
          <rect width={RW} height={RH} fill={s.wall} />
          <rect y={RH - 420} width={RW} height={420} fill={s.wall2} /><path d={`M0,${RH - 420} H${RW}`} stroke={INK} strokeWidth={10} />
          {Array.from({ length: 14 }, (_, i) => <path key={i} d={`M${i * 130},${RH - 420} v420`} stroke="#00000022" strokeWidth={4} />)}
        </>}
        {/* letreiro do local (legível) + placa com o elemento recorrente */}
        <g transform="translate(540,520)"><rect width={760} height={130} rx={18} fill={s.accent} {...ln} /><rect x={12} y={12} width={736} height={106} rx={12} fill="none" stroke="#FFFDF5" strokeWidth={4} opacity={0.7} />
          <text x={380} y={86} textAnchor="middle" fontFamily="Archivo Black" fontSize={s.sign.length > 22 ? 40 : 52} fill="#FFFDF5">{s.sign.toUpperCase()}</text></g>
        {!ext && s.back.slice(0, 3).map((k, i) => { const sl = BACK_SLOTS[i]; return <g key={i} transform={`translate(${sl.u},${sl.v})`}><Prop k={k} w={sl.w} h={sl.h} c={KIND_COLOR(s, i)} t={t} label={i === 0 ? s.name.split(" ")[0].toUpperCase() : undefined} /></g>; })}
        <g transform="translate(880,1230) rotate(-3)"><rect width={400} height={92} rx={12} fill="#FFFDF5" {...ln} strokeWidth={7} />
          <text x={200} y={58} textAnchor="middle" fontFamily="Archivo Black" fontSize={s.egg.length > 26 ? 21 : 26} fill="#B3261E">{s.egg.toUpperCase()}</text></g>
      </BackWall>
      {/* L3 — teto / céu */}
      <Ceiling filter={setFilter}>
        {ext ? <>
          <rect width={RW} height={RD} fill={s.sky[0]} />
          {Array.from({ length: 6 }, (_, i) => <g key={i} transform={`translate(${(i * 420 + t * 28) % (RW + 300) - 200},${160 + (i % 3) * 330})`}><ellipse rx={150} ry={50} fill="#FFFFFF" opacity={0.85} /><ellipse cx={-80} cy={14} rx={90} ry={36} fill="#FFFFFF" opacity={0.85} /><ellipse cx={90} cy={16} rx={100} ry={38} fill="#FFFFFF" opacity={0.85} /></g>)}
        </> : <>
          <rect width={RW} height={RD} fill={s.wall} />
          {Array.from({ length: 9 }, (_, i) => <rect key={i} x={0} y={i * 230} width={RW} height={44} fill={s.wall2} stroke={INK} strokeWidth={6} />)}
          <rect x={0} y={RD / 2 - 24} width={RW} height={48} fill="#B8BCC4" stroke={INK} strokeWidth={7} />
        </>}
      </Ceiling>
      {/* L2 — paredes laterais */}
      {[LeftWall, RightWall].map((W, wi) => (
        <W key={wi} filter={setFilter}>
          {ext ? <>
            <rect width={RD} height={RH} fill={s.sky[1]} /><rect y={RH - 380} width={RD} height={380} fill={s.floorA} />
            {Array.from({ length: 6 }, (_, i) => <g key={i} transform={`translate(${i * 330 + 80},${RH - 380 - (s.far === "city" ? 760 + (i % 3) * 140 : 320)})`}>
              <Prop k={s.far === "city" ? "building" : "tree"} w={s.far === "city" ? 280 : 300} h={s.far === "city" ? 820 + (i % 3) * 140 : 380} c={s.far === "city" ? ["#C9B6A3", "#B5C7D6", "#D8C3A5"][i % 3] : (i % 2 ? "#4B8F3C" : "#5FAE4E")} t={t} label={`${s.id}${wi}${i}`} /></g>)}
          </> : <>
            <rect width={RD} height={RH} fill={wi ? s.wall : s.wall2} /><rect y={RH - 380} width={RD} height={380} fill={s.wall2} opacity={0.6} /><path d={`M0,${RH - 380} H${RD}`} stroke={INK} strokeWidth={8} />
            {s.side.slice(0, 3).map((k, i) => { const sl = SIDE_SLOTS[(i + wi) % 3]; return <g key={i} transform={`translate(${sl.u},${sl.v})`}><Prop k={k} w={sl.w} h={k === "locker" ? 900 : sl.h} c={KIND_COLOR(s, i + wi + 1)} t={t} label={`${s.id}${wi}${i}`} /></g>; })}
          </>}
        </W>
      ))}
      {/* L4 — chão + decalque + sombras de contacto */}
      <Floor filter={setFilter}>
        {s.floor === "parquet" ? <Parquet w={RW} h={RD} a={s.floorA} b={s.floorB} />
          : s.floor === "tiles" ? <Tiles w={RW} h={RD} a={s.floorA} b={s.floorB} />
          : <><rect width={RW} height={RD} fill={s.floorA} />{Array.from({ length: 60 }, (_, i) => <circle key={i} cx={random(`${s.id}fx${i}`) * RW} cy={random(`${s.id}fy${i}`) * RD} r={10 + random(`${s.id}fr${i}`) * 22} fill={s.floorB} opacity={0.45} />)}
            {s.floor === "asphalt" && <path d={`M0,${RD * 0.55} H${RW}`} stroke="#FFD23F" strokeWidth={14} strokeDasharray="120 90" />}</>}
      </Floor>
      <FloorDecal x={540} z={-300} w={760} d={1300} filter={setFilter}><Prop k="rug" w={760} h={1300} c={s.accent} t={t} /></FloorDecal>
      {s.mid.map((m, i) => <FloorDecal key={`sh${i}`} x={m.x} z={m.z} w={400 * m.s} d={150 * m.s} opacity={0.3}><ellipse cx={200 * m.s} cy={75 * m.s} rx={190 * m.s} ry={60 * m.s} fill="#281808" /></FloorDecal>)}
      {/* L5/L3 — adereços do meio (com profundidade) */}
      {s.mid.map((m, i) => { const w = 420 * m.s, h = (m.k === "tree" || m.k === "building" || m.k === "locker" || m.k === "statue" || m.k === "machine" ? 640 : m.k === "plant" || m.k === "mirror" ? 520 : 360) * m.s;
        return <Standee key={`m${i}`} x={m.x} z={m.z} w={w} h={h} filter={setFilter}><Prop k={m.k} w={w} h={h} c={KIND_COLOR(s, i + 2)} t={t} label={i === 0 ? s.name.split(" ")[0].toUpperCase() : undefined} /></Standee>; })}
      {!ext && [260, 820].map((x, i) => <Standee key={x} x={x} z={-420} w={200} h={520} y={420} filter={setFilter}><HangingLamp t={t} phase={i * 1.7} glow={s.night ? "#9CC8FF" : "#FFE9A8"} len={300} /></Standee>)}
      {/* L6 — primeiro plano (parallax) */}
      {s.fg.map((f, i) => { const w = 380 * f.s, h = 520 * f.s; return <Standee key={`f${i}`} x={f.x} z={340} w={w} h={h} y={1900} filter={setFilter}><Prop k={f.k} w={w} h={h} c={KIND_COLOR(s, i + 4)} t={t} /></Standee>; })}
      {/* L7 — atmosfera e movimento ambiente */}
      {has("dust") && <>
        <Standee x={760} z={-700} w={700} h={1500} y={1560} opacity={0.16}><polygon points="300,0 520,0 700,1500 120,1500" fill="#FFF3C4" /></Standee>
        {dustMotes(s.id, 18, t, 260, 1200, 400, 1400, -600, 200).map((m, i) => <Mote key={`d${i}`} x={m.x} y={m.y} z={m.z} size={m.s * 2}><circle cx={m.s} cy={m.s} r={m.s / 2} fill="#FFF8DC" opacity={0.8} /></Mote>)}</>}
      {has("steam") && Array.from({ length: 7 }, (_, i) => { const life = 2.6, age = (t + i * (life / 7)) % life, k = age / life, size = 60 + 130 * k;
        return <Mote key={`st${i}`} x={620 + 80 * Math.sin(t * 1.4 + i) * k} y={1100 - 520 * k} z={-200} size={size}><circle cx={size / 2} cy={size / 2} r={size / 2.2} fill="#EDEDED" stroke={INK} strokeWidth={3} opacity={0.5 * (1 - k)} /></Mote>; })}
      {has("bubbles") && Array.from({ length: 14 }, (_, i) => { const k = ((t * 0.35 + i / 14) % 1), size = 26 + 26 * random(`${s.id}bb${i}`);
        return <Mote key={`b${i}`} x={160 + random(`${s.id}bx${i}`) * 760 + 24 * Math.sin(t * 2 + i)} y={1500 - 1100 * k} z={-300 + random(`${s.id}bz${i}`) * 400} size={size}><circle cx={size / 2} cy={size / 2} r={size / 2 - 3} fill="#FFFFFF" opacity={0.45 * (1 - k)} stroke="#FFFFFF" strokeWidth={3} /></Mote>; })}
      {has("leaves") && Array.from({ length: 12 }, (_, i) => { const k = ((t * 0.18 + i / 12) % 1), size = 34;
        return <Mote key={`l${i}`} x={100 + random(`${s.id}lx${i}`) * 880 + 70 * Math.sin(t * 1.3 + i)} y={-100 + 1900 * k} z={-300 + random(`${s.id}lz${i}`) * 600} size={size} rot={t * 90 + i * 40}><path d="M17,2 Q32,16 17,32 Q2,16 17,2 Z" fill={i % 2 ? "#E2882F" : "#7FA03A"} stroke={INK} strokeWidth={3} /></Mote>; })}
      {has("sparks") && Array.from({ length: 9 }, (_, i) => { const k = ((t * 1.6 + i / 9) % 1), size = 20;
        return <Mote key={`sp${i}`} x={420 + random(`${s.id}px${i}`) * 300 + 120 * k * (i % 2 ? 1 : -1)} y={1250 - 360 * k + 600 * k * k} z={-120} size={size}><circle cx={10} cy={10} r={6} fill="#FFD23F" opacity={1 - k} /></Mote>; })}
      {has("confetti") && Array.from({ length: 22 }, (_, i) => { const k = ((t * 0.4 + i / 22) % 1), size = 22;
        return <Mote key={`c${i}`} x={80 + random(`${s.id}cx${i}`) * 920 + 40 * Math.sin(t * 2 + i)} y={-60 + 1700 * k} z={-250 + random(`${s.id}cz${i}`) * 500} size={size} rot={t * 200 + i * 55}><rect x={3} y={3} width={16} height={9} fill={["#FF5BA8", "#FFD23F", "#4FA3D9", "#7FA03A"][i % 4]} /></Mote>; })}
      {has("snow") && Array.from({ length: 26 }, (_, i) => { const k = ((t * 0.22 + i / 26) % 1), size = 16 + 12 * random(`${s.id}sn${i}`);
        return <Mote key={`sn${i}`} x={random(`${s.id}nx${i}`) * 1080 + 30 * Math.sin(t + i)} y={-60 + 1800 * k} z={-300 + random(`${s.id}nz${i}`) * 700} size={size}><circle cx={size / 2} cy={size / 2} r={size / 2.4} fill="#FFFFFF" opacity={0.9} /></Mote>; })}
      {has("rgb") && <Standee x={540} z={-760} w={1500} h={1500} y={1560} opacity={0.12 + 0.05 * Math.sin(t * 6)}><rect width={1500} height={1500} fill={["#FF3B6B", "#3BFFB0", "#4F7BFF", "#FFD23F"][Math.floor(t * 2.5) % 4]} /></Standee>}
      {has("flicker") && <Standee x={540} z={-300} w={1400} h={1500} y={1560} opacity={Math.sin(t * 17) > 0.7 ? 0.1 : 0.0}><rect width={1400} height={1500} fill="#E8F4FF" /></Standee>}
      {has("fan") && <Standee x={900} z={-500} w={300} h={300} y={330}><g transform={`rotate(${t * 380} 150 150)`}>{[0, 120, 240].map((r) => <ellipse key={r} cx={150} cy={80} rx={34} ry={80} fill="#CFCFCF" {...ln} strokeWidth={6} transform={`rotate(${r} 150 150)`} />)}<circle cx={150} cy={150} r={26} fill="#555B6B" {...ln} strokeWidth={6} /></g></Standee>}
    </>
  );
};

export const makeScene = (s: Spec): SceneDef => ({
  id: s.id, name: `${s.name} (rascunho por aprovar)`, district: s.district, defaultLight: s.light, layers: s.layers, ambient: s.ambient,
  render: (p) => <ProcRender s={s} {...p} />,
});

export const PROCEDURAL: Record<string, SceneDef> = Object.fromEntries((SPECS as unknown as Spec[]).map((s) => [s.id, makeScene(s)]));
