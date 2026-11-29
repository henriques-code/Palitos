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
export const Cta: React.FC<{ text: string; lt: number; y?: number }> = ({ text, lt, y = 1380 }) => {
  const k = eo(lt / 0.2);
  const maxW = 780, cw = 0.72;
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
      <rect x={-430} y={-h / 2} width={860} height={h} rx={36} fill="#FFE04A" stroke={K} strokeWidth={9} />
      {lines.map((l, i) => (
        <text key={i} x={0} y={(i - (lines.length - 1) / 2) * fs * 1.15 + fs * 0.38} textAnchor="middle" fontFamily="Archivo Black" fontSize={fs} fill="#E2232E">{l}</text>
      ))}
    </g>
  );
};
