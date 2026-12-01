// Quartel dos bombeiros de Stickville (Serviços) — interior, dia, Episódio 6. 7 camadas, luz LIGHT_COMEDY. Vermelho + cromado + creme.
// Elemento recorrente: o detetor "G.S. SAFETY CO." na parede (o Avô instalou-os todos; aqui o chefe é o próprio Avô).
// Movimento ambiente: sirene a rodar, luzes do teto a baloiçar, relógio, vapor do camião, pó, bandeira, reflexos cromados.
// Eventos (fx): "siren" (sirene gigante), "pole" (4 bombeiros descem o varão), "hose" (jatos de água + poça), "banner" (faixa + confetti).
import React from "react";
import { random } from "remotion";
import { BackWall, Ceiling, Floor, FloorBleed, FloorDecal, LeftWall, Mote, RD, RH, RightWall, RW, Standee } from "../Set3D";
import { INK, SceneDef, SceneProps, SmokeDetector, dustMotes, sinceFx } from "./common";

const RED = "#E2232E", DRED = "#B3161F", CREAM = "#FFF1D6", YEL = "#FFD23F";
const CHROME = "#D7DEE6", DCHROME = "#9AA6B4";

/** Bombeiro em palito (corpo inteiro): capacete vermelho, casaco amarelo, mangueira */
const Fighter: React.FC<{ hose?: boolean; ph: number; t: number }> = ({ hose = false, ph, t }) => (
  <g>
    <path d="M120,300 L90,460 M120,300 L150,460" stroke={INK} strokeWidth={22} strokeLinecap="round" />
    <path d="M120,300 L90,460 M120,300 L150,460" stroke="#2A2A3A" strokeWidth={12} strokeLinecap="round" />
    <rect x={70} y={170} width={100} height={150} rx={26} fill={YEL} stroke={INK} strokeWidth={9} />
    <rect x={70} y={225} width={100} height={22} fill={CHROME} stroke={INK} strokeWidth={5} />
    <path d="M70,200 L28,270 M170,200 L214,240" stroke={INK} strokeWidth={20} strokeLinecap="round" />
    <path d="M70,200 L28,270 M170,200 L214,240" stroke={YEL} strokeWidth={10} strokeLinecap="round" />
    <circle cx={120} cy={110} r={58} fill="#F2C48D" stroke={INK} strokeWidth={9} />
    <path d="M56,100 Q120,10 184,100 L196,114 H44 Z" fill={RED} stroke={INK} strokeWidth={9} strokeLinejoin="round" />
    <rect x={98} y={56} width={44} height={26} rx={6} fill={YEL} stroke={INK} strokeWidth={5} />
    <circle cx={100} cy={116} r={7} fill={INK} /><circle cx={140} cy={116} r={7} fill={INK} />
    <path d="M100,142 Q120,156 140,142" stroke={INK} strokeWidth={6} fill="none" strokeLinecap="round" />
    {hose && <path d={`M214,240 q40,${10 + 8 * Math.sin(t * 9 + ph)} 90,-12`} stroke={INK} strokeWidth={24} strokeLinecap="round" fill="none" />}
  </g>
);

const Render = ({ t, setFilter, beats }: SceneProps) => {
  const siren = sinceFx(beats, t, "siren");
  const pole = sinceFx(beats, t, "pole");
  const hose = sinceFx(beats, t, "hose");
  const banner = sinceFx(beats, t, "banner");
  const beacon = (t * 360 * (siren !== null ? 2.2 : 0.7)) % 360;
  const flash = siren !== null ? 0.5 + 0.5 * Math.sin(t * 22) : 0.18 + 0.12 * Math.sin(t * 5);
  const ledOn = Math.sin(t * 2.4) > 0.8;
  const clock = t * 6;
  const flag = Math.sin(t * 2.5);

  return (
    <>
      {/* L1 — parede do fundo: portões de enrolar, sinal STICKVILLE FIRE DEPT., relógio, sirene de teto, quadro DAYS SINCE LAST MATCHY: 0, detetor G.S. */}
      <BackWall filter={setFilter}>
        <rect width={RW} height={RH} fill={CREAM} />
        <rect y={1000} width={RW} height={RH - 1000} fill={RED} stroke={INK} strokeWidth={9} />
        <rect y={980} width={RW} height={36} fill={CHROME} stroke={INK} strokeWidth={8} />
        {[0, 1].map((k) => (
          <g key={k} transform={`translate(${130 + k * 780},300)`}>
            <rect width={720} height={700} fill={DCHROME} stroke={INK} strokeWidth={10} />
            {Array.from({ length: 11 }, (_, i) => <rect key={i} x={0} y={i * 64} width={720} height={60} fill={i % 2 ? CHROME : "#C3CCD6"} stroke={INK} strokeWidth={4} />)}
            <rect x={110} y={90} width={500} height={92} rx={10} fill="#8FD3FF" stroke={INK} strokeWidth={7} />
            <rect x={110} y={90} width={250} height={92} rx={10} fill="#FFFFFF" opacity={0.35} />
          </g>
        ))}
        <g transform="translate(300,130)">
          <rect width={1160} height={120} rx={14} fill={RED} stroke={INK} strokeWidth={10} />
          <text x={580} y={84} textAnchor="middle" fontFamily="Archivo Black" fontSize={72} fill={CREAM}>STICKVILLE FIRE DEPT.</text>
        </g>
        <g transform="translate(1530,320)">
          <circle r={104} fill={CREAM} stroke={INK} strokeWidth={10} />
          {[0, 90, 180, 270].map((a) => <rect key={a} x={-5} y={-92} width={10} height={18} fill={INK} transform={`rotate(${a})`} />)}
          <path d="M0,0 L0,-66" stroke={INK} strokeWidth={9} strokeLinecap="round" transform={`rotate(${clock})`} />
          <path d="M0,0 L0,-44" stroke={RED} strokeWidth={9} strokeLinecap="round" transform={`rotate(${clock / 12})`} />
        </g>
        <g transform="translate(60,1070)">
          <rect width={370} height={210} rx={10} fill="#1F2A3A" stroke={INK} strokeWidth={8} />
          <text x={185} y={60} textAnchor="middle" fontFamily="Archivo Black" fontSize={26} fill={CREAM}>DAYS SINCE</text>
          <text x={185} y={96} textAnchor="middle" fontFamily="Archivo Black" fontSize={26} fill={CREAM}>LAST MATCHY:</text>
          <text x={185} y={178} textAnchor="middle" fontFamily="Archivo Black" fontSize={84} fill={YEL}>0</text>
        </g>
        <g transform="translate(1590,1060)"><SmokeDetector led={ledOn} s={0.95} label /></g>
        <g transform="translate(880,1060)">
          <path d="M0,0 H420 V170 H0 Z" fill="none" />
          <text x={210} y={70} textAnchor="middle" fontFamily="Archivo Black" fontSize={30} fill={CREAM}>ALARMS THIS YEAR</text>
          <text x={210} y={140} textAnchor="middle" fontFamily="Archivo Black" fontSize={64} fill={YEL}>47</text>
        </g>
      </BackWall>
      {/* L3 — teto: tubagens cromadas, lâmpadas a baloiçar, buraco do varão com anel de latão, detetor G.S. */}
      <Ceiling filter={setFilter}>
        <rect width={RW} height={RD} fill="#EFE3C8" />
        {[0, 1, 2].map((i) => <rect key={i} x={0} y={260 + i * 520} width={RW} height={90} fill={CHROME} stroke={INK} strokeWidth={8} />)}
        {Array.from({ length: 6 }, (_, i) => (
          <g key={i} transform={`translate(${160 + i * 290},${620 + (i % 2) * 520})`}>
            <rect x={-80} y={-18} width={160} height={36} rx={8} fill="#FFFBE6" stroke={INK} strokeWidth={7} />
          </g>
        ))}
        <g transform="translate(250,980)">
          <ellipse rx={92} ry={92} fill="#241A14" stroke={INK} strokeWidth={10} />
          <ellipse rx={92} ry={92} fill="none" stroke="#D9A441" strokeWidth={14} />
        </g>
        <g transform="translate(1300,400)"><SmokeDetector led={ledOn} s={0.9} /></g>
      </Ceiling>
      {/* L2 — laterais: cacifos e capacetes com nomes (MATCHY'S HELMET, SIZE: SMALL), carretéis de mangueira (esq.); cartaz WANTED e quadro de alarmes (dir.) */}
      <LeftWall filter={setFilter}>
        <rect width={RD} height={RH} fill={CREAM} />
        <rect y={1000} width={RD} height={RH - 1000} fill={RED} stroke={INK} strokeWidth={9} />
        <rect y={980} width={RD} height={36} fill={CHROME} stroke={INK} strokeWidth={8} />
        {[0, 1, 2, 3].map((i) => (
          <g key={i} transform={`translate(${340 + i * 330},420)`}>
            <rect width={260} height={560} rx={8} fill={DCHROME} stroke={INK} strokeWidth={8} />
            <path d="M60,110 Q130,10 200,110 L214,130 H46 Z" fill={i === 1 ? "#FF7BAC" : RED} stroke={INK} strokeWidth={7} strokeLinejoin="round" />
            <rect x={30} y={170} width={200} height={80} rx={6} fill={CREAM} stroke={INK} strokeWidth={5} />
            <text x={130} y={204} textAnchor="middle" fontFamily="Archivo Black" fontSize={i === 1 ? 20 : 26} fill={INK}>{["BOSS", "MATCHY'S", "CHIEF", "RUBY"][i]}</text>
            <text x={130} y={236} textAnchor="middle" fontFamily="Archivo Black" fontSize={18} fill="#E2402F">{i === 1 ? "SIZE: SMALL" : "HELMET"}</text>
          </g>
        ))}
        <g transform="translate(1560,560)">
          <circle r={150} fill={CHROME} stroke={INK} strokeWidth={10} />
          <circle r={82} fill={RED} stroke={INK} strokeWidth={8} />
          {Array.from({ length: 5 }, (_, i) => <circle key={i} r={110 + i * 6} fill="none" stroke={YEL} strokeWidth={10} strokeDasharray="30 400" transform={`rotate(${i * 70})`} />)}
        </g>
      </LeftWall>
      <RightWall filter={setFilter}>
        <rect width={RD} height={RH} fill={CREAM} />
        <rect y={1000} width={RD} height={RH - 1000} fill={RED} stroke={INK} strokeWidth={9} />
        <rect y={980} width={RD} height={36} fill={CHROME} stroke={INK} strokeWidth={8} />
        <g transform="translate(380,330) rotate(-3)">
          <rect width={430} height={560} rx={8} fill="#F5E0B0" stroke={INK} strokeWidth={9} />
          <text x={215} y={90} textAnchor="middle" fontFamily="Archivo Black" fontSize={78} fill="#B3161F">WANTED</text>
          <circle cx={215} cy={290} r={110} fill="#E2402F" stroke={INK} strokeWidth={9} />
          <path d="M215,150 Q250,100 215,60 Q180,100 215,150" fill="#FFB12E" stroke={INK} strokeWidth={6} />
          <circle cx={170} cy={280} r={20} fill="#FFF" stroke={INK} strokeWidth={5} /><circle cx={260} cy={280} r={20} fill="#FFF" stroke={INK} strokeWidth={5} />
          <text x={215} y={470} textAnchor="middle" fontFamily="Archivo Black" fontSize={34} fill={INK}>FOR: EXISTING</text>
          <text x={215} y={518} textAnchor="middle" fontFamily="Archivo Black" fontSize={30} fill="#E2402F">NEAR SMOKE</text>
        </g>
        <g transform="translate(960,430)">
          <rect width={520} height={380} rx={10} fill="#1F2A3A" stroke={INK} strokeWidth={9} />
          <text x={260} y={80} textAnchor="middle" fontFamily="Archivo Black" fontSize={34} fill={CREAM}>TODAY'S CALLS</text>
          {["CAT IN TREE", "TOAST (AGAIN)", "MATCHY"].map((s, i) => (
            <g key={i}><rect x={36} y={118 + i * 78} width={448} height={56} rx={8} fill={i === 2 ? RED : "#34455E"} stroke={INK} strokeWidth={5} />
              <text x={260} y={157 + i * 78} textAnchor="middle" fontFamily="Archivo Black" fontSize={30} fill={CREAM}>{s}</text></g>
          ))}
        </g>
      </RightWall>
      {/* L4 — chão: betão com faixas amarelas e pretas, juntas, poça de água; sombras de contacto */}
      <FloorBleed color="#9AA0AA" />
      <Floor filter={setFilter}>
        <rect width={RW} height={RD} fill="#B7BCC6" />
        {Array.from({ length: 9 }, (_, i) => <path key={i} d={`M${i * 220},0 V${RD}`} stroke="#9AA0AA" strokeWidth={6} />)}
        {Array.from({ length: 8 }, (_, i) => <path key={i} d={`M0,${i * 250} H${RW}`} stroke="#9AA0AA" strokeWidth={6} />)}
        <g transform={`translate(0,${RD - 260})`}>
          <rect width={RW} height={60} fill={YEL} stroke={INK} strokeWidth={6} />
          {Array.from({ length: 28 }, (_, i) => <path key={i} d={`M${i * 64},0 l32,60 h-32 Z`} fill={INK} />)}
        </g>
        {Array.from({ length: 24 }, (_, i) => <ellipse key={i} cx={random(`bx${i}`) * RW} cy={random(`by${i}`) * RD} rx={42} ry={10} fill="#00000018" />)}
      </Floor>
      {hose !== null && (
        <FloorDecal x={700} z={-40} w={1300} d={760} filter={setFilter}>
          <ellipse cx={650} cy={380} rx={Math.min(620, 140 + hose * 520)} ry={Math.min(330, 80 + hose * 260)} fill="#6FD3FF" stroke={INK} strokeWidth={8} opacity={0.82} />
          <ellipse cx={560} cy={330} rx={Math.min(300, 80 * hose + 40)} ry={26} fill="#FFFFFF" opacity={0.5} />
        </FloorDecal>
      )}
      {/* L5 — camião de bombeiros com escada e chrome, varão de latão, bombeiros a descer, rolo de mangueira, faixa que cai */}
      <Standee x={820} z={-560} w={1100} h={560} filter={setFilter}>
        <rect x={30} y={170} width={1040} height={290} rx={26} fill={RED} stroke={INK} strokeWidth={11} />
        <rect x={700} y={40} width={330} height={250} rx={28} fill={RED} stroke={INK} strokeWidth={11} />
        <path d="M740,70 H1000 Q1000,180 940,200 H740 Z" fill="#8FD3FF" stroke={INK} strokeWidth={8} />
        <rect x={60} y={20} width={600} height={34} rx={8} fill={CHROME} stroke={INK} strokeWidth={8} />
        {Array.from({ length: 9 }, (_, i) => <path key={i} d={`M${100 + i * 62},20 V54`} stroke={INK} strokeWidth={7} />)}
        <rect x={80} y={220} width={560} height={150} rx={10} fill={DRED} stroke={INK} strokeWidth={8} />
        <text x={360} y={316} textAnchor="middle" fontFamily="Archivo Black" fontSize={58} fill={CREAM}>FIRE DEPT. #1</text>
        <rect x={10} y={400} width={1080} height={60} rx={14} fill={CHROME} stroke={INK} strokeWidth={9} />
        {[170, 850].map((x) => <g key={x}><circle cx={x} cy={470} r={80} fill="#2A2A3A" stroke={INK} strokeWidth={11} /><circle cx={x} cy={470} r={38} fill={CHROME} stroke={INK} strokeWidth={8} /></g>)}
        <circle cx={860} cy={30} r={26} fill={siren !== null ? "#FF2B2B" : DRED} stroke={INK} strokeWidth={8} />
        {siren !== null && <circle cx={860} cy={30} r={64} fill="#FF2B2B" opacity={0.3 + 0.3 * Math.sin(t * 24)} />}
      </Standee>
      <Standee x={110} z={-330} w={120} h={1560} filter={setFilter}>
        <rect x={42} y={0} width={36} height={1560} fill="#D9A441" stroke={INK} strokeWidth={8} />
        <rect x={50} y={0} width={10} height={1560} fill="#FFE9A8" opacity={0.7} />
      </Standee>
      {pole !== null && [0, 1, 2, 3].map((i) => {
        const k = Math.min(1, Math.max(0, (pole - i * 0.16) / 0.38));
        const y = -420 + (1588 + 420) * (1 - Math.pow(1 - k, 2));
        return (
          <Standee key={`ff${i}`} x={150 + i * 175} z={-300 + (i % 2) * 90} w={260} h={480} y={y} filter={setFilter}>
            <Fighter hose={k >= 1} ph={i} t={t} />
          </Standee>
        );
      })}
      <Standee x={1150} z={-200} w={420} h={280} filter={setFilter}>
        <circle cx={210} cy={160} r={110} fill="#B3161F" stroke={INK} strokeWidth={10} />
        <circle cx={210} cy={160} r={64} fill="#E2232E" stroke={INK} strokeWidth={9} />
        <circle cx={210} cy={160} r={22} fill={CHROME} stroke={INK} strokeWidth={6} />
        <path d="M300,200 q70,40 90,-10" stroke={INK} strokeWidth={26} fill="none" strokeLinecap="round" />
        <path d="M300,200 q70,40 90,-10" stroke="#B3161F" strokeWidth={14} fill="none" strokeLinecap="round" />
      </Standee>
      {banner !== null && (
        <Standee x={560} z={-260} w={1180} h={260} y={-120 + Math.min(1, banner / 0.5) * 760 + Math.sin(t * 3) * 6} filter={setFilter}>
          <rect x={20} y={20} width={1140} height={200} rx={14} fill={YEL} stroke={INK} strokeWidth={11} />
          {[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11].map((i) => <circle key={i} cx={60 + i * 96} cy={48} r={11} fill={["#FF7BAC", "#4FA3D9", RED][i % 3]} stroke={INK} strokeWidth={4} />)}
          <text x={590} y={110} textAnchor="middle" fontFamily="Archivo Black" fontSize={80} fill={RED}>HAPPY BIRTHDAY</text>
          <text x={590} y={188} textAnchor="middle" fontFamily="Archivo Black" fontSize={72} fill={INK}>MATCHY!</text>
        </Standee>
      )}
      {/* L6 — primeiro plano: balde FIRE, cones e rolo de mangueira (esq.), extintor (dir.) */}
      <Standee x={50} z={380} w={520} h={470} y={1950} filter={setFilter}>
        <path d="M90,200 H340 L310,460 H120 Z" fill={RED} stroke={INK} strokeWidth={10} strokeLinejoin="round" />
        <ellipse cx={215} cy={200} rx={125} ry={34} fill={DRED} stroke={INK} strokeWidth={9} />
        <text x={215} y={346} textAnchor="middle" fontFamily="Archivo Black" fontSize={44} fill={CREAM}>FIRE</text>
        <path d="M390,460 L430,230 L470,460 Z" fill="#FF8A1F" stroke={INK} strokeWidth={9} strokeLinejoin="round" />
        <rect x={406} y={330} width={48} height={26} fill={CREAM} stroke={INK} strokeWidth={4} />
      </Standee>
      <Standee x={985} z={380} w={300} h={560} y={1960} filter={setFilter}>
        <rect x={80} y={150} width={140} height={380} rx={56} fill={RED} stroke={INK} strokeWidth={10} />
        <rect x={116} y={78} width={68} height={86} fill={INK} />
        <path d="M184,110 q70,10 60,80" stroke={INK} strokeWidth={14} fill="none" />
        <rect x={96} y={290} width={108} height={86} rx={6} fill={CREAM} stroke={INK} strokeWidth={5} />
        <text x={150} y={326} textAnchor="middle" fontFamily="Archivo Black" fontSize={20} fill={INK}>FOR</text>
        <text x={150} y={356} textAnchor="middle" fontFamily="Archivo Black" fontSize={20} fill={RED}>MATCHY</text>
      </Standee>
      {/* L7 — atmosfera: sirene rotativa com feixe, vapor do camião, pó, jatos de água, confetti, ondas do detetor */}
      <Mote x={1130} y={420} z={-1100} size={420}>
        <g transform="translate(210,210)">
          <circle r={150} fill="#FF2B2B" opacity={flash * 0.5} />
          <circle r={60} fill="#FF2B2B" stroke={INK} strokeWidth={9} />
          <path d="M0,0 L560,-90 L560,90 Z" fill="#FF2B2B" opacity={flash * 0.45} transform={`rotate(${beacon})`} />
        </g>
      </Mote>
      {siren !== null && (
        <Standee x={560} z={-700} w={1400} h={1700} y={1600} opacity={0.12 + 0.1 * Math.max(0, Math.sin(t * 22))}>
          <rect width={1400} height={1700} fill="#FF2B2B" />
        </Standee>
      )}
      {Array.from({ length: 5 }, (_, i) => {
        const k = ((t * 0.3 + i / 5) % 1);
        return (
          <Mote key={`v${i}`} x={400 + 70 * Math.sin(t * 1.4 + i)} y={1080 - 460 * k} z={-520} size={120 + 80 * k}>
            <circle cx={60 + 40 * k} cy={60 + 40 * k} r={46 + 28 * k} fill="#FFFFFF" opacity={0.28 * (1 - k)} stroke={INK} strokeWidth={2} />
          </Mote>
        );
      })}
      {dustMotes("quartel", 10, t, 200, 1200, 300, 1300, -700, -100).map((m, i) => (
        <Mote key={`d${i}`} x={m.x} y={m.y} z={m.z} size={m.s * 2}><circle cx={m.s} cy={m.s} r={m.s / 2} fill="#FFF3C4" opacity={0.7} /></Mote>
      ))}
      {hose !== null && [0, 1, 2, 3].flatMap((j) => Array.from({ length: 7 }, (_, i) => {
        const k = ((hose * 1.8 + i / 7) % 1);
        const x0 = 280 + j * 175, x1 = 640 + 60 * j;
        return (
          <Mote key={`h${j}-${i}`} x={x0 + (x1 - x0) * k} y={1030 - 360 * Math.sin(k * Math.PI) + 140 * k} z={-250 + (j % 2) * 90} size={54}>
            <circle cx={27} cy={27} r={16 - 8 * k} fill="#6FD3FF" stroke={INK} strokeWidth={3} opacity={0.95} />
          </Mote>
        );
      }))}
      {banner !== null && Array.from({ length: 22 }, (_, i) => {
        const fall = 4.5, k = (((t - 0.2) + random(`qf${i}`) * fall) % fall) / fall;
        return (
          <Mote key={`q${i}`} x={random(`qx${i}`) * 1300 + 20 * Math.sin(t * 3 + i)} y={-120 + 1750 * k} z={-120 - random(`qz${i}`) * 600} size={30} rot={t * 220 + i * 50}>
            <rect x={4} y={9} width={22} height={12} fill={["#FF7BAC", "#4FA3D9", YEL, "#7FA03A"][i % 4]} stroke={INK} strokeWidth={2} />
          </Mote>
        );
      })}
      {siren !== null && [0, 1, 2].map((i) => {
        const k = ((siren * 2 + i / 3) % 1), size = 160 + 480 * k;
        return (
          <Mote key={`w${i}`} x={1130} y={420} z={-1090} size={size}>
            <circle cx={size / 2} cy={size / 2} r={size / 2 - 6} fill="none" stroke="#FF2B2B" strokeWidth={11} opacity={1 - k} />
          </Mote>
        );
      })}
      <Mote x={620 + 20 * flag} y={90} z={-600} size={10}><circle cx={5} cy={5} r={1} fill="none" /></Mote>
    </>
  );
};

export const bombeiros: SceneDef = {
  id: "bombeiros", name: "Quartel dos bombeiros de Stickville", district: "Serviços", defaultLight: "LIGHT_COMEDY",
  layers: ["L1 parede com portões de enrolar cromados, sinal STICKVILLE FIRE DEPT., relógio, quadro DAYS SINCE LAST MATCHY: 0, ALARMS THIS YEAR 47, detetor G.S. SAFETY CO.",
           "L2 laterais: cacifos com capacetes e nomes (MATCHY'S HELMET, SIZE: SMALL), carretel de mangueira (esq.); cartaz WANTED FOR: EXISTING NEAR SMOKE e quadro TODAY'S CALLS (dir.)",
           "L3 teto com tubagens cromadas, lâmpadas, buraco do varão com anel de latão e detetor G.S.",
           "L4 chão de betão com juntas, faixa amarela e preta, poça de água a crescer, sombras de contacto",
           "L5 camião FIRE DEPT. #1 com escada, varão de latão, 4 bombeiros a descer, rolo de mangueira, faixa HAPPY BIRTHDAY MATCHY!",
           "L6 balde FIRE e cones (esq.), extintor FOR MATCHY (dir.)",
           "L7 sirene rotativa com feixe e ondas, vapor do camião, pó, jatos de água, confetti"],
  ambient: ["sirene a rodar", "relógio", "vapor do camião", "pó", "reflexos cromados", "luz de sirene a piscar"],
  render: Render,
};
