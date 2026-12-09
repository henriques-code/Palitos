// Interface no ecrã (não se mexe com a câmara): legenda, etiqueta do nome, CTA.
// Estilo igual ao S06 aprovado: caixa branca, contorno, palavras em MAIÚSCULAS a vermelho.
import React from "react";

const K = "#1E1A18";
const eo = (k: number) => 1 - Math.pow(1 - Math.max(0, Math.min(1, k)), 3);
export const NAME_COLOR: Record<string, string> = {
  matchy: "#E3402F", olive: "#7FA03A", grandpa: "#8A5A3C", gus: "#C2B66E", stickbot: "#9AA6B5", lagzilla: "#4B2E83", lexi: "#FF7EB6",
};

export const Caption: React.FC<{ text: string; lt: number; y?: number }> = ({ text, lt, y = 110 }) => {
  const rows: string[][] = [[]];
  for (const w of text.split(" ")) {
    const cur = rows[rows.length - 1];
    if ([...cur, w].join(" ").length > 24 && cur.length) rows.push([]);
    rows[rows.length - 1].push(w);
  }
  const fs = rows.length <= 2 ? 56 : 48;
  const lh = fs * 1.25;
  const h = 60 + lh * rows.length;
  const k = eo(lt / 0.12);
  return (
    <g transform={`translate(540,${y + h / 2}) scale(${0.92 + 0.08 * k}) translate(-540,${-(y + h / 2)})`} opacity={0.3 + 0.7 * k}>
      <rect x={70} y={y} width={940} height={h} rx={30} fill="#fff" stroke={K} strokeWidth={8} />
      {rows.map((r, j) => (
        <text key={j} x={540} y={y + 30 + fs * 0.95 + j * lh} textAnchor="middle" fontFamily="Poppins" fontWeight={700} fontSize={fs} fill={K}>
          {r.map((w, i) => {
            const core = w.replace(/[!.,?:*]/g, "");
            const red = core.length > 2 && core === core.toUpperCase() && /[A-Z]/.test(core);
            return <tspan key={i} fill={red ? "#E2232E" : K}>{(i ? " " : "") + w}</tspan>;
          })}
        </text>
      ))}
    </g>
  );
};

export const captionBottom = (text: string, y = 110) => {
  let rows = 1, cur = "";
  for (const w of text.split(" ")) {
    if ((cur + " " + w).trim().length > 24 && cur) { rows++; cur = w; } else cur = (cur + " " + w).trim();
  }
  return y + 60 + (rows <= 2 ? 56 : 48) * 1.25 * rows;
};

export const NameTag: React.FC<{ name: string; color: string; lt: number; x: number; y: number }> = ({ name, color, lt, x, y }) => {
  const k = eo(lt / 0.25);
  const w = name.length * 34 + 80;
  return (
    <g transform={`translate(${(x - (w + x) * (1 - k)).toFixed(1)},${y})`}>
      <rect x={0} y={0} width={w} height={78} rx={18} fill="#fff" stroke={K} strokeWidth={7} />
      <rect x={0} y={0} width={28} height={78} rx={12} fill={color} stroke={K} strokeWidth={7} />
      <text x={46} y={56} fontFamily="Archivo Black" fontSize={40} fill={K}>{name}</text>
    </g>
  );
};

/** CTA: nunca sai da faixa (parte em 2 linhas e ajusta a letra). */
export const Cta: React.FC<{ text: string; lt: number; y?: number; dark?: boolean }> = ({ text, lt, y = 1380, dark = false }) => {
  const k = eo(lt / 0.2);
  const maxW = 740, cw = 0.72;
  let lines = [text];
  if (text.length * cw * 56 > maxW) {
    const q = text.indexOf("? ");
    let cut = q >= 0 ? q + 1 : -1;
    if (cut < 0) {
      const sp = [...text].map((c, i) => (c === " " ? i : -1)).filter((i) => i >= 0);
      cut = sp.reduce((a, b) => (Math.abs(b - text.length / 2) < Math.abs(a - text.length / 2) ? b : a), sp[0]);
    }
    lines = [text.slice(0, cut).trim(), text.slice(cut).trim()];
  }
  const fs = Math.min(56, maxW / (cw * Math.max(...lines.map((l) => l.length))));
  const h = lines.length === 1 ? 140 : 90 + fs * 1.15 * lines.length;
  return (
    <g transform={`translate(540,${y}) scale(${0.85 + 0.15 * k})`} opacity={k}>
      <rect x={-400} y={-h / 2} width={800} height={h} rx={36} fill={dark ? "#000" : "#FFE04A"} stroke={dark ? "#FFE04A" : K} strokeWidth={dark ? 8 : 9} />
      {lines.map((l, i) => (
        <text key={i} x={0} y={(i - (lines.length - 1) / 2) * fs * 1.15 + fs * 0.38} textAnchor="middle" fontFamily="Archivo Black" fontSize={fs} fill={dark ? "#FFE04A" : "#E2232E"}>{l}</text>
      ))}
    </g>
  );
};

/** HUD de jogo (Episódio 5): painel de missão no canto superior + dica "Press E" (só 1 s). Dentro da faixa segura (x < 940). */
export const QuestHud: React.FC<{ text: string; lt: number; y: number; hint?: string | null; hintLt?: number }> = ({ text, lt, y, hint, hintLt = 0 }) => {
  const k = eo(lt / 0.2);
  const pulse = 1 + 0.03 * Math.sin(lt * 10);
  const cut = text.indexOf(": ");
  const label = cut > 0 ? text.slice(0, cut) : "QUEST";
  const body = cut > 0 ? text.slice(cut + 2) : text;
  const X = 330, Wd = 610, Ht = 124;      // x < 940 (zona segura); letras de 44 px no corpo, 30 px na etiqueta
  return (
    <g opacity={k} transform={`translate(0,${(1 - k) * -30})`}>
      <g transform={`translate(${X + Wd / 2},${y + Ht / 2}) scale(${pulse}) translate(${-(X + Wd / 2)},${-(y + Ht / 2)})`}>
        <rect x={X} y={y} width={Wd} height={Ht} rx={18} fill="#101A4A" stroke={K} strokeWidth={8} />
        <rect x={X} y={y} width={78} height={Ht} rx={16} fill="#FFD23F" stroke={K} strokeWidth={8} />
        <text x={X + 39} y={y + 84} textAnchor="middle" fontFamily="Archivo Black" fontSize={72} fill={K}>!</text>
        <text x={X + 100} y={y + 42} fontFamily="Archivo Black" fontSize={30} fill="#FFD23F">{label}</text>
        <text x={X + 100} y={y + 98} fontFamily="Archivo Black" fontSize={44} fill="#fff" textLength={Math.min(490, body.length * 27)} lengthAdjust="spacingAndGlyphs">{body}</text>
      </g>
      {hint && hintLt < 1.0 && (
        <g opacity={Math.max(0, 1 - Math.max(0, hintLt - 0.7) / 0.3)}>
          <rect x={X + 150} y={y + Ht + 16} width={310} height={70} rx={35} fill="#fff" stroke={K} strokeWidth={7} />
          <text x={X + 305} y={y + Ht + 64} textAnchor="middle" fontFamily="Archivo Black" fontSize={40} fill={K}>{hint}</text>
        </g>
      )}
    </g>
  );
};

/** Marca do canal em todos os vídeos: logótipo PALITOONS (igual ao da capa), canto superior esquerdo, acima da legenda (y < 110). */
export const BrandMark: React.FC = () => (
  <g transform="translate(70,16) scale(0.9)" opacity={0.95}>
    <rect x={0} y={0} width={390} height={96} rx={48} fill="#fff" stroke={K} strokeWidth={9} />
    <rect x={26} y={20} width={18} height={56} rx={8} fill="#F2C98E" stroke={K} strokeWidth={5} />
    <text x={62} y={68} fontFamily="Archivo Black" fontSize={50} fill={K}>PALITOONS</text>
  </g>
);

/** Ecrã K.O. em grande (0,55 s): o gag do jogo lê-se sem som nem legenda. Zona segura x < 940. */
export const KoFlash: React.FC<{ lt: number }> = ({ lt }) => {
  if (lt < 0 || lt > 0.55) return null;
  const k = eo(lt / 0.12);
  const fade = lt > 0.42 ? 1 - (lt - 0.42) / 0.13 : 1;
  return (
    <g opacity={fade} transform={`translate(470,560) rotate(${-6 + 3 * Math.sin(lt * 40)}) scale(${0.6 + 0.4 * k}) translate(-470,-560)`}>
      <rect x={120} y={400} width={700} height={320} rx={36} fill={Math.floor(lt / 0.08) % 2 ? "#FFE27A" : "#FFB300"} stroke={K} strokeWidth={14} />
      <text x={470} y={600} textAnchor="middle" fontFamily="Archivo Black" fontSize={230} fill="#E2232E" stroke={K} strokeWidth={14} paintOrder="stroke">K.O.!</text>
      <text x={470} y={685} textAnchor="middle" fontFamily="Archivo Black" fontSize={64} fill={K}>PERFECT</text>
    </g>
  );
};
