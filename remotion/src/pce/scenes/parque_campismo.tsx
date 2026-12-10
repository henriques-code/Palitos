// Parque de campismo (Natureza) — noite, Episódio 6. 7 camadas, luz LIGHT_COMEDY. Verde-escuro + laranja da fogueira.
// Elemento recorrente: o detetor "G.S. SAFETY CO." pregado a uma árvore (o Avô instalou-os todos).
// Movimento ambiente: chamas e faíscas, pirilampos, estrelas a piscar, luzinhas do teto, fumo, nuvens, pássaros.
// Eventos (fx): "spark" (faúlha salta da fogueira), "beep" (LED do detetor), "birds" (pássaros a fugir).
import React from "react";
import { random } from "remotion";
import { BackWall, Ceiling, Floor, FloorBleed, FloorDecal, LeftWall, Mote, RD, RH, RightWall, RW, Standee } from "../Set3D";
import { INK, SceneDef, SceneProps, SmokeDetector, dustMotes, sinceFx } from "./common";

const FIRE_X = 640;
const ORANGE = "#FF8A1F";
const GREEN = "#2F8F4E", DGREEN = "#1F6B3A", NIGHT = "#12306B";

/** Pinheiro em recorte (copas em camadas) */
const Pine: React.FC<{ w: number; h: number; c?: string; sway?: number }> = ({ w, h, c = DGREEN, sway = 0 }) => (
  <g transform={`rotate(${sway} ${w / 2} ${h})`}>
    <rect x={w / 2 - 34} y={h - 220} width={68} height={220} fill="#7A4B2A" stroke={INK} strokeWidth={9} />
    {[0, 1, 2, 3].map((i) => (
      <path key={i} d={`M${w / 2},${h - 160 - i * 190 - 330} L${w - 20 - i * 40},${h - 160 - i * 190} L${20 + i * 40},${h - 160 - i * 190} Z`}
        fill={i % 2 ? c : GREEN} stroke={INK} strokeWidth={9} strokeLinejoin="round" />
    ))}
  </g>
);

const Flame: React.FC<{ t: number; s?: number; ph?: number }> = ({ t, s = 1, ph = 0 }) => {
  const f = 1 + 0.14 * Math.sin(t * 15 + ph), g = 1 + 0.1 * Math.sin(t * 11 + ph * 2);
  return (
    <g transform={`scale(${s * g},${s * f})`}>
      <path d="M0,-210 Q95,-90 70,0 Q0,40 -70,0 Q-95,-90 0,-210 Z" fill={ORANGE} stroke={INK} strokeWidth={8} />
      <path d="M0,-140 Q52,-60 38,0 Q0,22 -38,0 Q-52,-60 0,-140 Z" fill="#FFD23F" />
      <path d="M0,-80 Q24,-34 16,0 Q0,10 -16,0 Q-24,-34 0,-80 Z" fill="#FFF3C4" />
    </g>
  );
};

const Render = ({ t, setFilter, beats }: SceneProps) => {
  const spark = sinceFx(beats, t, "spark");
  const beep = sinceFx(beats, t, "beep");
  const birds = sinceFx(beats, t, "birds");
  // EP11: depois de "tent_fall" a tenda é a que cai em cima do Matchy (Ep11Fx); nas variantes "__b" fica abatida ao fundo
  const tentFell = sinceFx(beats, t, "tent_fall") !== null;
  const cur = beats.find((b) => t >= b.t0 && t < b.t1) ?? beats[beats.length - 1];
  const tentDown = tentFell && !!cur && String(cur.scene ?? "").includes("__b") ? 0 : null;
  const ledOn = beep !== null ? Math.sin(t * 26) > 0 : Math.sin(t * 2.4) > 0.8;
  const cloud = (t * 14) % 1900;
  const glow = 0.82 + 0.1 * Math.sin(t * 13) + 0.05 * Math.sin(t * 21);

  return (
    <>
      {/* L1 — fundo: céu estrelado a piscar, lua grande, 3 cordilheiras com neve, lago com reflexo, nuvens */}
      <BackWall filter={setFilter}>
        <rect width={RW} height={RH} fill={NIGHT} />
        <rect y={0} width={RW} height={620} fill="#1B3F8C" opacity={0.7} />
        {Array.from({ length: 70 }, (_, i) => {
          const tw = 0.45 + 0.55 * Math.abs(Math.sin(t * (1 + random(`st${i}`) * 2) + i));
          return <circle key={i} cx={random(`sx${i}`) * RW} cy={random(`sy${i}`) * 900} r={3 + random(`sr${i}`) * 5} fill="#FFF8D6" opacity={tw} />;
        })}
        <g transform="translate(1250,230)">
          <circle r={200} fill="#FFF3B0" opacity={0.18} />
          <circle r={150} fill="#FFF3B0" stroke={INK} strokeWidth={9} />
          <circle cx={-45} cy={-30} r={26} fill="#F0DC85" /><circle cx={50} cy={40} r={34} fill="#F0DC85" /><circle cx={20} cy={-70} r={16} fill="#F0DC85" />
        </g>
        {[0, 1].map((k) => (
          <g key={k} transform={`translate(${((cloud + k * 950) % 2400) - 400},${180 + k * 190})`}>
            <ellipse rx={150} ry={44} fill="#4C6FB8" stroke={INK} strokeWidth={6} opacity={0.85} />
            <ellipse cx={-70} cy={14} rx={90} ry={34} fill="#4C6FB8" stroke={INK} strokeWidth={6} opacity={0.85} />
          </g>
        ))}
        <path d="M0,980 L180,720 L360,900 L560,640 L780,930 L1000,700 L1240,940 L1480,740 L1760,960 V1130 H0 Z" fill="#2B4C9A" stroke={INK} strokeWidth={8} />
        <path d="M560,640 L500,720 L540,704 L572,742 L610,708 L650,740 Z M1000,700 L950,770 L990,756 L1022,790 L1062,756 L1100,786 Z" fill="#E8F2FF" stroke={INK} strokeWidth={5} />
        <path d="M0,1060 L240,880 L520,1040 L820,860 L1120,1050 L1400,880 L1760,1060 V1180 H0 Z" fill="#1F6B6B" stroke={INK} strokeWidth={8} />
        <rect y={1130} width={RW} height={RH - 1130} fill="#1F7A8C" stroke={INK} strokeWidth={8} />
        <ellipse cx={1250} cy={1230} rx={180} ry={26} fill="#FFF3B0" opacity={0.35} />
        {Array.from({ length: 9 }, (_, i) => <path key={i} d={`M${i * 200},${1200 + (i % 3) * 40} q50,-16 100,0`} stroke="#6EC6D9" strokeWidth={6} fill="none" opacity={0.7} />)}
        {Array.from({ length: 30 }, (_, i) => <path key={i} d={`M${i * 60 - 20},1130 l30,-110 l30,110 Z`} fill={i % 2 ? "#14532D" : "#0F4423"} stroke={INK} strokeWidth={4} />)}
      </BackWall>
      {/* L3 — teto: copas das árvores com luzinhas de festa a piscar */}
      <Ceiling filter={setFilter}>
        <rect width={RW} height={RD} fill="#0F4423" />
        {Array.from({ length: 14 }, (_, i) => (
          <ellipse key={i} cx={(i % 7) * 270 + (Math.floor(i / 7) ? 130 : 0)} cy={Math.floor(i / 7) * 520 + 200 + (i % 3) * 90} rx={250} ry={210} fill={i % 2 ? DGREEN : GREEN} stroke={INK} strokeWidth={9} />
        ))}
        <path d="M0,520 Q440,820 880,560 T1760,620" stroke={INK} strokeWidth={9} fill="none" />
        {Array.from({ length: 12 }, (_, i) => {
          const x = i * 150 + 40, y = 560 + 60 * Math.sin(i * 0.9) + (i % 2) * 40;
          const on = Math.sin(t * 3 + i * 1.3) > -0.2;
          return (
            <g key={i}>
              {on && <circle cx={x} cy={y + 22} r={34} fill={["#FFD23F", "#FF7BAC", "#6FD3FF", "#9CFF7A"][i % 4]} opacity={0.35} />}
              <circle cx={x} cy={y + 22} r={14} fill={["#FFD23F", "#FF7BAC", "#6FD3FF", "#9CFF7A"][i % 4]} stroke={INK} strokeWidth={4} />
            </g>
          );
        })}
        <g transform="translate(1380,980)"><SmokeDetector led={ledOn} s={0.9} /></g>
      </Ceiling>
      {/* L2 — laterais: parede de floresta com troncos (esq.) e placa CAMP SITE 7 / NO OPEN FLAMES (dir.) */}
      <LeftWall filter={setFilter}>
        <rect width={RD} height={RH} fill="#0F4423" />
        {Array.from({ length: 12 }, (_, i) => (
          <g key={i} transform={`translate(${i * 190 - 20},0)`}>
            <rect x={30} y={120} width={110} height={RH - 120} fill="#6B4226" stroke={INK} strokeWidth={9} />
            <ellipse cx={85} cy={230} rx={150} ry={210} fill={i % 2 ? DGREEN : GREEN} stroke={INK} strokeWidth={9} />
          </g>
        ))}
        <g transform="translate(520,820)">
          <rect x={60} y={90} width={34} height={520} fill="#8A5A3C" stroke={INK} strokeWidth={8} />
          <rect width={460} height={200} rx={14} fill="#FFE9A8" stroke={INK} strokeWidth={9} />
          <text x={230} y={86} textAnchor="middle" fontFamily="Archivo Black" fontSize={52} fill={INK}>CAMP SITE 7</text>
          <text x={230} y={150} textAnchor="middle" fontFamily="Archivo Black" fontSize={30} fill="#E2402F">QUIET HOURS: NONE</text>
        </g>
      </LeftWall>
      <RightWall filter={setFilter}>
        <rect width={RD} height={RH} fill="#0F4423" />
        {Array.from({ length: 12 }, (_, i) => (
          <g key={i} transform={`translate(${i * 190},0)`}>
            <rect x={30} y={140} width={110} height={RH - 140} fill="#6B4226" stroke={INK} strokeWidth={9} />
            <ellipse cx={85} cy={250} rx={150} ry={220} fill={i % 2 ? GREEN : DGREEN} stroke={INK} strokeWidth={9} />
          </g>
        ))}
        <g transform="translate(760,980)">
          <rect x={-20} y={-6} width={470} height={160} rx={12} fill="#FFF4E0" stroke={INK} strokeWidth={9} />
          <path d="M20,60 L60,0 L100,60 Z" fill="#E2402F" stroke={INK} strokeWidth={6} />
          <text x={250} y={70} textAnchor="middle" fontFamily="Archivo Black" fontSize={36} fill={INK}>NO OPEN FLAMES</text>
          <text x={250} y={122} textAnchor="middle" fontFamily="Archivo Black" fontSize={30} fill="#E2402F">(GOOD LUCK)</text>
        </g>
      </RightWall>
      {/* L4 — chão: relva escura com tufos e flores, caminho de terra, círculo de brasas */}
      <FloorBleed color="#1F6B3A" />
      <Floor filter={setFilter}>
        <rect width={RW} height={RD} fill="#2F8F4E" />
        <path d={`M600,0 Q520,700 700,${RD}`} stroke="#B98A57" strokeWidth={300} fill="none" opacity={0.85} />
        {Array.from({ length: 140 }, (_, i) => {
          const x = random(`gx${i}`) * RW, y = random(`gy${i}`) * RD;
          return <path key={i} d={`M${x},${y} l-10,-34 M${x},${y} l4,-40 M${x},${y} l16,-30`} stroke={DGREEN} strokeWidth={7} strokeLinecap="round" />;
        })}
        {Array.from({ length: 22 }, (_, i) => <circle key={i} cx={random(`fx${i}`) * RW} cy={random(`fy${i}`) * RD} r={10} fill={["#FFD23F", "#FF7BAC", "#FFFFFF"][i % 3]} stroke={INK} strokeWidth={3} />)}
      </Floor>
      <FloorDecal x={FIRE_X} z={-120} w={900} d={640} filter={setFilter}>
        <ellipse cx={450} cy={320} rx={440} ry={300} fill={ORANGE} opacity={0.28 * glow} />
        <ellipse cx={450} cy={320} rx={300} ry={200} fill="#FFD23F" opacity={0.3 * glow} />
        {Array.from({ length: 12 }, (_, i) => (
          <ellipse key={i} cx={450 + 250 * Math.cos((i / 12) * Math.PI * 2)} cy={320 + 170 * Math.sin((i / 12) * Math.PI * 2)} rx={40} ry={26} fill="#9A9A9A" stroke={INK} strokeWidth={7} />
        ))}
      </FloorDecal>
      {/* L5 — tenda do Avô, fogueira com lenha, troncos para sentar, árvore com o detetor G.S., geleira, mochila */}
      {tentFell && tentDown === null ? null : tentDown !== null ? (
      <Standee x={230} z={-560} w={720} h={560} filter={setFilter}>
        <path d="M10,540 Q120,420 300,430 Q420,380 560,440 Q680,470 710,540 Z" fill={ORANGE} stroke={INK} strokeWidth={10} strokeLinejoin="round" />
        <path d="M300,430 Q420,380 560,440 Q680,470 710,540 H470 Z" fill="#E36A00" stroke={INK} strokeWidth={8} />
        <path d="M120,500 L260,455 M420,450 L600,500" stroke={INK} strokeWidth={6} opacity={0.5} />
        <rect x={230} y={455} width={240} height={60} rx={10} fill="#FFF4E0" stroke={INK} strokeWidth={6} transform="rotate(-6,350,485)" />
        <text x={350} y={497} textAnchor="middle" fontFamily="Archivo Black" fontSize={30} fill={INK} transform="rotate(-6,350,485)">GRANDPA'S</text>
        <path d="M640,520 L720,470" stroke="#7A4B2A" strokeWidth={14} strokeLinecap="round" />
      </Standee>
      ) : (
      <Standee x={230} z={-560} w={720} h={560} filter={setFilter}>
        <path d="M30,540 L360,40 L690,540 Z" fill={ORANGE} stroke={INK} strokeWidth={10} strokeLinejoin="round" />
        <path d="M360,40 L690,540 H520 Z" fill="#E36A00" stroke={INK} strokeWidth={8} />
        <path d="M300,540 L360,260 L420,540 Z" fill="#241A14" stroke={INK} strokeWidth={8} />
        <path d="M360,260 L250,540 H300 Z" fill="#FFB347" stroke={INK} strokeWidth={6} />
        <rect x={240} y={120} width={240} height={60} rx={10} fill="#FFF4E0" stroke={INK} strokeWidth={6} />
        <text x={360} y={162} textAnchor="middle" fontFamily="Archivo Black" fontSize={30} fill={INK}>GRANDPA'S</text>
        <path d="M30,540 L-40,560 M690,540 L760,556" stroke={INK} strokeWidth={6} />
        <circle cx={360} cy={26} r={14} fill="#FFD23F" stroke={INK} strokeWidth={5} />
      </Standee>
      )}
      <Standee x={860} z={-640} w={420} h={1150} filter={setFilter}>
        <Pine w={420} h={1150} c={DGREEN} sway={1.2 * Math.sin(t * 0.9)} />
        <g transform="translate(130,520)">
          <rect x={-10} y={-8} width={160} height={190} rx={10} fill="none" />
          <SmokeDetector led={ledOn} s={1.3} label />
        </g>
      </Standee>
      <Standee x={FIRE_X} z={-110} w={420} h={400} filter={setFilter}>
        <path d="M40,360 L330,300" stroke={INK} strokeWidth={34} strokeLinecap="round" />
        <path d="M40,360 L330,300" stroke="#8A5A3C" strokeWidth={22} strokeLinecap="round" />
        <path d="M380,350 L90,290" stroke={INK} strokeWidth={34} strokeLinecap="round" />
        <path d="M380,350 L90,290" stroke="#A56B3E" strokeWidth={22} strokeLinecap="round" />
        <g transform="translate(210,320)"><Flame t={t} s={1.15} /></g>
        <g transform="translate(140,330)"><Flame t={t} s={0.6} ph={1.7} /></g>
        <g transform="translate(290,336)"><Flame t={t} s={0.55} ph={3.1} /></g>
      </Standee>
      <Standee x={300} z={-60} w={300} h={150} filter={setFilter}>
        <rect x={10} y={30} width={280} height={110} rx={50} fill="#C98B4E" stroke={INK} strokeWidth={9} />
        <ellipse cx={150} cy={34} rx={110} ry={26} fill="#E8B982" stroke={INK} strokeWidth={8} />
      </Standee>
      <Standee x={1020} z={-60} w={300} h={150} filter={setFilter}>
        <rect x={10} y={30} width={280} height={110} rx={50} fill="#C98B4E" stroke={INK} strokeWidth={9} />
        <ellipse cx={150} cy={34} rx={110} ry={26} fill="#E8B982" stroke={INK} strokeWidth={8} />
      </Standee>
      <Standee x={520} z={-420} w={320} h={260} filter={setFilter}>
        <rect x={20} y={40} width={280} height={200} rx={16} fill="#4FA3D9" stroke={INK} strokeWidth={9} />
        <rect x={20} y={40} width={280} height={70} rx={16} fill="#FFF4E0" stroke={INK} strokeWidth={9} />
        <text x={160} y={174} textAnchor="middle" fontFamily="Archivo Black" fontSize={28} fill="#FFF4E0">MATCHY'S</text>
        <text x={160} y={210} textAnchor="middle" fontFamily="Archivo Black" fontSize={28} fill="#FFF4E0">SNACKS</text>
      </Standee>
      <Standee x={1260} z={-300} w={380} h={1000} filter={setFilter}>
        <Pine w={380} h={1000} c={GREEN} sway={1.4 * Math.sin(t * 0.8 + 1)} />
      </Standee>
      <Standee x={-120} z={-340} w={420} h={1050} filter={setFilter}>
        <Pine w={420} h={1050} c={DGREEN} sway={1.1 * Math.sin(t * 0.7 + 2)} />
      </Standee>
      {/* L6 — primeiro plano: fetos e arbustos (esq.), espetos de marshmallow + caneca (dir.) */}
      <Standee x={20} z={380} w={560} h={520} y={1950} filter={setFilter}>
        {[0, 1, 2, 3, 4].map((i) => (
          <path key={i} d={`M280,520 Q${60 + i * 110},${240 - (i % 2) * 90} ${i * 130},${60 + (i % 3) * 80} Q${200 + i * 60},${200} 280,520 Z`} fill={i % 2 ? GREEN : DGREEN} stroke={INK} strokeWidth={9} />
        ))}
      </Standee>
      <Standee x={980} z={380} w={420} h={480} y={1900} filter={setFilter}>
        {[0, 1, 2].map((i) => (
          <g key={i} transform={`rotate(${-28 + i * 14} 120 460)`}>
            <path d="M120,460 L120,60" stroke={INK} strokeWidth={14} strokeLinecap="round" />
            <path d="M120,460 L120,60" stroke="#C98B4E" strokeWidth={7} strokeLinecap="round" />
            <rect x={96} y={20} width={48} height={74} rx={22} fill="#FFF4E0" stroke={INK} strokeWidth={7} />
          </g>
        ))}
        <rect x={250} y={330} width={130} height={130} rx={18} fill="#E2402F" stroke={INK} strokeWidth={9} />
        <path d="M380,370 q50,20 0,60" stroke={INK} strokeWidth={9} fill="none" />
      </Standee>
      {/* L7 — atmosfera: fumo da fogueira, brasas a subir, pirilampos, pássaros a fugir, faúlha que salta, raio de lua */}
      {Array.from({ length: 10 }, (_, i) => {
        const life = 3.2, k = ((t + random(`em${i}`) * life) % life) / life;
        return (
          <Mote key={`e${i}`} x={FIRE_X - 60 + random(`ex${i}`) * 120 + 60 * Math.sin(t * 2 + i)} y={1330 - 900 * k} z={-100} size={36}>
            <circle cx={18} cy={18} r={8 * (1 - k * 0.6)} fill={k < 0.5 ? "#FFD23F" : ORANGE} opacity={1 - k} />
          </Mote>
        );
      })}
      {Array.from({ length: 4 }, (_, i) => {
        const k = ((t * 0.28 + i / 4) % 1);
        return (
          <Mote key={`s${i}`} x={FIRE_X + 30 * Math.sin(t + i * 2) + k * 60} y={1100 - 800 * k} z={-100} size={150 + 130 * k}>
            <circle cx={75 + 65 * k} cy={75 + 65 * k} r={52 + 40 * k} fill="#6E6E7A" stroke={INK} strokeWidth={3} opacity={0.34 * (1 - k)} />
          </Mote>
        );
      })}
      {dustMotes("camp", 16, t, 100, 1300, 520, 1450, -700, 150).map((m, i) => (
        <Mote key={`f${i}`} x={m.x} y={m.y} z={m.z} size={m.s * 2.4}>
          <circle cx={m.s * 1.2} cy={m.s * 1.2} r={m.s * 0.9} fill="#E8FF6B" opacity={0.35 + 0.5 * Math.abs(Math.sin(t * 3 + i))} />
          <circle cx={m.s * 1.2} cy={m.s * 1.2} r={m.s * 0.4} fill="#FFFFE0" />
        </Mote>
      ))}
      {spark !== null && spark < 1.0 && (
        <Mote x={FIRE_X - 40 - 280 * Math.min(1, spark / 0.55)} y={1180 - 500 * Math.sin(Math.min(1, spark / 0.55) * Math.PI)} z={-60} size={90} rot={spark * 700}>
          <circle cx={45} cy={45} r={20} fill="#FFD23F" stroke={INK} strokeWidth={5} />
          <path d="M45,5 L55,35 L85,45 L55,55 L45,85 L35,55 L5,45 L35,35 Z" fill="#FFF3C4" opacity={0.9} />
        </Mote>
      )}
      {birds !== null && Array.from({ length: 6 }, (_, i) => {
        const k = Math.min(1, birds / 1.4);
        return (
          <Mote key={`b${i}`} x={420 + i * 70 + k * 1100} y={420 - k * 220 + (i % 3) * 60 + 20 * Math.sin(t * 14 + i)} z={-500 - i * 20} size={110}>
            <path d={`M10,60 Q35,${20 + 28 * Math.sin(t * 22 + i)} 55,58 Q75,${20 + 28 * Math.sin(t * 22 + i)} 100,60`} stroke={INK} strokeWidth={9} fill="none" strokeLinecap="round" />
          </Mote>
        );
      })}
      <Standee x={700} z={-260} w={1200} h={1500} y={1560} opacity={0.1}>
        <polygon points="900,0 1200,0 760,1500 0,1500" fill="#CFE3FF" />
      </Standee>
      {beep !== null && [0, 1, 2].map((i) => {
        const k = ((beep * 2 + i / 3) % 1), size = 150 + 360 * k;
        return (
          <Mote key={`w${i}`} x={860} y={850} z={-600} size={size}>
            <circle cx={size / 2} cy={size / 2} r={size / 2 - 6} fill="none" stroke="#FF2B2B" strokeWidth={10} opacity={1 - k} />
          </Mote>
        );
      })}
    </>
  );
};

export const parque_campismo: SceneDef = {
  id: "parque_campismo", name: "Parque de campismo (noite)", district: "Natureza", defaultLight: "LIGHT_COMEDY",
  layers: ["L1 céu estrelado a piscar, lua grande, 3 cordilheiras com neve, lago com reflexo, nuvens a passar",
           "L2 paredes de floresta em perspetiva, placa CAMP SITE 7 / QUIET HOURS: NONE (esq.), NO OPEN FLAMES (GOOD LUCK) (dir.)",
           "L3 copas das árvores no topo com luzinhas de festa a piscar e detetor G.S. pendurado",
           "L4 relva com tufos e flores, caminho de terra, círculo de pedras com brilho da fogueira",
           "L5 tenda GRANDPA'S, fogueira com lenha, troncos para sentar, geleira MATCHY'S SNACKS, pinheiro com o detetor G.S. SAFETY CO.",
           "L6 fetos e arbustos (esq.), espetos de marshmallow e caneca (dir.)",
           "L7 fumo, brasas a subir, pirilampos, faúlha que salta, pássaros a fugir, raio de lua, ondas do alarme"],
  ambient: ["chamas e brasas", "pirilampos", "estrelas a piscar", "luzinhas do teto", "fumo", "nuvens", "pinheiros a balançar", "LED do detetor"],
  render: Render,
};
