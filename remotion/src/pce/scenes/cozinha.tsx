// Cozinha da casa do Matchy (Stickville / Bairro) — 7 camadas, luz LIGHT_COMEDY. Episódio 6 (Matchy can't hide from smoke detectors).
// Cor dominante: laranja quente. Elemento recorrente: o detetor de fumo com LED (e os muitos que o Avô já instalou — easter egg).
// Movimento ambiente: fumo da torradeira, LED a piscar, ponteiro do relógio, candeeiro a balançar, raio de luz com pó.
// Eventos (fx dos beats): "toast_pop" (a torrada salta, mais fumo), "alarm" (LED rápido + ondas vermelhas no detetor).
import React from "react";
import { random } from "remotion";
import { BackWall, Ceiling, Floor, FloorBleed, FloorDecal, LeftWall, Mote, RD, RH, RightWall, RW, Standee } from "../Set3D";
import { HangingLamp, INK, SceneDef, SceneProps, Tiles, dustMotes, sinceFx } from "./common";

const TOASTER_X = 640;           // x da torradeira (em cima da mesa)
const DET = { x: 1000, y: 760, z: -1100 };   // detetor principal: na parede do azulejo, à direita da torradeira (sempre no enquadramento, longe do logótipo)

/** Detetor de fumo (redondo, visto de frente/baixo) */
const Detector: React.FC<{ led: boolean; s?: number }> = ({ led, s = 1 }) => (
  <g transform={`scale(${s})`}>
    <circle cx={60} cy={60} r={56} fill="#F4F1E8" stroke={INK} strokeWidth={8} />
    <circle cx={60} cy={60} r={34} fill="none" stroke="#C9C3B2" strokeWidth={5} />
    {Array.from({ length: 8 }, (_, i) => <rect key={i} x={57} y={30} width={6} height={14} rx={3} fill="#C9C3B2" transform={`rotate(${i * 45} 60 60)`} />)}
    <circle cx={60} cy={60} r={11} fill={led ? "#FF2B2B" : "#7A1E1E"} stroke={INK} strokeWidth={4} />
    {led && <circle cx={60} cy={60} r={24} fill="#FF2B2B" opacity={0.35} />}
  </g>
);

const Render = ({ t, setFilter, beats }: SceneProps) => {
  const alarm = sinceFx(beats, t, "alarm");
  const pop = sinceFx(beats, t, "toast_pop");
  const ledOn = alarm !== null ? Math.sin(t * 28) > 0 : Math.sin(t * 2.2) > 0.85;
  const sec = (t * 36) % 360;
  // a torrada salta: arco de 0,6 s e volta a cair na torradeira
  const pt = pop !== null ? Math.min(pop, 0.6) : 0.6;
  const toastY = pop !== null ? -260 * Math.sin((Math.PI * pt) / 0.6) : 0;
  const toastR = pop !== null && pop < 0.6 ? pop * 600 : 0;
  const smokeK = pop !== null ? 1.6 : 1;

  return (
    <>
      {/* L1 — parede do fundo: armários altos, janela com a rua ao entardecer, azulejo, relógio, cartaz TOAST CLUB, detetor de parede */}
      <BackWall filter={setFilter}>
        <rect width={RW} height={RH} fill="#FFD9A0" />
        {/* azulejo de cozinha atrás da bancada */}
        <g transform="translate(0,900)"><Tiles w={RW} h={360} a="#FFF4E0" b="#F7B267" s={60} /></g>
        <path d={`M0,900 H${RW}`} stroke={INK} strokeWidth={8} />
        {/* bancada e armários de baixo */}
        <rect y={1240} width={RW} height={36} fill="#E8E2D4" stroke={INK} strokeWidth={8} />
        <rect y={1276} width={RW} height={RH - 1276} fill="#E07A3A" stroke={INK} strokeWidth={8} />
        {Array.from({ length: 8 }, (_, i) => (
          <g key={i}><rect x={30 + i * 220} y={1310} width={190} height={480} rx={12} fill="#EA8C4C" stroke={INK} strokeWidth={6} />
            <rect x={110 + i * 220} y={1340} width={30} height={10} rx={5} fill={INK} /></g>
        ))}
        {/* armários de cima (esquerda) com frascos na prateleira aberta */}
        {[0, 1, 2].map((i) => (
          <g key={i}><rect x={60 + i * 190} y={260} width={170} height={420} rx={12} fill="#EA8C4C" stroke={INK} strokeWidth={8} />
            <circle cx={145 + i * 190} cy={640} r={9} fill={INK} /></g>
        ))}
        {/* janela: rua de Stickville ao entardecer */}
        <g transform="translate(720,280)">
          <rect width={400} height={500} rx={16} fill="#FFF4E0" stroke={INK} strokeWidth={10} />
          <rect x={18} y={18} width={364} height={464} fill="#FFB36B" />
          <rect x={18} y={250} width={364} height={232} fill="#FF8F5A" />
          <circle cx={290} cy={250} r={60} fill="#FFE27A" />
          {[0, 1, 2, 3].map((i) => <rect key={i} x={30 + i * 90} y={330 - (i % 2) * 60} width={70} height={150 + (i % 2) * 60} fill="#B5513A" stroke={INK} strokeWidth={5} />)}
          {[0, 1, 2, 3].map((i) => <rect key={i} x={46 + i * 90} y={350 - (i % 2) * 60} width={16} height={16} fill="#FFE27A" />)}
          <path d="M200,18 V482 M18,250 H382" stroke={INK} strokeWidth={10} />
          {/* cortinas aos quadrados */}
          <path d="M-30,-20 Q20,250 -10,520 H60 Q90,250 60,-20 Z" fill="#E2402F" stroke={INK} strokeWidth={7} />
          <path d="M430,-20 Q380,250 410,520 H340 Q310,250 340,-20 Z" fill="#E2402F" stroke={INK} strokeWidth={7} />
          <rect x={-40} y={-40} width={480} height={30} rx={10} fill="#8A5A3C" stroke={INK} strokeWidth={6} />
        </g>
        {/* relógio de parede */}
        <g transform="translate(1290,300)">
          <circle r={80} fill="#FFFDF5" stroke={INK} strokeWidth={9} />
          {Array.from({ length: 12 }, (_, i) => <path key={i} d="M0,-64 v12" stroke={INK} strokeWidth={5} transform={`rotate(${i * 30})`} />)}
          <path d="M0,0 V-44" stroke={INK} strokeWidth={8} strokeLinecap="round" transform="rotate(120)" />
          <path d="M0,0 V-58" stroke="#E2232E" strokeWidth={4} strokeLinecap="round" transform={`rotate(${sec})`} />
        </g>
        {/* cartaz TOAST CLUB */}
        <g transform="translate(1210,450) rotate(3)">
          <rect width={300} height={360} rx={10} fill="#FFF4E0" stroke={INK} strokeWidth={8} />
          <text x={150} y={70} textAnchor="middle" fontFamily="Archivo Black" fontSize={46} fill="#E2402F">TOAST</text>
          <text x={150} y={120} textAnchor="middle" fontFamily="Archivo Black" fontSize={46} fill="#E2402F">CLUB</text>
          <rect x={95} y={150} width={110} height={110} rx={26} fill="#E6A75A" stroke={INK} strokeWidth={7} />
          <rect x={112} y={168} width={76} height={74} rx={16} fill="#F7D39A" />
          <text x={150} y={318} textAnchor="middle" fontFamily="Archivo Black" fontSize={26} fill={INK}>MEMBERS: 0</text>
        </g>
        {/* detetor de parede (o primeiro de muitos) */}
        <g transform="translate(560,120)"><Detector led={ledOn} s={0.9} /></g>
        {/* fio + tomada da torradeira */}
        <rect x={980} y={1040} width={60} height={80} rx={10} fill="#F4F1E8" stroke={INK} strokeWidth={6} />
      </BackWall>
      <Ceiling filter={setFilter}>
        <rect width={RW} height={RD} fill="#FFE6BF" />
        {Array.from({ length: 8 }, (_, i) => <rect key={i} x={0} y={i * 250} width={RW} height={10} fill="#F2C98F" />)}
        {/* easter egg: o Avô já instalou detetores por todo o teto */}
        {[[300, 400], [900, 300], [1400, 520], [600, 900], [1200, 1100], [250, 1300]].map(([u, v], i) => (
          <g key={i} transform={`translate(${u},${v})`}><Detector led={ledOn} s={0.8} /></g>
        ))}
      </Ceiling>
      {/* L2 — paredes laterais */}
      <LeftWall filter={setFilter}>
        <rect width={RD} height={RH} fill="#FFCB85" />
        <g transform="translate(0,900)"><Tiles w={RD} h={360} a="#FFF4E0" b="#F7B267" s={60} /></g>
        <rect y={1240} width={RD} height={36} fill="#E8E2D4" stroke={INK} strokeWidth={8} />
        <rect y={1276} width={RD} height={RH - 1276} fill="#E07A3A" stroke={INK} strokeWidth={8} />
        {/* prateleira com frascos e calendário FIRE SAFETY MONTH */}
        <rect x={300} y={560} width={620} height={24} rx={6} fill="#8A5A3C" stroke={INK} strokeWidth={7} />
        {["#7FA03A", "#E2402F", "#FFD23F", "#4FA3D9"].map((c, i) => (
          <g key={i} transform={`translate(${330 + i * 145},420)`}><rect width={100} height={140} rx={18} fill={c} stroke={INK} strokeWidth={6} />
            <rect x={-6} y={-16} width={112} height={26} rx={6} fill="#8A5A3C" stroke={INK} strokeWidth={5} /></g>
        ))}
        <g transform="translate(1100,380)">
          <rect width={300} height={380} rx={8} fill="#FFF4E0" stroke={INK} strokeWidth={8} />
          <rect width={300} height={90} fill="#E2402F" stroke={INK} strokeWidth={8} />
          <text x={150} y={58} textAnchor="middle" fontFamily="Archivo Black" fontSize={30} fill="#FFF4E0">FIRE SAFETY</text>
          {Array.from({ length: 20 }, (_, i) => <rect key={i} x={20 + (i % 5) * 54} y={110 + Math.floor(i / 5) * 62} width={44} height={50} fill={i === 13 ? "#FFD23F" : "none"} stroke="#00000040" strokeWidth={3} />)}
        </g>
      </LeftWall>
      <RightWall filter={setFilter}>
        <rect width={RD} height={RH} fill="#FFCB85" />
        <g transform="translate(0,900)"><Tiles w={RD} h={360} a="#FFF4E0" b="#F7B267" s={60} /></g>
        <rect y={1240} width={RD} height={36} fill="#E8E2D4" stroke={INK} strokeWidth={8} />
        <rect y={1276} width={RD} height={RH - 1276} fill="#E07A3A" stroke={INK} strokeWidth={8} />
        {/* panelas penduradas */}
        <rect x={400} y={500} width={700} height={16} rx={8} fill="#8A8F9E" stroke={INK} strokeWidth={5} />
        {[0, 1, 2, 3].map((i) => (
          <g key={i} transform={`translate(${460 + i * 170},516) rotate(${2 * Math.sin(t * 1.3 + i)})`}>
            <path d="M0,0 V40" stroke={INK} strokeWidth={5} /><circle cx={0} cy={110} r={60 - i * 6} fill="#B0B6C4" stroke={INK} strokeWidth={7} />
          </g>
        ))}
      </RightWall>
      {/* L4 — chão: ladrilho em xadrez (linhas de fuga dadas pela perspetiva da sala) */}
      <FloorBleed color="#F2E6CF" />
      <Floor filter={setFilter}>
        <Tiles w={RW} h={RD} a="#FFF4E0" b="#E9573F" s={130} />
      </Floor>
      <FloorDecal x={600} z={-60} w={900} d={460} filter={setFilter}>
        <rect width={900} height={460} rx={40} fill="#4FA3D9" stroke={INK} strokeWidth={10} />
        <rect x={40} y={40} width={820} height={380} rx={28} fill="none" stroke="#FFF4E0" strokeWidth={10} strokeDasharray="30 20" />
      </FloorDecal>
      {/* L3/L5 — frigorífico (íman NO FIRE), escada do Avô e caixa de detetores, mesa com a torradeira */}
      <Standee x={1250} z={-560} w={380} h={980} filter={setFilter}>
        <rect x={10} y={10} width={360} height={960} rx={40} fill="#EAF2F8" stroke={INK} strokeWidth={10} />
        <path d="M10,360 H370" stroke={INK} strokeWidth={8} />
        <rect x={40} y={90} width={16} height={200} rx={8} fill="#9AA6B8" stroke={INK} strokeWidth={4} />
        <rect x={40} y={420} width={16} height={260} rx={8} fill="#9AA6B8" stroke={INK} strokeWidth={4} />
        <g transform="translate(120,440) rotate(-6)"><rect width={190} height={80} rx={12} fill="#E2402F" stroke={INK} strokeWidth={6} />
          <text x={95} y={54} textAnchor="middle" fontFamily="Archivo Black" fontSize={36} fill="#FFF4E0">NO FIRE</text></g>
        <g transform="translate(140,560)"><rect width={150} height={190} fill="#FFF4E0" stroke={INK} strokeWidth={5} />
          <text x={75} y={40} textAnchor="middle" fontFamily="Archivo Black" fontSize={20} fill={INK}>TO DO</text>
          <text x={75} y={80} textAnchor="middle" fontFamily="Poppins" fontWeight={700} fontSize={18} fill={INK}>- toast</text>
          <text x={75} y={110} textAnchor="middle" fontFamily="Poppins" fontWeight={700} fontSize={18} fill={INK}>- not burn</text>
          <text x={75} y={140} textAnchor="middle" fontFamily="Poppins" fontWeight={700} fontSize={18} fill={INK}>- house</text></g>
        <circle cx={250} cy={160} r={22} fill="#FFD23F" stroke={INK} strokeWidth={5} />
        <circle cx={300} cy={220} r={18} fill="#7FA03A" stroke={INK} strokeWidth={5} />
      </Standee>
      <Standee x={-120} z={-640} w={340} h={1000} filter={setFilter} ry={8}>
        {/* escada encostada (o Avô anda por aí) */}
        <path d="M60,40 L20,990 M280,40 L320,990" stroke="#8A8F9E" strokeWidth={22} strokeLinecap="round" />
        {Array.from({ length: 8 }, (_, i) => <path key={i} d={`M${56 - i * 4},${120 + i * 115} H${284 + i * 4}`} stroke="#8A8F9E" strokeWidth={16} />)}
        <path d="M60,40 L20,990 M280,40 L320,990" stroke={INK} strokeWidth={4} fill="none" />
      </Standee>
      <Standee x={80} z={-520} w={300} h={240} filter={setFilter}>
        <rect x={10} y={20} width={280} height={210} rx={10} fill="#C98B4E" stroke={INK} strokeWidth={8} />
        <path d="M10,60 H290" stroke={INK} strokeWidth={6} />
        <text x={150} y={130} textAnchor="middle" fontFamily="Archivo Black" fontSize={28} fill={INK}>SMOKE</text>
        <text x={150} y={166} textAnchor="middle" fontFamily="Archivo Black" fontSize={28} fill={INK}>DETECTORS</text>
        <text x={150} y={206} textAnchor="middle" fontFamily="Archivo Black" fontSize={30} fill="#E2402F">x50</text>
      </Standee>
      <Standee x={TOASTER_X} z={-160} w={620} h={820} filter={setFilter}>
        {/* mesa */}
        <rect x={20} y={420} width={580} height={44} rx={12} fill="#8A5A3C" stroke={INK} strokeWidth={8} />
        <rect x={50} y={464} width={36} height={350} fill="#6E452C" stroke={INK} strokeWidth={6} />
        <rect x={534} y={464} width={36} height={350} fill="#6E452C" stroke={INK} strokeWidth={6} />
        {/* torrada (salta) */}
        <g transform={`translate(310,${300 + toastY}) rotate(${toastR})`}>
          <rect x={-46} y={-56} width={92} height={96} rx={22} fill="#3A2412" stroke={INK} strokeWidth={6} />
          <rect x={-32} y={-42} width={64} height={70} rx={14} fill="#5A3A1E" />
        </g>
        {/* torradeira */}
        <rect x={200} y={300} width={220} height={124} rx={34} fill="#D9DEE8" stroke={INK} strokeWidth={8} />
        <rect x={236} y={292} width={60} height={16} rx={6} fill={INK} /><rect x={324} y={292} width={60} height={16} rx={6} fill={INK} />
        <rect x={420} y={340} width={22} height={40} rx={6} fill="#E2402F" stroke={INK} strokeWidth={5} />
        <ellipse cx={310} cy={380} rx={70} ry={14} fill="#FFFFFF" opacity={0.5} />
        {/* prato e manteiga */}
        <ellipse cx={110} cy={414} rx={70} ry={16} fill="#FFF4E0" stroke={INK} strokeWidth={5} />
        <rect x={500} y={384} width={70} height={34} rx={6} fill="#FFE27A" stroke={INK} strokeWidth={5} />
      </Standee>
      {/* L6 — primeiro plano (parallax): canto da ilha com fruteira e pão (esq.), caixote do lixo cheio de torradas queimadas (dir.) */}
      <Standee x={120} z={330} w={460} h={760} y={1960} filter={setFilter}>
        <rect x={0} y={380} width={460} height={380} fill="#E07A3A" stroke={INK} strokeWidth={10} />
        <rect x={-10} y={350} width={480} height={44} rx={10} fill="#E8E2D4" stroke={INK} strokeWidth={10} />
        <path d="M90,350 Q90,240 200,240 Q310,240 310,350 Z" fill="#FFF4E0" stroke={INK} strokeWidth={8} />
        <circle cx={160} cy={250} r={46} fill="#E2402F" stroke={INK} strokeWidth={7} />
        <circle cx={240} cy={240} r={44} fill="#FFD23F" stroke={INK} strokeWidth={7} />
        <path d="M330,350 Q330,260 400,260 Q470,260 470,350 Z" fill="#E6A75A" stroke={INK} strokeWidth={8} />
      </Standee>
      <Standee x={1040} z={330} w={300} h={560} y={1760} filter={setFilter}>
        <path d="M30,140 L60,560 H240 L270,140 Z" fill="#8A8F9E" stroke={INK} strokeWidth={10} strokeLinejoin="round" />
        {[0, 1, 2].map((i) => <rect key={i} x={70 + i * 60} y={70 + (i % 2) * 30} width={70} height={80} rx={14} fill="#2A1A0E" stroke={INK} strokeWidth={6} transform={`rotate(${-15 + i * 15} ${105 + i * 60} 110)`} />)}
        <rect x={20} y={120} width={260} height={30} rx={10} fill="#9AA6B8" stroke={INK} strokeWidth={8} />
        <g transform="translate(70,260) rotate(-4)"><rect width={160} height={110} fill="#FFE27A" stroke={INK} strokeWidth={5} />
          <text x={80} y={46} textAnchor="middle" fontFamily="Archivo Black" fontSize={22} fill={INK}>TOAST</text>
          <text x={80} y={86} textAnchor="middle" fontFamily="Archivo Black" fontSize={22} fill="#E2402F">TRIES: 47</text></g>
      </Standee>
      {/* L3 teto — candeeiro pendurado e detetor principal */}
      <Mote x={DET.x} y={DET.y} z={DET.z} size={150}><Detector led={ledOn} s={1.25} /></Mote>
      <Standee x={1010} z={-380} w={200} h={520} y={420}><HangingLamp t={t} phase={0.4} glow="#FFE9A8" len={300} /></Standee>
      {/* L7 — atmosfera: raio de luz da janela, pó, fumo da torradeira, ondas do alarme */}
      <Standee x={700} z={-420} w={1200} h={1500} y={1500} opacity={0.13}>
        <polygon points="420,0 700,0 1100,1500 200,1500" fill="#FFE9A8" />
      </Standee>
      {dustMotes("coz", 16, t, 300, 1100, 300, 1200, -500, -150).map((m, i) => (
        <Mote key={i} x={m.x} y={m.y} z={m.z} size={m.s * 2}><circle cx={m.s} cy={m.s} r={m.s / 2} fill="#FFF3C4" opacity={0.75} /></Mote>
      ))}
      {Array.from({ length: Math.round(6 * smokeK) }, (_, i) => {
        const life = 2.4;
        const age = (t + i * (life / 6) + random(`sm${i}`) * 0.3) % life;
        const k = age / life;
        const size = 50 + 120 * k;
        return (
          <Mote key={`s${i}`} x={TOASTER_X + 60 * Math.sin(t * 1.5 + i) * k} y={1080 - 460 * k} z={-150} size={size}>
            <circle cx={size / 2} cy={size / 2} r={size / 2.2} fill="#7A7A7A" stroke={INK} strokeWidth={3} opacity={0.45 * (1 - k)} />
          </Mote>
        );
      })}
      {alarm !== null && [0, 1, 2].map((i) => {
        const k = ((alarm * 2 + i / 3) % 1);
        const size = 140 + 360 * k;
        return (
          <Mote key={`w${i}`} x={DET.x} y={DET.y} z={DET.z + 2} size={size}>
            <circle cx={size / 2} cy={size / 2} r={size / 2 - 6} fill="none" stroke="#FF2B2B" strokeWidth={10} opacity={1 - k} />
          </Mote>
        );
      })}
    </>
  );
};

export const cozinha: SceneDef = {
  id: "cozinha", name: "Cozinha da casa do Matchy", district: "Bairro", defaultLight: "LIGHT_COMEDY",
  layers: ["L1 parede com janela (rua ao entardecer), azulejo, armários, relógio, cartaz TOAST CLUB, detetor de parede",
           "L2 paredes laterais: frascos, calendário FIRE SAFETY, panelas penduradas",
           "L3 teto com detetores (easter egg) + candeeiro pendurado + detetor principal com LED",
           "L4 ladrilho em xadrez + tapete azul", "L5 mesa com torradeira, frigorífico (íman NO FIRE), escada e caixa SMOKE DETECTORS x50",
           "L6 ilha com fruteira e pão (esq.), caixote com torradas queimadas TOAST TRIES: 47 (dir.)",
           "L7 raio de luz com pó, fumo da torradeira, ondas vermelhas do alarme"],
  ambient: ["fumo da torradeira", "LED do detetor", "ponteiro do relógio", "candeeiro e panelas a balançar", "pó no raio de luz"],
  render: Render,
};
