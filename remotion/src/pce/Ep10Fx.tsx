// Efeitos do Episódio 10 ("Doctor, how many lives do I have?"). Só reagem a fx próprios; episódios antigos não mudam.
//  lives_3 / lives_2 / lives_1 → HUD de corações ♥♥♥ (faixa segura, x < 940, y < 1600); "pop" quando o número muda
//  pov_thumb    → polegar a carregar no botão do comando (flash de 0,5 s)
//  gurney_hit   → maca a atravessar o ecrã e a atingir o Matchy
//  lag_stutter  → "LAG 999 ms" a piscar + barras de rede
//  game_view    → vista de jogo: linhas de varrimento, cantos amarelos, "PLAYER 1"
//  hole_edge    → buraco à frente dos pés da personagem em foco
//  pause_screen → ecrã de pausa: escurece e mostra "❚❚ PAUSED"
import React from "react";
import { AbsoluteFill } from "remotion";
import type { CharBox } from "./camera";
import type { Episode } from "./types";

type P = { ep: Episode; t: number; boxes: CharBox[]; focus: CharBox | null; proj: (x: number, y: number) => number[]; k: number };
const W = 1080, H = 1920;
const INK = "#1B1B1B";
const now = (ep: Episode, t: number, fx: string) => ep.beats.find((b) => b.fx.includes(fx) && t >= b.t0 && t < b.t1);
const HEART = "M0,16 C-30,-4 -26,-30 -9,-30 C-3,-30 0,-23 0,-21 C0,-23 3,-30 9,-30 C26,-30 30,-4 0,16 Z";

/** Camada por baixo da interface (por cima do cenário): varrimento, buraco, escurecimento da pausa */
export const Ep10Under: React.FC<P> = ({ ep, t, focus, proj, k }) => {
  const gv = now(ep, t, "game_view");
  const hole = now(ep, t, "hole_edge");
  const pause = now(ep, t, "pause_screen");
  if (!gv && !hole && !pause) return null;
  const [fx0, fy0] = focus ? proj((focus.x0 + focus.x1) / 2, focus.y1) : [W / 2, 1250];
  const wob = hole ? Math.sin((t - hole.t0) * 9) * 6 : 0;
  return (
    <>
      {gv && <AbsoluteFill style={{ backgroundImage: "repeating-linear-gradient(0deg, rgba(0,0,0,0.10) 0, rgba(0,0,0,0.10) 3px, rgba(0,0,0,0) 3px, rgba(0,0,0,0) 8px)", mixBlendMode: "multiply" }} />}
      {hole && (
        <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0 }}>
          <defs><radialGradient id="ep10hole" cx="50%" cy="50%" r="50%"><stop offset="0%" stopColor="#000" /><stop offset="75%" stopColor="#05060C" /><stop offset="100%" stopColor="#1B1B1B" /></radialGradient></defs>
          <ellipse cx={Math.min(760, Math.max(320, fx0)) + wob} cy={Math.min(1480, fy0 + 40 * k)} rx={330 * Math.min(1.1, k)} ry={70 * Math.min(1.1, k)} fill="url(#ep10hole)" stroke="#FFE04A" strokeWidth={8} strokeDasharray="26 16" />
        </svg>
      )}
      {pause && <AbsoluteFill style={{ backgroundColor: "#0B1030", opacity: 0.38 * Math.min(1, (t - pause.t0) / 0.08) }} />}
    </>
  );
};

/** Elementos de interface (dentro do <svg> de interface) */
export const Ep10Overlays: React.FC<P> = ({ ep, t, boxes, proj, k }) => {
  const lives = [3, 2, 1].map((n) => ({ n, b: now(ep, t, `lives_${n}`) })).find((x) => x.b);
  const thumb = now(ep, t, "pov_thumb");
  const gurney = now(ep, t, "gurney_hit");
  const lag = now(ep, t, "lag_stutter");
  const gv = now(ep, t, "game_view");
  const pause = now(ep, t, "pause_screen");
  return (
    <>
      {lives && (() => {
        const lt = t - lives.b!.t0;
        const pop = lt < 0.3 ? 1 + 0.35 * Math.sin((lt / 0.3) * Math.PI) : 1;
        return (
          <g transform="translate(560,1440)" opacity={Math.min(1, lt / 0.1)}>
            <rect x={-10} y={-48} width={380} height={84} rx={22} fill="#000" opacity={0.78} stroke="#fff" strokeWidth={5} />
            {[0, 1, 2].map((i) => {
              const alive = i < lives.n;
              const isLost = i === lives.n && lives.n < 3 && lt < 0.3;       // o coração que acabou de se perder estala
              return (
                <g key={i} transform={`translate(${60 + i * 120},-8) scale(${alive ? pop : isLost ? 1 + lt * 2 : 1})`} opacity={isLost ? 1 - lt / 0.3 : 1}>
                  <path d={HEART} fill={alive ? "#FF3B4E" : "#2A2A36"} stroke={alive ? INK : "#7A7A8C"} strokeWidth={alive ? 5 : 4} strokeLinejoin="round" />
                  {alive && <ellipse cx={-10} cy={-16} rx={6} ry={4} fill="#fff" opacity={0.8} />}
                </g>
              );
            })}
          </g>
        );
      })()}
      {thumb && (() => {
        const lt = t - thumb.t0, press = Math.min(1, lt / 0.18);
        const s = 1 - 0.14 * press;
        return (
          <g transform="translate(540,960)">
            <rect x={-300} y={-260} width={600} height={520} rx={90} fill="#222B4A" stroke={INK} strokeWidth={10} />
            <circle cx={0} cy={0} r={150} fill="#101528" stroke={INK} strokeWidth={8} />
            <circle cx={0} cy={0} r={110 * (1 - 0.1 * press)} fill="#E8293C" stroke={INK} strokeWidth={9} />
            <g transform={`translate(30,40) scale(${s})`}>
              <ellipse cx={0} cy={0} rx={125} ry={105} fill="#FFD9A0" stroke={INK} strokeWidth={9} />
              <path d="M-70,-20 Q0,-60 70,-20" fill="none" stroke="#E0B070" strokeWidth={6} />
            </g>
            {press > 0.9 && <circle cx={0} cy={0} r={200} fill="none" stroke="#fff" strokeWidth={8} opacity={0.7} />}
          </g>
        );
      })()}
      {gurney && (() => {
        const lt = t - gurney.t0, x = 1300 - 2100 * Math.min(1, lt / 0.32);
        if (x < -400) return null;
        return (
          <g transform={`translate(${x},1180) rotate(-3)`}>
            <rect x={-170} y={-30} width={340} height={26} rx={8} fill="#E6EEF5" stroke={INK} strokeWidth={7} />
            <rect x={-150} y={-70} width={220} height={40} rx={18} fill="#B9D7EA" stroke={INK} strokeWidth={7} />
            <line x1={-120} y1={-4} x2={-120} y2={50} stroke={INK} strokeWidth={9} /><line x1={120} y1={-4} x2={120} y2={50} stroke={INK} strokeWidth={9} />
            <circle cx={-120} cy={62} r={20} fill="#555" stroke={INK} strokeWidth={7} /><circle cx={120} cy={62} r={20} fill="#555" stroke={INK} strokeWidth={7} />
            {[0, 1, 2].map((i) => <line key={i} x1={210 + i * 40} y1={-20 + i * 16} x2={290 + i * 40} y2={-20 + i * 16} stroke="#fff" strokeWidth={6} opacity={0.7} />)}
          </g>
        );
      })()}
      {lag && (() => {
        const on = Math.sin(t * 18) > -0.3;
        return (
          <g transform="translate(560,1330)" opacity={on ? 1 : 0.35}>
            <rect width={370} height={74} rx={16} fill="#000" stroke="#FF3B3B" strokeWidth={6} />
            <text x={20} y={52} fontFamily="Archivo Black" fontSize={38} fill="#FF3B3B">LAG 999 ms</text>
            {[0, 1, 2].map((i) => <rect key={i} x={290 + i * 20} y={52 - 12 * (i + 1)} width={12} height={12 * (i + 1)} fill={i === 0 ? "#FF3B3B" : "#5A2A2A"} />)}
          </g>
        );
      })()}
      {gv && !pause && (
        <g>
          <g stroke="#FFE04A" strokeWidth={9} fill="none" strokeLinecap="round" opacity={0.9}>
            <path d="M40,260 V190 H110" /><path d="M900,260 V190 H830" /><path d="M40,1560 V1620 H110" /><path d="M900,1560 V1620 H830" />
          </g>
          <text x={930} y={1335} textAnchor="end" fontFamily="Archivo Black" fontSize={30} fill="#FFE04A" opacity={0.95}>PLAYER 1</text>
        </g>
      )}
      {pause && (() => {
        const blink = Math.sin(t * 7) > -0.4;
        return (
          <g transform="translate(560,1250)" opacity={blink ? 1 : 0.55}>
            <rect width={370} height={96} rx={20} fill="#000" stroke="#FFE04A" strokeWidth={7} />
            <rect x={28} y={26} width={14} height={44} rx={3} fill="#FFE04A" /><rect x={54} y={26} width={14} height={44} rx={3} fill="#FFE04A" />
            <text x={96} y={66} fontFamily="Archivo Black" fontSize={40} fill="#FFE04A">PAUSED</text>
          </g>
        );
      })()}
    </>
  );
};
