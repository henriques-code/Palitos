// Casa do Avô — sala (Stickville / Bairro). 7 camadas, luz LIGHT_SUNSET.
// Elemento recorrente: a TV de tubo com antena que o Avô ajusta sempre. Movimento ambiente: raio de sol com pó,
// pêndulo do cuco, antena a ajustar-se, ecrã da TV a mudar com os beats (fx: tv_gameover, tv_ko).
// Dois ids (casa_avo e casa_avo_b) usam o mesmo desenho; só muda quem está à frente da TV (o "!" segue-o).
import React from "react";
import { boxesOf } from "../camera";
import { BackWall, Ceiling, Floor, FloorBleed, FloorDecal, LeftWall, Mote, RD, RH, RightWall, RW, Standee } from "../Set3D";
import { PushDoor, INK, Parquet, SceneDef, SceneProps, dustMotes, sinceFx } from "./common";

const TV_X = 430;      // a TV fica sempre aqui; o sofá fica em SOFA_X
const SOFA_X = 730;

/** Ecrã da TV: jogo a correr, GAME OVER, menu ou K.O., conforme os beats */
type TvMode = "game" | "gameover" | "menu" | "ko" | "buffer" | "off";
const TvScreen: React.FC<{ t: number; mode: TvMode; since: number }> = ({ t, mode, since }) => {
  const blink = Math.sin(t * 14) > 0;
  return (
    <g>
      <rect x={0} y={0} width={312} height={240} fill="#0B1020" />
      {mode === "game" && (
        <>
          <rect width={312} height={240} fill="#6EC8FF" />
          <circle cx={250} cy={52} r={26} fill="#FFE27A" />
          <rect y={178} width={312} height={62} fill="#4CAF50" />
          <rect y={200} width={312} height={40} fill="#8B5A3C" />
          {[0, 1, 2].map((i) => <rect key={i} x={((i * 150 - t * 90) % 450 + 450) % 450 - 60} y={150} width={44} height={44} fill="#B5651D" stroke={INK} strokeWidth={4} />)}
          {/* herói a correr (pixel) */}
          <g transform={`translate(70,${126 + 6 * Math.abs(Math.sin(t * 9))})`}>
            <rect width={26} height={26} fill="#E2402F" stroke={INK} strokeWidth={3} />
            <rect x={5} y={7} width={6} height={6} fill="#fff" />
            <rect x={-4} y={26} width={10} height={14} fill={INK} transform={`rotate(${Math.sin(t * 18) * 25} 0 26)`} />
            <rect x={16} y={26} width={10} height={14} fill={INK} transform={`rotate(${-Math.sin(t * 18) * 25} 20 26)`} />
          </g>
          <rect x={8} y={8} width={120} height={14} fill="#1B1B1B" /><rect x={10} y={10} width={116} height={10} fill="#43D17A" />
          <text x={304} y={24} textAnchor="end" fontFamily="Archivo Black" fontSize={18} fill="#fff" stroke={INK} strokeWidth={4} paintOrder="stroke">BOSS LV 99</text>
          {/* o chefe do jogo (só um olho) */}
          <g transform={`translate(${210 + 6 * Math.sin(t * 3)},120)`}><circle r={30} fill="#7A1820" stroke={INK} strokeWidth={4} /><circle cx={-6} cy={-4} r={9} fill="#fff" /><circle cx={-4} cy={-3} r={4} fill={INK} /></g>
        </>
      )}
      {mode === "gameover" && (
        <>
          <rect width={312} height={240} fill="#14060A" />
          <text x={156} y={118} textAnchor="middle" fontFamily="Archivo Black" fontSize={46} fill={blink ? "#FF3B3B" : "#B01E1E"}>GAME</text>
          <text x={156} y={168} textAnchor="middle" fontFamily="Archivo Black" fontSize={46} fill={blink ? "#FF3B3B" : "#B01E1E"}>OVER</text>
        </>
      )}
      {mode === "menu" && (
        <>
          <rect width={312} height={240} fill="#101A4A" />
          <text x={156} y={96} textAnchor="middle" fontFamily="Archivo Black" fontSize={34} fill="#FFD23F">PLAYER 1</text>
          <text x={156} y={150} textAnchor="middle" fontFamily="Archivo Black" fontSize={26} fill="#fff" opacity={blink ? 1 : 0.25}>PRESS START</text>
        </>
      )}
      {mode === "ko" && (
        <>
          <rect width={312} height={240} fill={since % 0.2 < 0.1 ? "#FFE27A" : "#FFB300"} />
          <text x={156} y={112} textAnchor="middle" fontFamily="Archivo Black" fontSize={76} fill="#E2232E" stroke={INK} strokeWidth={6} paintOrder="stroke">K.O.!</text>
          <text x={156} y={170} textAnchor="middle" fontFamily="Archivo Black" fontSize={28} fill={INK}>PERFECT</text>
        </>
      )}
      {mode === "buffer" && (
        <>
          <rect width={312} height={240} fill="#1B2240" />
          {Array.from({ length: 8 }, (_, i) => { const a = (i / 8) * Math.PI * 2 + t * 6; return <circle key={i} cx={156 + 44 * Math.cos(a)} cy={104 + 44 * Math.sin(a)} r={9} fill="#fff" opacity={0.25 + 0.75 * (i / 8)} />; })}
          <text x={156} y={200} textAnchor="middle" fontFamily="Archivo Black" fontSize={24} fill="#fff">BUFFERING...</text>
        </>
      )}
      {mode === "off" && <rect width={312} height={240} fill="#050505" />}
      {/* linhas de varrimento + brilho do tubo */}
      {Array.from({ length: 30 }, (_, i) => <rect key={i} y={i * 8} width={312} height={2} fill="#000" opacity={0.12} />)}
      <rect width={312} height={240} fill="#fff" opacity={0.05 + 0.03 * Math.sin(t * 40)} />
    </g>
  );
};

const makeRender = (sceneId: string) => ({ t, frame, ep, setFilter, beats }: SceneProps) => {
  // a quem pertence o "!" (quem está à frente da TV neste cenário)
  const blocker = sceneId === "casa_avo" ? "grandpa" : "lagzilla";
  const row = ep.frames[Math.min(frame, ep.frames.length - 1)] ?? [];
  const bx = boxesOf(row, ep.scale, ep.footY).find((b) => b.c === blocker);
  const bob = 10 * Math.sin(t * 6);
  const pulse = 1 + 0.06 * Math.sin(t * 9);

  const goSince = sinceFx(beats, t, "tv_gameover");
  const koSince = sinceFx(beats, t, "tv_ko");
  // Episódio 9: tv_buffer / tv_off / tv_ok (o beat mais recente com um destes manda)
  const tvB = beats.filter((b) => t >= b.t0 && b.fx.some((f) => ["tv_buffer", "tv_off", "tv_ok"].includes(f))).pop();
  const tvF = tvB ? tvB.fx.find((f) => ["tv_buffer", "tv_off", "tv_ok"].includes(f)) : undefined;
  const mode: TvMode = tvF === "tv_buffer" ? "buffer" : tvF === "tv_off" ? "off" : tvF === "tv_ok" ? "game" :
    sceneId === "casa_avo" ? (goSince !== null ? "gameover" : "game") : (koSince !== null ? "ko" : "menu");
  const since = koSince ?? goSince ?? 0;

  const antA = 7 * Math.sin(t * 1.9) + 4 * Math.sin(t * 7.3);
  const pend = 16 * Math.sin(t * 4.2);
  const hue = mode === "ko" ? "#FFE27A" : mode === "gameover" ? "#FF5A5A" : "#9FD8FF";

  return (
    <>
      {/* L1 — parede do fundo: papel de parede às riscas, janela ao pôr do sol, relógio de cuco, fotografias, prateleira com troféu */}
      <BackWall filter={setFilter}>
        <rect width={RW} height={RH} fill="#F2D9A8" />
        {Array.from({ length: 24 }, (_, i) => <rect key={i} x={i * 80} y={0} width={40} height={RH} fill="#EBCB92" />)}
        <rect y={1260} width={RW} height={RH - 1260} fill="#9A6A44" stroke={INK} strokeWidth={8} />
        {Array.from({ length: 8 }, (_, i) => <rect key={i} x={30 + i * 220} y={1320} width={180} height={420} rx={14} fill="#B07A4F" stroke={INK} strokeWidth={6} />)}
        {/* janela (pôr do sol) */}
        <rect x={1180} y={360} width={380} height={560} rx={16} fill="#FF9A4D" stroke={INK} strokeWidth={10} />
        <rect x={1196} y={376} width={348} height={528} fill="#FFC27A" />
        <circle cx={1400} cy={720} r={96} fill="#FFE9A8" /><rect x={1196} y={760} width={348} height={144} fill="#E0763F" />
        <path d="M1370,376 V904 M1196,640 H1544" stroke={INK} strokeWidth={10} />
        <path d="M1130,330 Q1180,520 1160,930 L1230,930 Q1250,520 1230,330 Z" fill="#B3242E" stroke={INK} strokeWidth={7} />
        <path d="M1610,330 Q1560,520 1580,930 L1510,930 Q1490,520 1510,330 Z" fill="#B3242E" stroke={INK} strokeWidth={7} />
        {/* relógio de cuco */}
        <g transform="translate(760,250)">
          <path d="M0,70 L90,0 L180,70 V260 H0 Z" fill="#7A4B2A" stroke={INK} strokeWidth={8} strokeLinejoin="round" />
          <circle cx={90} cy={160} r={52} fill="#FFF7DA" stroke={INK} strokeWidth={6} /><path d="M90,160 V122 M90,160 L116,172" stroke={INK} strokeWidth={6} />
          <g transform={`rotate(${pend} 90 270)`}><path d="M90,262 V380" stroke={INK} strokeWidth={6} /><circle cx={90} cy={392} r={22} fill="#FFD23F" stroke={INK} strokeWidth={6} /></g>
        </g>
        {/* fotografias */}
        {[0, 1, 2].map((i) => (
          <g key={i} transform={`translate(${130 + i * 190},${420 + (i % 2) * 40})`}>
            <rect width={160} height={200} rx={8} fill="#E8D9C0" stroke={INK} strokeWidth={8} />
            <circle cx={80} cy={80} r={26} fill="none" stroke={INK} strokeWidth={6} /><path d="M80,106 V150 M80,120 L50,142 M80,120 L110,142 M80,150 L60,184 M80,150 L100,184" stroke={INK} strokeWidth={6} fill="none" />
          </g>
        ))}
        {/* prateleira com o troféu "#1 AVÔ" */}
        <g transform="translate(300,860)">
          <rect x={0} y={90} width={420} height={22} rx={6} fill="#7A4B2A" stroke={INK} strokeWidth={7} />
          <path d="M60,90 V50 M360,90 V50" stroke={INK} strokeWidth={6} />
          <g transform="translate(160,-30)"><path d="M0,30 Q0,110 50,110 Q100,110 100,30 Z" fill="#FFD23F" stroke={INK} strokeWidth={6} /><rect x={36} y={110} width={28} height={30} fill="#FFD23F" stroke={INK} strokeWidth={5} />
            <rect x={14} y={140} width={72} height={20} fill="#7A4B2A" stroke={INK} strokeWidth={5} /><text x={50} y={78} textAnchor="middle" fontFamily="Archivo Black" fontSize={26} fill={INK}>#1</text></g>
        </g>
      </BackWall>
      <Ceiling filter={setFilter}>
        <rect width={RW} height={RD} fill="#F7E8C8" />
        {Array.from({ length: 8 }, (_, i) => <rect key={i} x={0} y={i * 260} width={RW} height={10} fill="#E3CFA2" />)}
      </Ceiling>
      {/* L2 — paredes laterais */}
      <LeftWall filter={setFilter}>
        <rect width={RD} height={RH} fill="#EBCB92" />
        {Array.from({ length: 12 }, (_, i) => <rect key={i} x={i * 160} y={0} width={80} height={RH} fill="#F2D9A8" />)}
        <rect y={1260} width={RD} height={RH - 1260} fill="#9A6A44" stroke={INK} strokeWidth={8} />
        <rect x={500} y={460} width={340} height={440} rx={14} fill="#6EA8D9" stroke={INK} strokeWidth={10} /><circle cx={670} cy={640} r={70} fill="#FFE9A8" />
      </LeftWall>
      <RightWall filter={setFilter}>
        <rect width={RD} height={RH} fill="#EBCB92" />
        {Array.from({ length: 12 }, (_, i) => <rect key={i} x={i * 160} y={0} width={80} height={RH} fill="#F2D9A8" />)}
        <rect y={1260} width={RD} height={RH - 1260} fill="#9A6A44" stroke={INK} strokeWidth={8} />
      </RightWall>
      {/* L4 — chão de madeira + tapete (sombras de contacto vêm das personagens) */}
      <FloorBleed color="#B67B47" />
      <Floor filter={setFilter}>
        <Parquet w={RW} h={RD} a="#C48A55" b="#B67B47" plank={90} />
      </Floor>
      <FloorDecal x={600} z={-30} w={1080} d={520} filter={setFilter}>
        <rect width={1080} height={520} rx={36} fill="#A82B33" stroke={INK} strokeWidth={10} />
        <rect x={40} y={40} width={1000} height={440} rx={26} fill="none" stroke="#F2D9A8" strokeWidth={10} />
        <rect x={90} y={90} width={900} height={340} rx={18} fill="#C93B44" />
        {Array.from({ length: 8 }, (_, i) => <path key={i} d={`M${130 + i * 100},110 l50,150 l-50,150 l-50,-150 z`} fill="#F2D9A8" opacity={0.7} />)}
      </FloorDecal>
      {/* L3 — meio: TV de tubo com antena, em cima do móvel, e o sofá */}
      <Standee x={TV_X} z={-120} w={460} h={640} filter={setFilter}>
        {/* móvel */}
        <rect x={20} y={420} width={420} height={220} rx={14} fill="#7A4B2A" stroke={INK} strokeWidth={8} />
        <rect x={44} y={450} width={176} height={150} rx={10} fill="#8A5A3A" stroke={INK} strokeWidth={5} />
        <rect x={240} y={450} width={176} height={150} rx={10} fill="#8A5A3A" stroke={INK} strokeWidth={5} />
        <circle cx={132} cy={525} r={9} fill="#FFD23F" stroke={INK} strokeWidth={3} /><circle cx={328} cy={525} r={9} fill="#FFD23F" stroke={INK} strokeWidth={3} />
        {/* consola (elemento extra para os jogadores) */}
        <rect x={290} y={392} width={120} height={32} rx={8} fill="#3A3F52" stroke={INK} strokeWidth={5} /><circle cx={310} cy={408} r={6} fill="#43D17A" opacity={0.6 + 0.4 * Math.sin(t * 5)} />
        {/* TV */}
        <rect x={40} y={110} width={380} height={310} rx={34} fill="#5A5F6E" stroke={INK} strokeWidth={10} />
        <rect x={64} y={134} width={312} height={240} rx={20} fill="#0B1020" stroke={INK} strokeWidth={6} />
        <g transform="translate(64,134)"><TvScreen t={t} mode={mode} since={since} /></g>
        <circle cx={398} cy={170} r={10} fill="#D0D4DE" stroke={INK} strokeWidth={4} /><circle cx={398} cy={210} r={10} fill="#D0D4DE" stroke={INK} strokeWidth={4} />
        {/* antena (o Avô ajusta-a sempre) */}
        <g transform={`rotate(${antA} 230 110)`}>
          <path d="M230,110 L130,16" stroke={INK} strokeWidth={8} /><circle cx={130} cy={16} r={9} fill="#C7CBD6" stroke={INK} strokeWidth={4} />
        </g>
        <g transform={`rotate(${-antA * 0.8} 230 110)`}>
          <path d="M230,110 L336,26" stroke={INK} strokeWidth={8} /><circle cx={336} cy={26} r={9} fill="#C7CBD6" stroke={INK} strokeWidth={4} />
        </g>
        {/* luz do ecrã no móvel */}
        <ellipse cx={230} cy={470} rx={230} ry={60} fill={hue} opacity={0.12} />
      </Standee>
      <Standee x={SOFA_X} z={-70} w={500} h={360} filter={setFilter}>
        <rect x={30} y={10} width={440} height={230} rx={60} fill="#2E7D6B" stroke={INK} strokeWidth={8} />
        <rect x={60} y={36} width={380} height={170} rx={40} fill="#3A9680" />
        <rect x={0} y={150} width={90} height={190} rx={34} fill="#276B5B" stroke={INK} strokeWidth={8} />
        <rect x={410} y={150} width={90} height={190} rx={34} fill="#276B5B" stroke={INK} strokeWidth={8} />
        <rect x={60} y={200} width={380} height={110} rx={30} fill="#2E7D6B" stroke={INK} strokeWidth={8} />
        <rect x={90} y={310} width={30} height={40} fill="#3A2412" stroke={INK} strokeWidth={5} /><rect x={380} y={310} width={30} height={40} fill="#3A2412" stroke={INK} strokeWidth={5} />
        <rect x={290} y={60} width={110} height={100} rx={20} fill="#FFD23F" stroke={INK} strokeWidth={6} transform="rotate(8 345 110)" />
      </Standee>
      {/* L6 — primeiro plano: planta e candeeiro de pé (saem nos planos fechados) */}
      <Standee x={-40} z={420} w={300} h={600} filter={setFilter}>
        <path d="M70,430 L90,600 H210 L230,430 Z" fill="#B5651D" stroke={INK} strokeWidth={8} />
        {[-50, -20, 0, 22, 52].map((a, i) => <path key={i} d={`M150,430 Q${150 + a * 3},${260 - Math.abs(a) * 2} ${150 + a * 4},${130 + Math.abs(a)}`} stroke="#2F8F4A" strokeWidth={46} strokeLinecap="round" fill="none" />)}
      </Standee>
      <Standee x={1130} z={420} w={240} h={760} filter={setFilter}>
        <path d="M120,200 V740" stroke={INK} strokeWidth={14} /><rect x={60} y={730} width={120} height={22} rx={10} fill="#7A4B2A" stroke={INK} strokeWidth={6} />
        <path d="M50,200 L190,200 L160,60 L80,60 Z" fill="#FFE9A8" stroke={INK} strokeWidth={8} strokeLinejoin="round" />
        <ellipse cx={120} cy={210} rx={120} ry={30} fill="#FFE9A8" opacity={0.25} />
      </Standee>
      {/* L7 — atmosfera: raio de sol da janela, luz da TV e pó a flutuar */}
      <PushDoor x={600} z={-200} t={t} beats={beats} filter={setFilter} leaf="#9B6A3C" trim="#5A3A22" />
      <Standee x={1000} z={-300} w={1300} h={1500} y={1500} opacity={0.14}>
        <polygon points="1000,0 1200,0 300,1500 -200,1500" fill="#FFE9A8" />
      </Standee>
      <Standee x={TV_X} z={-10} w={700} h={500} y={1560} opacity={0.10 + 0.04 * Math.sin(t * 30)}>
        <ellipse cx={350} cy={250} rx={340} ry={240} fill={hue} />
      </Standee>
      {dustMotes("casa", 22, t, 300, 1200, 400, 1300, -500, -100).map((m, i) => (
        <Mote key={i} x={m.x} y={m.y} z={m.z} size={m.s * 2}><circle cx={m.s} cy={m.s} r={m.s / 2} fill="#FFF3C4" opacity={0.75} /></Mote>
      ))}
      {/* "!" amarelo de missão por cima de quem bloqueia a TV */}
      {bx && ep.beats.some((b) => b.fx.includes("quest_hud")) && (
        <Mote x={(bx.x0 + bx.x1) / 2} y={bx.y0 - 120 + bob} z={30} size={170}>
          <g transform={`translate(85,85) scale(${pulse}) translate(-85,-85)`}>
            <circle cx={85} cy={85} r={62} fill="#FFD23F" stroke={INK} strokeWidth={9} />
            <rect x={76} y={40} width={18} height={54} rx={9} fill={INK} /><circle cx={85} cy={116} r={11} fill={INK} />
          </g>
        </Mote>
      )}
    </>
  );
};

const base = {
  name: "Casa do Avô — sala", district: "Bairro", defaultLight: "LIGHT_SUNSET",
  layers: ["L1 parede com papel às riscas, janela ao pôr do sol, relógio de cuco, fotografias, troféu", "L2 paredes laterais com rodapé e janela", "L3 TV de tubo com antena + móvel e sofá",
           "L4 soalho de madeira + tapete", "L5 personagens", "L6 planta e candeeiro de pé", "L7 raio de sol, luz da TV, pó"],
  ambient: ["raio de sol com pó", "pêndulo do cuco", "antena a ajustar-se", "ecrã da TV"],
};

export const casa_avo: SceneDef = { id: "casa_avo", ...base, render: makeRender("casa_avo") };
/** Mesma sala; troca de papéis (Lagzilla à frente da TV, Avô no sofá): o final em loop */
export const casa_avo_b: SceneDef = { id: "casa_avo_b", ...base, render: makeRender("casa_avo_b") };
