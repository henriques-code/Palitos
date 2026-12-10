// Efeitos do Episódio 11 ("Matchy's Day Off: 1% Fuse Left"). Só reagem a fx próprios; episódios antigos não mudam.
//  FUSE HUD     → barra de "rastilho" sempre visível (o episódio tem beats com dmg_*/fuse_*), cai com números de dano
//  dmg_NN       → dano tipo jogo: "-NN%" salta da barra, barra treme e desce NN pontos
//  fuse_zero    → barra vai a 0% (o Matchy apaga-se)        fuse_full → volta a 100% (faúlha)
//  clock_HHMM   → etiqueta de hora no canto superior direito (x ≤ 920); clock_0000 = "MON 12:00 AM" a piscar
//  tent_fall    → a tenda cai em cima do Matchy; tent_down → fica abatida por cima dele (só a cabeça de fora)
//  phone_low    → ícone de bateria "1%" a piscar junto à cabeça
//  dark_dip     → o ecrã escurece (*pfft*) + fumo a sair da cabeça
//  spark_jump   → faúlha da fogueira em arco até à cabeça + estrela "DING"
import React from "react";
import { AbsoluteFill } from "remotion";
import type { CharBox } from "./camera";
import type { Episode } from "./types";

type P = { ep: Episode; t: number; boxes: CharBox[]; focus: CharBox | null; proj: (x: number, y: number) => number[]; k: number };
const INK = "#1B1B1B", YEL = "#FFE04A", RED = "#FF3B3B";
const now = (ep: Episode, t: number, fx: string) => ep.beats.find((b) => b.fx.includes(fx) && t >= b.t0 && t < b.t1);
const has = (ep: Episode, pre: string) => ep.beats.some((b) => b.fx.some((f) => f.startsWith(pre)));
const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
const eo = (x: number) => 1 - Math.pow(1 - clamp01(x), 3);

/** Valor da barra FUSE no instante t (100 → … → 0 → 100), com a queda animada em 0,25 s. */
export const fuseAt = (ep: Episode, t: number): { v: number; hit: { n: number; lt: number } | null } => {
  let v = 100, hit: { n: number; lt: number } | null = null;
  for (const b of ep.beats) {
    for (const f of b.fx) {
      let target: number | null = null, at = b.t0 + 0.15, dur = 0.25;
      if (f.startsWith("dmg_")) target = Math.max(1, v - Number(f.slice(4)));
      if (f === "fuse_zero") { target = 0; at = b.t0 + 0.05; dur = 0.35; }
      if (f === "fuse_full") { target = 100; at = b.t0 + 0.38; dur = 0.2; }
      if (target === null || t < at) continue;
      if (f.startsWith("dmg_") && t - at < 0.9) hit = { n: Number(f.slice(4)), lt: t - at };
      v = v + (target - v) * eo((t - at) / dur);
    }
  }
  return { v, hit };
};

const CLOCK: Record<string, string> = {
  clock_0800: "SUN 8:00 AM", clock_1000: "SUN 10:00 AM", clock_1300: "SUN 1:00 PM", clock_1800: "SUN 6:00 PM",
  clock_2200: "SUN 10:00 PM", clock_2359: "SUN 11:59 PM", clock_0000: "MON 12:00 AM",
};

/** Por baixo da interface (fora do <svg>): escurecer no *pfft* e clarão quando volta a acender. */
export const Ep11Dark: React.FC<P> = ({ ep, t }) => {
  const d = now(ep, t, "dark_dip");
  const sj = now(ep, t, "spark_jump");
  if (d) return <AbsoluteFill style={{ backgroundColor: "#03040A", opacity: 0.78 * eo((t - d.t0) / 0.3) }} />;
  if (sj) {
    const lt = t - sj.t0;
    const dark = lt < 0.38 ? 0.78 : 0;                       // continua escuro até a faúlha chegar à cabeça
    const flash = lt >= 0.38 ? Math.max(0, 1 - (lt - 0.38) / 0.3) : 0;
    return <>
      {dark > 0 && <AbsoluteFill style={{ backgroundColor: "#03040A", opacity: dark }} />}
      {flash > 0 && <AbsoluteFill style={{ backgroundColor: "#FFF3B0", opacity: 0.75 * flash }} />}
    </>;
  }
  return null;
};

const Star: React.FC<{ r: number; fill: string }> = ({ r, fill }) => (
  <polygon points={Array.from({ length: 10 }, (_, i) => { const a = (i / 10) * Math.PI * 2 - Math.PI / 2, rr = i % 2 ? r * 0.45 : r; return `${(rr * Math.cos(a)).toFixed(1)},${(rr * Math.sin(a)).toFixed(1)}`; }).join(" ")}
           fill={fill} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
);

/** Interface (dentro do <svg> de interface). */
export const Ep11Overlays: React.FC<P> = ({ ep, t, boxes, proj, k }) => {
  if (!has(ep, "dmg_")) return null;
  const matchy = boxes.find((b) => b.c === "matchy") ?? null;
  const beat = ep.beats.find((b) => t >= b.t0 && t < b.t1) ?? ep.beats[ep.beats.length - 1];
  const clampX = (x: number, half: number) => Math.max(70 + half, Math.min(930 - half, x));
  const els: React.ReactNode[] = [];

  // ── tenda (só no cenário parque_campismo de dia) ──
  const tf = ep.beats.find((b) => b.fx.includes("tent_fall"));
  const lastDay = [...ep.beats].reverse().find((b) => b.scene === "parque_campismo");
  if (tf && lastDay && matchy && t >= tf.t0 && t < lastDay.t1) {
    const lt = t - tf.t0;
    const [fx, fy] = proj((matchy.x0 + matchy.x1) / 2, matchy.y1);
    const [, hy] = proj(matchy.head[0], matchy.head[1]);
    const drop = lt < 0.35 ? -900 * (1 - eo(lt / 0.35)) : 0;       // cai de cima em 0,35 s
    const squash = lt > 0.35 && lt < 0.55 ? 1 - 0.18 * Math.sin(((lt - 0.35) / 0.2) * Math.PI) : 1;
    const wob = lt > 0.55 ? 4 * Math.sin(t * 9) : 0;               // ele mexe-se lá dentro
    const top = hy + 70 * k, w = 330 * k;
    els.push(
      <g key="tent" transform={`translate(${fx},${drop}) rotate(${wob},0,${fy}) translate(0,${fy}) scale(1,${squash}) translate(0,${-fy})`}>
        <path d={`M${-w},${fy} Q${-w * 0.55},${top - 40 * k} 0,${top} Q${w * 0.55},${top - 30 * k} ${w},${fy} Z`} fill="#FF8A1F" stroke={INK} strokeWidth={9} strokeLinejoin="round" />
        <path d={`M0,${top} Q${w * 0.55},${top - 30 * k} ${w},${fy} L${w * 0.45},${fy} Z`} fill="#E36A00" stroke={INK} strokeWidth={6} />
        <path d={`M${-w * 0.7},${fy - 40 * k} L${-w * 0.2},${top + 90 * k} M${w * 0.15},${top + 60 * k} L${w * 0.6},${fy - 30 * k}`} stroke={INK} strokeWidth={5} opacity={0.5} />
        <rect x={-130 * k} y={fy - 150 * k} width={260 * k} height={56 * k} rx={10 * k} fill="#FFF4E0" stroke={INK} strokeWidth={5} transform={`rotate(-8,0,${fy - 120 * k})`} />
        <text x={0} y={fy - 110 * k} textAnchor="middle" fontFamily="Archivo Black" fontSize={30 * k} fill={INK} transform={`rotate(-8,0,${fy - 120 * k})`}>GRANDPA'S</text>
      </g>,
    );
    if (lt > 0.33 && lt < 0.7) {                                   // pó do impacto
      const a = 1 - (lt - 0.33) / 0.37;
      for (let i = 0; i < 6; i++) els.push(<circle key={`du${i}`} cx={fx + (i - 2.5) * 120 * k * (1 + (lt - 0.33) * 2)} cy={fy - 20 * k} r={(28 + i * 4) * k} fill="#D9C7A8" stroke={INK} strokeWidth={4} opacity={0.8 * a} />);
    }
  }

  // ── bateria 1% ──
  const pl = now(ep, t, "phone_low");
  if (pl && matchy) {
    const [hx, hy] = proj(matchy.head[0], matchy.head[1]);
    const blink = Math.sin(t * 14) > 0;
    const cx = clampX(hx + 170 * k, 90), cy = Math.max(330, hy - 120 * k);
    els.push(
      <g key="bat" transform={`translate(${cx},${cy}) scale(${0.85 + 0.15 * eo((t - pl.t0) / 0.15)})`}>
        <rect x={-85} y={-44} width={160} height={88} rx={16} fill="#000" stroke="#fff" strokeWidth={6} />
        <rect x={75} y={-18} width={14} height={36} rx={4} fill="#fff" />
        <rect x={-75} y={-34} width={14} height={68} rx={5} fill={blink ? RED : "#7A1010"} />
        <text x={14} y={16} textAnchor="middle" fontFamily="Archivo Black" fontSize={46} fill={blink ? RED : "#fff"}>1%</text>
      </g>,
    );
  }

  // ── fumo a sair da cabeça (*pfft*) ──
  const dd = now(ep, t, "dark_dip");
  if (dd && matchy) {
    const [hx, hy] = proj(matchy.head[0], matchy.y0);
    const lt = t - dd.t0;
    for (let i = 0; i < 5; i++) {
      const p = clamp01((lt - i * 0.08) / 0.6);
      if (p <= 0) continue;
      els.push(<circle key={`sm${i}`} cx={hx + 30 * Math.sin(i * 2.1 + lt * 3) * k} cy={hy - p * 260 * k} r={(22 + p * 40) * k} fill="#9AA0A8" stroke={INK} strokeWidth={4} opacity={0.85 * (1 - p)} />);
    }
  }

  // ── faúlha da fogueira até à cabeça + DING ──
  const sj = now(ep, t, "spark_jump");
  if (sj && matchy) {
    const lt = t - sj.t0;
    const [hx, hy] = proj(matchy.head[0], matchy.y0 + 20);
    const sx = Math.min(900, hx + 380), sy = Math.min(1560, hy + 520);
    if (lt < 0.4) {
      const p = eo(lt / 0.38);
      const x = sx + (hx - sx) * p, y = sy + (hy - sy) * p - 260 * Math.sin(p * Math.PI);
      for (let i = 1; i <= 4; i++) {
        const q = Math.max(0, p - i * 0.06);
        els.push(<circle key={`tr${i}`} cx={sx + (hx - sx) * q} cy={sy + (hy - sy) * q - 260 * Math.sin(q * Math.PI)} r={14 - i * 2.5} fill="#FFB347" opacity={0.8 - i * 0.15} />);
      }
      els.push(<g key="spk" transform={`translate(${x},${y}) rotate(${lt * 900})`}><Star r={30} fill={YEL} /></g>);
    } else if (lt < 1.1) {
      const q = lt - 0.4, s = q < 0.12 ? 0.6 + 3.5 * q : Math.max(0.9, 1.02 - (q - 0.12) * 0.15);
      const a = q > 0.8 ? 1 - (q - 0.8) / 0.3 : 1;
      els.push(
        <g key="ding" transform={`translate(${clampX(hx + 150, 110)},${Math.max(320, hy - 40)}) scale(${s})`} opacity={a}>
          <Star r={95} fill={YEL} />
          <text x={0} y={16} textAnchor="middle" fontFamily="Archivo Black" fontSize={44} fill={INK}>DING!</text>
        </g>,
      );
    }
  }

  // ── etiqueta de hora (canto superior direito, x ≤ 920) ──
  const cb = [...ep.beats].reverse().find((b) => b.t0 <= t && b.fx.some((f) => CLOCK[f]));
  if (cb) {
    const key = cb.fx.find((f) => CLOCK[f])!;
    const lt = t - cb.t0, mon = key === "clock_0000";
    const label = CLOCK[key], pop = 1 + 0.12 * Math.max(0, 1 - lt / 0.2);
    const flick = mon && Math.sin(t * 16) > 0;
    els.push(
      <g key="clk" transform={`translate(750,62) scale(${pop})`}>
        <rect x={-170} y={-42} width={340} height={84} rx={22} fill={mon ? (flick ? RED : "#000") : "#000"} stroke={YEL} strokeWidth={6} />
        <circle cx={-128} cy={0} r={24} fill="#fff" stroke={INK} strokeWidth={4} />
        <path d={`M-128,0 L-128,-15 M-128,0 L${-128 + 12 * Math.cos(t * 6)},${12 * Math.sin(t * 6)}`} stroke={INK} strokeWidth={4} strokeLinecap="round" />
        <text x={22} y={14} textAnchor="middle" fontFamily="Archivo Black" fontSize={38} fill={mon && !flick ? RED : "#fff"}>{label}</text>
      </g>,
    );
  }

  // ── barra FUSE (faixa segura: x 70–900, y 1390–1530) ──
  const { v, hit } = fuseAt(ep, t);
  const shake = hit && hit.lt < 0.25 ? 10 * Math.sin(hit.lt * 90) * (1 - hit.lt / 0.25) : 0;
  const col = v > 60 ? "#41D36A" : v > 25 ? "#FFB020" : RED;
  const low = v <= 25 && Math.sin(t * 14) > 0;
  const inCta = !!beat.cta;
  els.push(
    <g key="fuse" transform={`translate(${70 + shake},1390)`}>
      <rect width={830} height={136} rx={24} fill="#000" stroke={inCta ? YEL : YEL} strokeWidth={7} />
      <text x={28} y={54} fontFamily="Archivo Black" fontSize={40} fill={YEL}>FUSE</text>
      <text x={802} y={54} textAnchor="end" fontFamily="Archivo Black" fontSize={44} fill={v <= 25 ? (low ? RED : "#fff") : "#fff"}>{`${Math.round(v)}%`}</text>
      <rect x={28} y={74} width={774} height={40} rx={12} fill="#2A1A10" stroke="#fff" strokeWidth={4} />
      {v > 0.5 && <rect x={32} y={78} width={Math.max(10, 766 * v / 100)} height={32} rx={9} fill={col} />}
      {v > 0.5 && <rect x={32} y={80} width={Math.max(10, 766 * v / 100)} height={9} rx={4} fill="#fff" opacity={0.35} />}
    </g>,
  );
  if (hit) {
    const a = hit.lt < 0.6 ? 1 : 1 - (hit.lt - 0.6) / 0.3;
    const s = hit.lt < 0.12 ? 0.5 + 4.5 * hit.lt : 1.04;
    els.push(
      <g key="dmg" transform={`translate(${700},${1360 - 120 * eo(hit.lt / 0.7)}) scale(${s}) rotate(-8)`} opacity={a}>
        <text x={0} y={0} textAnchor="middle" fontFamily="Archivo Black" fontSize={84} fill={RED} stroke={INK} strokeWidth={10} paintOrder="stroke">{`-${hit.n}%`}</text>
      </g>,
    );
  }
  return <>{els}</>;
};
