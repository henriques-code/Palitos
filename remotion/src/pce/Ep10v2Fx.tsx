// Episódio 10 v2 (um só cenário): o mundo do jogo (EP10G) é desenhado DENTRO do monitor do quarto do Lagzilla.
// Só reage a fx próprios; outros episódios não mudam.
//  monitor_full   → o jogo ocupa o ecrã inteiro (abertura: parece o "mundo real")
//  monitor_pull   → revelação: o ecrã inteiro encolhe até ao monitor na parede
//  monitor        → monitor na parede com o jogo lá dentro (também é o estado por omissão)
//  monitor_zoom   → o monitor cresce até ao ecrã inteiro ("I can SEE you")
//  monitor_knock  → pancadas no vidro (tremor + anéis) e racha aos 1,1 s do beat
//  monitor_crack  → vidro rachado (fica)
//  arm_grab       → braço de palito sai do monitor, tira o comando ao Lagzilla e volta para dentro
//  lag_lives_3/2  → corações por cima da cabeça do Lagzilla
//  chat_jump / chat_lol / chat_dance / chat_q → mensagens do chat ao lado do monitor
import React from "react";
import type { CharBox } from "./camera";
import type { Episode } from "./types";

type P = { ep: Episode; t: number; boxes: CharBox[]; focus: CharBox | null; proj: (x: number, y: number) => number[]; k: number; close?: boolean };
const W = 1080, H = 1920, INK = "#1B1B1B";
const at = (ep: Episode, t: number, fx: string) => ep.beats.find((b) => b.fx.includes(fx) && t >= b.t0 && t < b.t1);
const ease = (x: number) => { const c = Math.max(0, Math.min(1, x)); return c * c * (3 - 2 * c); };
const lerp = (a: number, b: number, p: number) => a + (b - a) * p;
const HEART = "M0,16 C-30,-4 -26,-30 -9,-30 C-3,-30 0,-23 0,-21 C0,-23 3,-30 9,-30 C26,-30 30,-4 0,16 Z";

// monitor no mundo (centro, largura, altura) e faixa do jogo que se vê lá dentro (1080 x 900, centrada em y=1050)
const WALL = { x: 210, y: 345, w: 680, h: 540 };   // ecrã: abaixo da legenda/etiqueta (y≈330), acima das cabeças (y≈880)
const CROP_CY = 1060;

type Rect = { x: number; y: number; w: number; h: number };
export const monitorRect = (ep: Episode, t: number, _proj: P["proj"], _k: number, close = false): { r: Rect; full: number } | null => {
  if (ep.id !== "EP10") return null;
  const wall: Rect = { ...WALL };
  const full: Rect = { x: 0, y: 0, w: W, h: H };
  const mix = (p: number): Rect => ({ x: lerp(wall.x, full.x, p), y: lerp(wall.y, full.y, p), w: lerp(wall.w, full.w, p), h: lerp(wall.h, full.h, p) });
  if (at(ep, t, "monitor_full")) return { r: full, full: 1 };
  const pull = at(ep, t, "monitor_pull");
  if (pull) { const p = 1 - ease((t - pull.t0) / (pull.t1 - pull.t0)); return { r: mix(p), full: p }; }
  const zoom = at(ep, t, "monitor_zoom");
  if (zoom) { const p = ease((t - zoom.t0) / 0.3); return { r: mix(p), full: p }; }
  if (close) return null;   // planos fechados: só a cara do Lagzilla
  return { r: wall, full: 0 };
};

/** Monitor com o jogo lá dentro (por cima do cenário, por baixo da interface). game = <EpisodeComp id="EP10G" bare /> */
export const Ep10v2Monitor: React.FC<P & { game: React.ReactNode }> = ({ ep, t, proj, close, game }) => {
  const k = 1;
  const m = monitorRect(ep, t, proj, k, close);
  if (!m) return null;
  let { r } = m;
  const knock = at(ep, t, "monitor_knock");
  const klt = knock ? t - knock.t0 : -1;
  if (knock && klt > 0.45 && klt < 1.2) r = { ...r, x: r.x + 7 * Math.sin(klt * 90) * (1 - m.full), y: r.y + 3 * Math.cos(klt * 77) };
  // faixa do jogo visível: mesma proporção do rectângulo (sem deformar)
  const cw = W, ch = Math.min(H, (W * r.h) / r.w);
  const cy = Math.max(ch / 2, Math.min(H - ch / 2, lerp(CROP_CY, H / 2, m.full)));
  const s = r.w / cw;
  const bz = 22 * k * (1 - m.full);
  const cracked = !!at(ep, t, "monitor_crack") || (knock && klt > 1.1);
  return (
    <>
      {/* luz do ecrã na parede */}
      {m.full < 1 && <div style={{ position: "absolute", left: r.x - 120, top: r.y - 90, width: r.w + 240, height: r.h + 180, borderRadius: 60,
        background: "radial-gradient(ellipse at center, rgba(90,200,255,0.35) 0%, rgba(90,200,255,0) 70%)", opacity: 1 - m.full }} />}
      <div style={{ position: "absolute", left: r.x - bz, top: r.y - bz, width: r.w + 2 * bz, height: r.h + 2 * bz,
        background: "#15161C", borderRadius: 18 * k * (1 - m.full), border: m.full < 1 ? `${6 * k}px solid ${INK}` : undefined,
        boxShadow: m.full < 1 ? "0 0 50px rgba(90,200,255,0.55)" : undefined }}>
        <div style={{ position: "absolute", left: bz, top: bz, width: r.w, height: r.h, overflow: "hidden", borderRadius: 6 * k * (1 - m.full), background: "#000" }}>
          <div style={{ position: "absolute", left: 0, top: -(cy - ch / 2) * s, width: W, height: H, transform: `scale(${s})`, transformOrigin: "0 0" }}>{game}</div>
          {/* brilho do vidro */}
          <div style={{ position: "absolute", inset: 0, background: "linear-gradient(135deg, rgba(255,255,255,0.14) 0%, rgba(255,255,255,0) 40%)", opacity: 1 - m.full }} />
          <svg width={r.w} height={r.h} viewBox={`0 0 ${r.w} ${r.h}`} style={{ position: "absolute", inset: 0 }}>
            {knock && [0.5, 0.65, 0.8, 0.95].filter((kt) => klt > kt && klt < kt + 0.3).map((kt) => {
              const q = (klt - kt) / 0.3;
              return <circle key={kt} cx={r.w * 0.5} cy={r.h * 0.42} r={(20 + 90 * q) * k} fill="none" stroke="#fff" strokeWidth={8 * k * (1 - q)} opacity={1 - q} />;
            })}
            {cracked && (() => {
              const cx0 = r.w * 0.5, cy0 = r.h * 0.42, L = Math.max(r.w, r.h);
              const rays = [[-0.62, -0.38], [0.55, -0.5], [0.7, 0.2], [-0.4, 0.55], [0.12, 0.7], [-0.75, 0.05]];
              const d = rays.map(([dx, dy], i) => `M${cx0},${cy0} L${cx0 + dx * L * 0.25},${cy0 + dy * L * 0.22 + (i % 2 ? 8 : -6)} L${cx0 + dx * L * 0.55},${cy0 + dy * L * 0.5}`).join(" ");
              return (<g strokeLinecap="round" strokeLinejoin="round" fill="none">
                <path d={d} stroke={INK} strokeWidth={9 * k} opacity={0.55} />
                <path d={d} stroke="#fff" strokeWidth={4 * k} />
                <circle cx={cx0} cy={cy0} r={16 * k} fill="#fff" stroke={INK} strokeWidth={4 * k} />
              </g>);
            })()}
          </svg>
        </div>
      </div>
    </>
  );
};

const CHAT: Record<string, string[]> = {
  chat_jump: ["JUMP!!", "jump lol", "JUMP x3"],
  chat_lol: ["LOL", "LMAOOO", "XD XD"],
  chat_dance: ["DANCE!!", "dance lol", "DANCE x3"],
  chat_q: ["???", "bro...", "HE SEES US"],
};
const UCOL = ["#FF5C8A", "#5CE1FF", "#FFE04A", "#8CFF6B", "#C59BFF", "#FF9F43"];

/** Interface do EP10 v2 (dentro do <svg> da interface): chat, braço, corações do Lagzilla */
export const Ep10v2Overlays: React.FC<P> = ({ ep, t, boxes, proj, close }) => {
  if (ep.id !== "EP10") return null;
  const m = monitorRect(ep, t, proj, 1, close) ?? { r: { ...WALL }, full: 0, hidden: true };
  const hidden = "hidden" in m;
  const { r } = m;
  const out: React.ReactNode[] = [];
  // ── chat (fora do ecrã inteiro) ──
  const msgs = ep.beats.filter((b) => t >= b.t0).flatMap((b) => b.fx.filter((f) => CHAT[f]).flatMap((f) => CHAT[f].map((txt, i) => ({ txt, t0: b.t0 + 0.12 + i * 0.22 }))))
    .filter((x) => t >= x.t0).slice(-4);
  if (msgs.length && m.full < 0.3 && !hidden) {
    const cy0 = r.y + 80;   // correção 6 (09/12): abaixo da etiqueta do nome, que desce com legendas de 2 linhas
    const px = 22, py = cy0 + 60;
    out.push(<g key="chathead" opacity={1 - m.full}><rect x={px} y={cy0} width={172} height={44} rx={12} fill="#9146FF" stroke="#fff" strokeWidth={3} />
      <text x={px + 86} y={cy0 + 31} textAnchor="middle" fontFamily="Archivo Black" fontSize={24} fill="#fff">LIVE CHAT</text></g>);
    msgs.forEach((x, i) => {
      const a = Math.min(1, (t - x.t0) / 0.12), y = py + 20 + i * 64;
      const ui = (Math.round(x.t0 * 10) + i) % UCOL.length;
      const w = Math.min(176, 34 + x.txt.length * 17);
      out.push(<g key={`c${x.t0}`} opacity={a * (1 - m.full)} transform={`translate(${px + 8 * (1 - a)},${y})`}>
        <rect x={0} y={0} width={w} height={52} rx={14} fill="#0E0F18" opacity={0.9} stroke={UCOL[ui]} strokeWidth={4} />
        <text x={14} y={36} fontFamily="Archivo Black" fontSize={x.txt.length > 8 ? 22 : 27} fill="#fff">{x.txt}</text>
      </g>);
    });
  }
  // ── braço que sai do monitor ──
  const arm = at(ep, t, "arm_grab");
  const lz = boxes.find((b) => b.c === "lagzilla");
  if (arm && lz && m.full < 0.5 && !hidden) {
    const lt = t - arm.t0;
    const ext = lt < 0.35 ? ease(lt / 0.35) : lt < 0.55 ? 1 : 1 - ease((lt - 0.55) / 0.4);
    if (ext > 0.01) {
      const [hx, hy] = proj((lz.x0 + lz.x1) / 2 + 20, lz.head[1] + (lz.y1 - lz.head[1]) * 0.42);
      const sx = r.x + r.w * 0.5, sy = r.y + r.h * 0.62;
      const tx = lerp(sx, hx, ext), ty = lerp(sy, hy, ext);
      const ex = lerp(sx, tx, 0.5) + 60 * ext, ey = lerp(sy, ty, 0.5) - 40 * ext;
      const d = `M${sx},${sy} Q${ex},${ey} ${tx},${ty}`;
      const holding = lt >= 0.35;
      out.push(<g key="arm" strokeLinecap="round" fill="none">
        <path d={d} stroke={INK} strokeWidth={34} />
        <path d={d} stroke="#D49A5C" strokeWidth={20} />
        {holding && <g transform={`translate(${tx},${ty + 18}) rotate(-12)`}>
          <rect x={-62} y={-28} width={124} height={56} rx={24} fill="#2B2D3A" stroke={INK} strokeWidth={6} />
          <circle cx={-30} cy={0} r={9} fill="#fff" /><circle cx={28} cy={-6} r={8} fill="#FF3B4E" /><circle cx={42} cy={8} r={8} fill="#5CE1FF" />
        </g>}
        <circle cx={tx} cy={ty} r={22} fill="#D49A5C" stroke={INK} strokeWidth={6} />
      </g>);
    }
  }
  // ── corações do Lagzilla ──
  const lives = [3, 2].map((n) => ({ n, b: at(ep, t, `lag_lives_${n}`) })).find((x) => x.b);
  if (lives) {   // correção 1: no r7 o Lagzilla já está dentro do jogo
    const lt = t - lives.b!.t0;
    const pop = lt < 0.3 ? 1 + 0.35 * Math.sin((lt / 0.3) * Math.PI) : 1;
    out.push(<g key="lh" transform="translate(540,1520)" opacity={Math.min(1, lt / 0.12)}>
      <rect x={-200} y={-52} width={400} height={84} rx={22} fill="#000" opacity={0.82} stroke="#FFE04A" strokeWidth={5} />
      <text x={0} y={-62} textAnchor="middle" fontFamily="Archivo Black" fontSize={30} fill="#FFE04A" stroke={INK} strokeWidth={8} paintOrder="stroke">LAGZILLA</text>
      {[0, 1, 2].map((i) => {
        const alive = i < lives.n, lost = i === lives.n && lt < 0.3;
        return <g key={i} transform={`translate(${-110 + i * 110},-10) scale(${alive ? pop : lost ? 1 + lt * 2 : 1})`} opacity={lost ? 1 - lt / 0.3 : 1}>
          <path d={HEART} fill={alive ? "#FF3B4E" : "#2A2A36"} stroke={alive ? INK : "#7A7A8C"} strokeWidth={5} strokeLinejoin="round" />
        </g>;
      })}
    </g>);
  }
  return <>{out}</>;
};
