// Efeitos do Episódio 9 ("StickBot, turn it off and on again"). Só reagem a fx próprios; episódios antigos não mudam.
//  blackout     → apagão: ecrã quase negro durante o beat
//  eyes         → no apagão, só os olhos da personagem em foco
//  flashlight   → no apagão, cone de lanterna a partir da personagem em foco
//  hp_hud       → HUD "FINAL ROUND · 1 HP" (faixa segura, x < 940)
//  reboot_spin  → anel de carregamento + "REBOOTING..." por cima do StickBot
//  setup_screen → painel "SETUP: SELECT LANGUAGE" por cima do StickBot
//  power_on     → clarão branco curto (tudo volta a ligar)
import React from "react";
import { AbsoluteFill } from "remotion";
import type { CharBox } from "./camera";
import type { Episode } from "./types";

type P = { ep: Episode; t: number; boxes: CharBox[]; focus: CharBox | null; proj: (x: number, y: number) => number[]; k: number };
const W = 1080, H = 1920;
const now = (ep: Episode, t: number, fx: string) => ep.beats.find((b) => b.fx.includes(fx) && t >= b.t0 && t < b.t1);
const INK = "#1B1B1B";

export const Ep9Dark: React.FC<P> = ({ ep, t, focus, proj, k }) => {
  const b = now(ep, t, "blackout");
  const on = now(ep, t, "power_on");
  const flashA = on ? Math.max(0, 1 - (t - on.t0) / 0.35) : 0;
  if (!b && flashA <= 0) return null;
  if (!b) return <AbsoluteFill style={{ backgroundColor: "#FFFFFF", opacity: flashA * 0.85 }} />;
  const lt = t - b.t0;
  const fade = Math.min(1, lt / 0.12);                      // o apagão cai em 0,12 s
  const [hx, hy] = focus ? proj(focus.head[0], focus.head[1]) : [W / 2, H / 2];
  const torch = b.fx.includes("flashlight");
  const eyes = b.fx.includes("eyes");
  const flick = torch ? 0.9 + 0.1 * Math.sin(t * 37) * Math.sin(t * 11) : 1;
  const ex = 34 * k, er = 16 * k;
  const blink = (lt % 1.6) > 1.45 ? 0.15 : 1;
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0 }}>
      <defs>
        <radialGradient id="ep9torch" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stopColor="#000" stopOpacity={1} /><stop offset="70%" stopColor="#000" stopOpacity={0.85} /><stop offset="100%" stopColor="#000" stopOpacity={0} />
        </radialGradient>
        <mask id="ep9mask">
          <rect width={W} height={H} fill="#fff" />
          {torch && <ellipse cx={hx + 40 * k} cy={hy + 230 * k} rx={300 * k * flick} ry={420 * k * flick} fill="url(#ep9torch)" />}
        </mask>
      </defs>
      <rect width={W} height={H} fill="#03040A" opacity={0.93 * fade} mask="url(#ep9mask)" />
      {torch && <polygon points={`${hx + 60 * k},${hy + 120 * k} ${hx - 240 * k},${hy + 640 * k} ${hx + 340 * k},${hy + 640 * k}`} fill="#FFF3B0" opacity={0.10 * flick} />}
      {eyes && (
        <g opacity={fade} transform={`translate(${hx},${hy}) scale(1,${blink})`}>
          <ellipse cx={-ex} cy={0} rx={er} ry={er * 1.3} fill="#fff" /><ellipse cx={ex} cy={0} rx={er} ry={er * 1.3} fill="#fff" />
          <circle cx={-ex + 4 * k} cy={2 * k} r={er * 0.45} fill={INK} /><circle cx={ex + 4 * k} cy={2 * k} r={er * 0.45} fill={INK} />
        </g>
      )}
    </svg>
  );
};

/** Elementos de interface (dentro do <svg> de interface): HUD, ecrã do StickBot, anel de reboot */
export const Ep9Overlays: React.FC<P> = ({ ep, t, boxes, proj, k }) => {
  const hud = now(ep, t, "hp_hud");
  const spin = now(ep, t, "reboot_spin");
  const setup = now(ep, t, "setup_screen");
  const bot = boxes.find((b) => b.c === "stickbot");
  const top = bot ? proj((bot.x0 + bot.x1) / 2, bot.y0) : null;
  const clampX = (x: number, half: number) => Math.max(70 + half, Math.min(930 - half, x));
  return (
    <>
      {hud && (() => {
        const lt = t - hud.t0, blink = Math.sin(t * 16) > 0;
        return (
          <g transform="translate(70,1330)" opacity={Math.min(1, lt / 0.15)}>
            <rect width={760} height={132} rx={22} fill="#000" stroke="#FFE04A" strokeWidth={7} />
            <text x={30} y={56} fontFamily="Archivo Black" fontSize={40} fill="#FFE04A">FINAL ROUND</text>
            <text x={730} y={56} textAnchor="end" fontFamily="Archivo Black" fontSize={40} fill={blink ? "#FF3B3B" : "#B01E1E"}>1 HP</text>
            <rect x={30} y={78} width={700} height={32} rx={10} fill="#3A0D10" stroke="#fff" strokeWidth={4} />
            <rect x={34} y={82} width={22} height={24} rx={6} fill={blink ? "#FF3B3B" : "#B01E1E"} />
          </g>
        );
      })()}
      {spin && top && (() => {
        const cx = clampX(top[0], 120), cy = Math.max(300, top[1] - 120 * k);
        return (
          <g transform={`translate(${cx},${cy})`}>
            {Array.from({ length: 10 }, (_, i) => { const a = (i / 10) * Math.PI * 2 + t * 9; return <circle key={i} cx={58 * Math.cos(a)} cy={58 * Math.sin(a)} r={13} fill="#47E0FF" opacity={0.2 + 0.8 * (i / 10)} stroke={INK} strokeWidth={3} />; })}
            <rect x={-120} y={84} width={240} height={52} rx={14} fill="#000" stroke="#47E0FF" strokeWidth={5} />
            <text x={0} y={121} textAnchor="middle" fontFamily="Archivo Black" fontSize={28} fill="#47E0FF">REBOOTING...</text>
          </g>
        );
      })()}
      {setup && top && (() => {
        const lt = t - setup.t0;
        const cx = clampX(top[0], 230), cy = Math.max(330, top[1] - 150 * k);
        const sel = Math.floor(lt * 5) % 4;
        const langs = ["ENGLISH", "ESPAÑOL", "日本語", "BEEP BOOP"];
        return (
          <g transform={`translate(${cx},${cy}) scale(${0.9 + 0.1 * Math.min(1, lt / 0.15)})`}>
            <rect x={-230} y={-150} width={460} height={300} rx={24} fill="#0E1A3A" stroke="#47E0FF" strokeWidth={7} />
            <text x={0} y={-100} textAnchor="middle" fontFamily="Archivo Black" fontSize={30} fill="#FFE04A">SETUP</text>
            <text x={0} y={-62} textAnchor="middle" fontFamily="Archivo Black" fontSize={26} fill="#fff">SELECT LANGUAGE</text>
            {langs.map((l, i) => (
              <g key={l} transform={`translate(0,${-18 + i * 40})`}>
                {i === sel && <rect x={-170} y={-4} width={340} height={36} rx={8} fill="#47E0FF" />}
                <text x={0} y={24} textAnchor="middle" fontFamily="Archivo Black, DejaVu Sans" fontSize={24} fill={i === sel ? INK : "#9FB4E0"}>{l}</text>
              </g>
            ))}
          </g>
        );
      })()}
    </>
  );
};
