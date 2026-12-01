// Personagens no set 3D: desenho do rig APROVADO (vem do Python, regra 22) + luz + sombras.
import React from "react";
import { useCurrentFrame } from "remotion";
import { H, W, charTop } from "./camera";
import type { Light } from "./lighting";
import { characterFilter } from "./lighting";
import type { CharFrame, Episode } from "./types";
import { FloorDecal, FLOOR_LEVEL, ROOM, useCamT } from "./Set3D";

const pose = (f: CharFrame, ep: Episode) =>
  `translate(${f.x.toFixed(1)},${charTop(f, ep.scale, ep.footY).toFixed(1)}) scale(${ep.scale}) translate(0,${ep.footY}) rotate(${f.r}) scale(${f.sx},${f.sy}) translate(0,${-ep.footY})`;


/** Riscos brancos de movimento (speed lines) atrás da personagem quando corre, salta ou cai. Efeito universal PCE. */
export const MotionLines: React.FC<{ ep: Episode; f: CharFrame; prev: CharFrame | undefined; frame: number }> = ({ ep, f, prev, frame }) => {
  if (!prev) return null;
  const vx = f.x - prev.x, vy = f.dy - prev.dy;       // variação em 3 frames
  const sp = Math.hypot(vx, vy * 0.8);
  if (sp < 14) return null;
  const k = Math.min(1, (sp - 14) / 60);
  const top = charTop(f, ep.scale, ep.footY), h = ep.footY * ep.scale;
  const horiz = Math.abs(vx) >= Math.abs(vy) * 0.8;
  const dir = horiz ? Math.sign(vx) : 0, vdir = horiz ? 0 : Math.sign(vy);
  const lines = [0, 1, 2, 3, 4, 5].map((i) => {
    const ph = Math.sin(frame * 0.9 + i * 2.1);
    const len = (70 + 26 * i % 60 + 22 * ph) * (0.6 + 0.8 * k);
    if (horiz) {
      const y = top + h * (0.22 + 0.13 * i), x0 = f.x - dir * (70 + 16 * (i % 3) + 10 * ph);
      return `M${x0},${y} l${-dir * len},0`;
    }
    const x = f.x + (i - 2.5) * 38, y0 = top + h * 0.5 - vdir * (h * 0.45 + 14 * ph);
    return `M${x},${y0} l0,${-vdir * len}`;
  });
  return (
    <g opacity={0.55 + 0.4 * k} strokeLinecap="round" fill="none">
      {lines.map((d, i) => <path key={`o${i}`} d={d} stroke="#1B1B1B" strokeOpacity={0.28} strokeWidth={15} />)}
      {lines.map((d, i) => <path key={`w${i}`} d={d} stroke="#FFFFFF" strokeWidth={9} />)}
    </g>
  );
};

/** Acentos do Emotion Director (!, ?, suor, linhas de choque, nuvem, brilhos), com entrada elástica. */
export const Accent: React.FC<{ kind: string; x: number; y: number; lt: number }> = ({ kind, x, y, lt }) => {
  const k = Math.min(1, lt / 0.22);
  const sc = k < 1 ? 1.25 * (1 - Math.pow(1 - k, 3)) : 1 + 0.04 * Math.sin(lt * 9);
  let body: React.ReactNode = null;
  if (kind === "lines") {
    body = [-160, -125, -90, -55, -20].map((d) => {
      const r = (d * Math.PI) / 180;
      return <path key={d} d={`M${-80 + 150 * Math.cos(r)},${150 + 150 * Math.sin(r)} l${45 * Math.cos(r)},${45 * Math.sin(r)}`} stroke="#1B1B1B" strokeWidth={9} strokeLinecap="round" />;
    });
  } else if (kind === "cloud") {
    body = (<g transform="translate(-80,-60)"><path d="M-70,0 a34,34 0 0 1 30,-40 a40,40 0 0 1 70,-6 a32,32 0 0 1 40,46 z" fill="#4A4F5A" stroke="#1B1B1B" strokeWidth={6} />
      <path d="M-30,10 l-8,26 M0,10 l-8,26 M30,10 l-8,26" stroke="#7EC8F2" strokeWidth={5} strokeLinecap="round" /></g>);
  } else if (kind === "sparkle") {
    body = [[0, 0], [-60, 40], [40, 60]].map(([dx, dy]) => (
      <path key={`${dx}`} d={`M${dx},${dy - 22} l6,16 l16,6 l-16,6 l-6,16 l-6,-16 l-16,-6 l16,-6 z`} fill="#FFE066" stroke="#1B1B1B" strokeWidth={4} />));
  } else if (kind === "sweat") {
    body = (<><path d="M0,-34 C14,-12 18,0 0,12 C-18,0 -14,-12 0,-34 Z" fill="#7EC8F2" stroke="#1B1B1B" strokeWidth={4} />
      <ellipse cx={-5} cy={-2} rx={4} ry={6} fill="#FFFFFF" opacity={0.8} /></>);
  } else if (kind === "!" || kind === "?") {
    body = <text x={0} y={0} fontFamily="DejaVu Sans" fontWeight="bold" fontSize={78} textAnchor="middle" fill="#FFD23F" stroke="#1B1B1B" strokeWidth={6} paintOrder="stroke">{kind}</text>;
  }
  return <g transform={`translate(${x.toFixed(1)},${y.toFixed(1)}) scale(${sc.toFixed(3)})`}>{body}</g>;
};

/** Plano das personagens (z = 0). counterRx endireita as personagens na vista de cima (efeito "pop-up"). */
export const CharactersPlane: React.FC<{ ep: Episode; row: CharFrame[]; light: Light; flick: number; counterRx: number; sortZ?: number }> = ({ ep, row, light, flick, counterRx }) => {
  const frame = useCurrentFrame();
  const prevRow = ep.frames[Math.max(0, Math.min(frame, ep.frames.length - 1) - 3)] ?? [];
  return (
  <div style={{ position: "absolute", left: 0, top: 0, width: W, height: ROOM.FLOOR, transformOrigin: "0 0",
                transform: `${useCamT()} translate(0px, ${ROOM.FLOOR}px) rotateX(${-counterRx}deg) translate(0px, ${-ROOM.FLOOR}px)`, filter: characterFilter(light, flick) }}>
    <svg width={W} height={ROOM.FLOOR} viewBox={`0 0 ${W} ${ROOM.FLOOR}`} style={{ overflow: "hidden" }}>
      <g dangerouslySetInnerHTML={{ __html: ep.defs }} />
      {row.map((f) => <MotionLines key={`m${f.c}`} ep={ep} f={f} prev={prevRow.find((q) => q.c === f.c)} frame={frame} />)}
      {row.map((f) => (
        <g key={f.c} transform={pose(f, ep)} dangerouslySetInnerHTML={{ __html: ep.sprites[f.k] }} />
      ))}
      {row.filter((f) => f.acc).map((f) => (
        <Accent key={`a${f.c}`} kind={f.acc![0]} lt={f.acc![1]} x={f.x + 80 * ep.scale} y={charTop(f, ep.scale, ep.footY) - 10} />
      ))}
    </svg>
  </div>
  );
};

/** Sombras: contacto (elipse sob os pés) + sombra projetada deitada no chão (silhueta). */
const CastShadowPlane: React.FC<{ ep: Episode; row: CharFrame[]; light: Light; sortZ?: number }> = ({ ep, row, light }) => (
    <div style={{ position: "absolute", left: 0, top: 0, width: W, height: ROOM.FLOOR, transformOrigin: "0 0",
                  transform: `${useCamT()} translate(0px, ${ROOM.FLOOR}px) rotateX(84deg) scaleY(0.62) translate(0px, ${-ROOM.FLOOR}px)`, opacity: light.shadow, filter: "brightness(0) blur(4px)" }}>
      <svg width={W} height={ROOM.FLOOR} viewBox={`0 0 ${W} ${ROOM.FLOOR}`} style={{ overflow: "hidden" }}>
        <g dangerouslySetInnerHTML={{ __html: ep.defs }} />
        {row.map((f) => <g key={f.c} transform={pose(f, ep)} dangerouslySetInnerHTML={{ __html: ep.sprites[f.k] }} />)}
      </svg>
    </div>
);

export const Shadows = ({ ep, row, light }: { ep: Episode; row: CharFrame[]; light: Light }) => (
  <>
    {row.map((f) => {
      const air = Math.max(0, -f.dy) / 120;                 // no ar a sombra encolhe e clareia
      return (
        <FloorDecal key={`c${f.c}`} x={f.x} z={4} w={330} d={150} opacity={Math.min(0.9, light.shadow * 2.6) * (1 - 0.6 * air)}>
          <ellipse cx={165} cy={75} rx={125 * ep.scale * (1 - 0.3 * air)} ry={40} fill={`rgb(${light.shadowColor})`} style={{ filter: "blur(6px)" }} />
        </FloorDecal>
      );
    })}
    <CastShadowPlane ep={ep} row={row} light={light} sortZ={FLOOR_LEVEL + 1} />
  </>
);

/** Over-the-shoulder: a personagem `from` em primeiro plano (2D, por cima do palco), escura e desfocada. */
export const ShoulderForeground: React.FC<{ ep: Episode; f: CharFrame; side: number }> = ({ ep, f, side }) => {
  const x = side > 0 ? W - 120 : 120;
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0, filter: "brightness(0.3) saturate(0.6) blur(4px)" }}>
      <g dangerouslySetInnerHTML={{ __html: ep.defs }} />
      <g transform={`translate(${x},${H - 820}) scale(${ep.scale * 1.9}) scale(${-side},1)`} dangerouslySetInnerHTML={{ __html: ep.sprites[f.k] }} />
    </svg>
  );
};
