// Arena Stickville — Campeonato da Bufa Mais Alta. 7 camadas, luz LIGHT_SPOTLIGHT.
// Movimento ambiente: focos a varrer, público a saltar, faixa a ondular, fumo no palco, medidor de volume.
import React from "react";
import { BackWall, Ceiling, Floor, LeftWall, Mote, RD, RH, RightWall, RW, Standee } from "../Set3D";
import { INK, SceneDef, SceneProps } from "./common";

const Curtain: React.FC<{ w: number; h: number; t: number }> = ({ w, h, t }) => (
  <>
    <rect width={w} height={h} fill="#8E1B26" />
    {Array.from({ length: Math.ceil(w / 90) }, (_, i) => (
      <path key={i} d={`M${i * 90 + 45 + 6 * Math.sin(t + i)},0 V${h}`} stroke="#5E0F18" strokeWidth={34} opacity={0.55} />
    ))}
  </>
);

/** Medidor de volume LED (dispositivo de progresso do 3.º acto) */
const Meter: React.FC<{ v: number; t: number }> = ({ v, t }) => {
  const segs = 20;
  const on = Math.round((v / 100) * segs);
  return (
    <g>
      <rect x={0} y={0} width={720} height={330} rx={26} fill="#0E1018" stroke={INK} strokeWidth={10} />
      <text x={360} y={70} textAnchor="middle" fontFamily="Archivo Black" fontSize={46} fill="#FFFFFF">VOLUME</text>
      {Array.from({ length: segs }, (_, i) => {
        const col = i < 12 ? "#43D17A" : i < 17 ? "#FFD23F" : "#FF3B3B";
        return <rect key={i} x={40 + i * 32} y={110} width={24} height={110} rx={5} fill={i < on ? col : "#262A36"} />;
      })}
      <text x={360} y={300} textAnchor="middle" fontFamily="Archivo Black" fontSize={64}
            fill={v < 2 ? "#FF3B3B" : "#FFD23F"} opacity={v < 2 ? 0.6 + 0.4 * Math.abs(Math.sin(t * 8)) : 1}>{`${Math.round(v)} dB`}</text>
    </g>
  );
};

const Crowd: React.FC<{ n: number; t: number; seed: number; col: string }> = ({ n, t, seed, col }) => (
  <>
    {Array.from({ length: n }, (_, i) => {
      const hop = Math.max(0, Math.sin(t * 5 + i * 1.3 + seed)) * 22;
      const phone = (i + seed) % 4 === 0;
      return <g key={i} transform={`translate(${i * 120},${-hop})`}>
        <ellipse cx={60} cy={60} rx={52} ry={50} fill={col} />
        <rect x={20} y={100} width={80} height={140} rx={30} fill={col} />
        {phone && <g><path d="M90,120 L130,10" stroke={col} strokeWidth={22} strokeLinecap="round" />
          <rect x={112} y={-40} width={44} height={70} rx={8} fill="#111" stroke="#FFFFFF" strokeWidth={4} />
          <rect x={118} y={-34} width={32} height={50} fill="#7FD8FF" /></g>}
      </g>;
    })}
  </>
);

const Render = ({ t, setFilter, meter, focusX }: SceneProps) => {
  const sweep = (k: number) => 22 * Math.sin(t * 1.4 + k * 2.1);
  return (
    <>
      {/* L1 — fundo: faixa do campeonato, ecrã com o medidor, troféus */}
      <BackWall filter={setFilter}>
        <rect width={RW} height={RH} fill="#2A1640" />
        {Array.from({ length: 16 }, (_, i) => <circle key={i} cx={(i * 131) % RW} cy={120 + ((i * 77) % 300)} r={10} fill="#FFD23F" opacity={0.4 + 0.6 * Math.abs(Math.sin(t * 4 + i))} />)}
        <g transform={`translate(240,${300 + 6 * Math.sin(t * 2)})`}>
          <path d={`M0,0 Q640,${30 * Math.sin(t * 2.4)} 1280,0 V200 Q640,${170 + 30 * Math.sin(t * 2.4 + 1)} 0,200 Z`} fill="#FFD23F" stroke={INK} strokeWidth={10} />
          <text x={640} y={92} textAnchor="middle" fontFamily="Archivo Black" fontSize={64} fill="#8E1B26">LOUDEST FART</text>
          <text x={640} y={168} textAnchor="middle" fontFamily="Archivo Black" fontSize={56} fill="#2A1640">CHAMPIONSHIP 2026</text>
        </g>
        <g transform="translate(520,620)"><Meter v={meter ?? 0} t={t} /></g>
        {[[330, 760], [1350, 760]].map(([x, y], i) => <g key={i} transform={`translate(${x},${y})`}>
          <path d="M-60,-120 h120 q0,90 -60,110 q-60,-20 -60,-110z" fill="#FFD23F" stroke={INK} strokeWidth={7} />
          <rect x={-30} y={-10} width={60} height={60} fill="#C9A227" stroke={INK} strokeWidth={6} />
          <rect x={-60} y={50} width={120} height={36} rx={6} fill="#5B3A24" stroke={INK} strokeWidth={6} /></g>)}
      </BackWall>
      <Ceiling filter={setFilter}>
        <rect width={RW} height={RD} fill="#140A22" />
        {Array.from({ length: 6 }, (_, i) => <rect key={i} x={0} y={200 + i * 280} width={RW} height={44} fill="#4A4F5A" stroke={INK} strokeWidth={6} />)}
      </Ceiling>
      {/* L2 — cortinas de palco nas laterais */}
      <LeftWall filter={setFilter}><Curtain w={RD} h={RH} t={t} /></LeftWall>
      <RightWall filter={setFilter}><Curtain w={RD} h={RH} t={t + 1} /></RightWall>
      {/* L4 — chão do palco com estrela */}
      <Floor filter={setFilter}>
        <rect width={RW} height={RD} fill="#5B3A24" />
        {Array.from({ length: 30 }, (_, i) => <path key={i} d={`M0,${i * 70} H${RW}`} stroke="#00000035" strokeWidth={4} />)}
        <g transform={`translate(${RW / 2 + 20},${1150})`}>
          <polygon points={Array.from({ length: 10 }, (_, i) => {
            const r = i % 2 ? 70 : 170, a = (i * Math.PI) / 5 - Math.PI / 2;
            return `${(r * Math.cos(a)).toFixed(0)},${(r * Math.sin(a) * 0.9).toFixed(0)}`; }).join(" ")}
            fill="#FFD23F" stroke={INK} strokeWidth={8} opacity={0.85} />
        </g>
        <rect x={0} y={RD - 520} width={RW} height={40} fill="#FFD23F" opacity={0.6} />
      </Floor>
      {/* L3 — meio: colunas de colunas de som + mesa do júri (StickBot) */}
      {[-120, 1200].map((x) => <Standee key={x} x={x} z={-500} w={260} h={720} filter={setFilter}>
        <rect x={0} y={0} width={260} height={720} rx={20} fill="#1C1F26" stroke={INK} strokeWidth={9} />
        {[140, 400, 600].map((y, i) => <g key={y}><circle cx={130} cy={y} r={i === 1 ? 100 : 60} fill="#2E323A" stroke={INK} strokeWidth={7} />
          <circle cx={130} cy={y} r={(i === 1 ? 40 : 24) + 4 * Math.sin(t * 18)} fill="#0E1018" /></g>)}
      </Standee>)}
      <Standee x={850} z={-90} w={340} h={260} filter={setFilter}>
        <rect x={0} y={60} width={340} height={200} rx={14} fill="#3B6BD9" stroke={INK} strokeWidth={8} />
        <text x={170} y={175} textAnchor="middle" fontFamily="Archivo Black" fontSize={52} fill="#FFFFFF">JUDGE</text>
      </Standee>
      {/* fumo no palco (atmosfera baixa) */}
      <Standee x={540} z={-200} w={1900} h={300} opacity={0.35}>
        {Array.from({ length: 9 }, (_, i) => <ellipse key={i} cx={(i * 230 + t * 60) % 1900} cy={220} rx={260} ry={80} fill="#E9E2FF" />)}
      </Standee>
      {/* L6 — primeiro plano: público (silhuetas) na borda de baixo */}
      <Standee x={540} z={650} w={2100} h={240} filter="brightness(0.55)">
        <Crowd n={18} t={t} seed={0} col="#120A1E" />
      </Standee>
      {/* L7 — atmosfera: 3 focos a varrer + foco principal na personagem */}
      {[0, 1, 2].map((k) => (
        <Standee key={k} x={180 + k * 360} z={-300} w={600} h={1700} opacity={0.16}>
          <g transform={`rotate(${sweep(k)} 300 0)`}><polygon points="270,0 330,0 600,1700 0,1700" fill={["#FF7EB6", "#7FD8FF", "#FFD23F"][k]} /></g>
        </Standee>
      ))}
      <Standee x={focusX} z={-10} w={700} h={1588} opacity={0.22}>
        <polygon points="300,0 400,0 700,1588 0,1588" fill="#FFF6D8" />
      </Standee>
      {Array.from({ length: 14 }, (_, i) => (
        <Mote key={i} x={(i * 97 + t * 30) % 1200} y={300 + ((i * 131 + t * 40) % 1100)} z={-400 + (i % 5) * 120} size={14}>
          <circle cx={7} cy={7} r={4} fill="#FFFFFF" opacity={0.6} />
        </Mote>
      ))}
    </>
  );
};

export const campeonato: SceneDef = {
  id: "campeonato", name: "Arena Stickville — palco", district: "Arena", defaultLight: "LIGHT_SPOTLIGHT",
  layers: ["L1 faixa do campeonato, ecrã com medidor, troféus + teto com estruturas", "L2 cortinas", "L3 colunas de som, mesa do júri, fumo",
           "L4 palco de madeira com estrela + sombras", "L5 personagens", "L6 público em silhueta com telemóveis", "L7 focos a varrer + foco principal + partículas"],
  ambient: ["focos a varrer", "público a saltar", "faixa a ondular", "fumo a deslizar", "colunas a vibrar", "luzes a piscar"],
  render: Render,
};
