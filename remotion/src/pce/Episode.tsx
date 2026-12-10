// Episódio Palitoons em Remotion: lê episode.json (PCE) e desenha cada fotograma.
import { Audio } from "@remotion/media";
import React from "react";
import { AbsoluteFill, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { boxesOf, cameraFor, CLOSE_SHOTS, guard, W, H } from "./camera";
import { CharactersPlane, Shadows, ShoulderForeground } from "./Characters";
import { Flyer, FX3D, Shockwave } from "./Fx";
import { LIGHTS, setFilter } from "./lighting";
import { useEpisode } from "./load";
import { BrandMark, Caption, captionBottom, Cta, KoFlash, NAME_COLOR, NameTag, QuestHud } from "./Overlays";
import { Ep9Dark, Ep9Overlays } from "./Ep9Fx";
import { Ep10Overlays, Ep10Under } from "./Ep10Fx";
import { Ep10v2Monitor, Ep10v2Overlays } from "./Ep10v2Fx";
import { Ep11Dark, Ep11Overlays } from "./Ep11Fx";
import { SCENES } from "./scenes";
import { flatten, PERSPECTIVE, Stage } from "./Set3D";
import type { Episode, Shot } from "./types";

export type EpisodeProps = { id: string; debug?: boolean; dbg?: string; bare?: boolean };

const shotAt = (ep: Episode, t: number): Shot => ep.shots.find((s) => t >= s.t0 && t < s.t1) ?? ep.shots[ep.shots.length - 1];

const meterValue = (ep: Episode, scene: string, t: number): number | null => {
  if (!ep.meter || ep.meter.scene !== scene) return null;
  // tempos estritamente crescentes (um beat pode acabar no instante em que o seguinte começa)
  const ks: [number, number][] = [];
  for (const [kt, v] of ep.meter.keys) ks.push([ks.length && kt <= ks[ks.length - 1][0] ? ks[ks.length - 1][0] + 0.001 : kt, v]);
  return interpolate(t, ks.map((k) => k[0]), ks.map((k) => k[1]), { extrapolateLeft: "clamp", extrapolateRight: "clamp" })
    + (t > ks[1][0] && t < ks[2][0] ? 4 * Math.sin(t * 40) : 0);
};

// Variantes de elenco do mesmo cenário: "bombeiros__b" desenha "bombeiros" (sem whip nem corte de som entre variantes)
const baseOf = (s: string) => s.split("__")[0];

export const EpisodeComp: React.FC<EpisodeProps> = ({ id, debug, dbg = "", bare = false }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const ep = useEpisode(id);
  if (!ep) return null;
  const t = frame / fps;
  const shot = shotAt(ep, t);
  const idx = ep.shots.indexOf(shot);
  const prev = idx > 0 ? ep.shots[idx - 1] : null;
  const scene = SCENES[baseOf(shot.scene)];
  const light = LIGHTS[ep.scenes[shot.scene]?.light ?? scene.defaultLight];
  const row = ep.frames[Math.min(frame, ep.frames.length - 1)] ?? [];
  const boxes = boxesOf(row, ep.scale, ep.footY);
  const focus = boxes.find((b) => b.c === shot.focus) ?? null;
  const lt = t - shot.t0;
  const p = (t - shot.t0) / Math.max(0.001, shot.t1 - shot.t0);
  const g = guard(cameraFor(shot.cam, p, lt, focus, boxes, shot.from), shot.cam, focus, boxes);
  const cam = g.cam;
  const hidden = new Set([...g.hide, ...(cam.ots ? [cam.ots] : [])]);
  const closeShot = CLOSE_SHOTS.includes(shot.cam);
  const shake: [number, number] = [cam.shake * Math.sin(t * 61), cam.shake * Math.cos(t * 47)];
  // corte de cenário: "whip" (desfoque de movimento) nos primeiros 0,12 s do novo cenário
  const newScene = !prev || baseOf(prev.scene) !== baseOf(shot.scene);
  const whip = newScene && idx > 0 ? Math.max(0, 1 - lt / 0.12) : 0;
  if (whip > 0) shake[0] += -320 * whip;
  const flick = (light.flicker ?? 0) * Math.sin(t * 17) * Math.sin(t * 5.3);
  const beat = ep.beats.find((b) => t >= b.t0 && t < b.t1) ?? ep.beats[ep.beats.length - 1];
  const sceneBeats = ep.beats.filter((b) => baseOf(b.scene) === baseOf(shot.scene));
  const fxBeats = sceneBeats.filter((b) => b.fx.length && t >= b.t0);
  const fxAnchor = focus ?? boxes[0];
  const kz = PERSPECTIVE / (PERSPECTIVE - cam.dolly);
  const proj = (x: number, y: number) => [W / 2 + (x - cam.cx) * cam.zoom * kz, H / 2 + (y - cam.cy) * cam.zoom * kz];
  const otsChar = cam.ots ? row.find((f) => f.c === cam.ots) : undefined;
  const otsSide = otsChar && focus ? (otsChar.x > (focus.x0 + focus.x1) / 2 ? 1 : -1) : 1;
  const S = scene.render;
  const sceneProps = { t, frame, fps, light, ep, setFilter: setFilter(light, cam.dof, flick), flick, beats: sceneBeats,
                       meter: meterValue(ep, shot.scene, t), focusX: focus ? (focus.x0 + focus.x1) / 2 : 540 };
  const fxEls = fxAnchor ? fxBeats.flatMap((b) => b.fx.filter((n) => FX3D[n] && t - b.t0 < 2.5).map((n) =>
    FX3D[n]({ t: t - b.t0, x: (fxAnchor.x0 + fxAnchor.x1) / 2, y: fxAnchor.head[1] + 120, seed: `${b.id}${n}` }))) : [];
  const flyEls = (ep.flights ?? []).filter((fl) => t >= fl.t0 && t < fl.t0 + fl.dur).map((fl, i) => {
    const r0 = ep.frames[Math.min(Math.round(fl.t0 * fps), ep.frames.length - 1)] ?? [];
    const b0 = boxesOf(r0, ep.scale, ep.footY).find((b) => b.c === fl.from) ?? boxes[0];
    return <Flyer key={`fly${i}`} t={t - fl.t0} x={(b0.x0 + b0.x1) / 2 + 20} y={b0.head[1] + 230} vx={fl.vx} vy={fl.vy} g={fl.g} spin={fl.spin} />;
  });
  const items = [
    // nos planos fechados o primeiro plano (z > 150) sai: nunca tapa a personagem em foco
    ...(dbg.includes("noscene") ? [] : flatten(S(sceneProps)).filter((el) => !closeShot || !((el.props as { z?: number }).z! > 150))),
    ...(dbg.includes("noshadow") ? [] : flatten(Shadows({ ep, row: row.filter((f) => !hidden.has(f.c)), light }))),
    <CharactersPlane ep={ep} row={row.filter((f) => !hidden.has(f.c))} light={light} flick={flick} counterRx={cam.rx > 0 ? cam.rx * 0.85 : 0} sortZ={0} />,
    ...fxEls.flatMap((e) => flatten(e)),
    ...flyEls,
  ];
  const capBottom = beat.caption ? captionBottom(beat.caption) : 110;
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      <AbsoluteFill style={{ filter: whip > 0 ? `blur(${(14 * whip).toFixed(1)}px)` : undefined }}>
        <Stage cam={cam} shake={shake} items={items} />
      </AbsoluteFill>
      {otsChar && <ShoulderForeground ep={ep} f={otsChar} side={otsSide} />}
      {/* luz: cor do ambiente + vinheta (foco no centro) */}
      <AbsoluteFill style={{ backgroundColor: light.grade, opacity: light.gradeOpacity, mixBlendMode: "soft-light" }} />
      <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 55%, rgba(0,0,0,0) 45%, rgba(0,0,0,${light.vignette}) 100%)` }} />
      <Ep9Dark ep={ep} t={t} boxes={boxes} focus={focus} proj={proj} k={cam.zoom * kz} />
      <Ep10Under ep={ep} t={t} boxes={boxes} focus={focus} proj={proj} k={cam.zoom * kz} />
      <Ep11Dark ep={ep} t={t} boxes={boxes} focus={focus} proj={proj} k={cam.zoom * kz} />
      {!bare && <Ep10v2Monitor ep={ep} t={t} boxes={boxes} focus={focus} proj={proj} k={cam.zoom * kz} close={closeShot} game={<EpisodeComp id="EP10G" bare />} />}
      {bare && (
        <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0 }}>
          <Ep10Overlays ep={ep} t={t} boxes={boxes} focus={focus} proj={proj} k={cam.zoom * kz} />
        </svg>
      )}
      {!bare && fxAnchor && fxBeats.filter((b) => b.fx.includes("shockwave")).map((b) => {
        const [sx, sy] = proj((fxAnchor.x0 + fxAnchor.x1) / 2, fxAnchor.head[1] + 200);
        return <Shockwave key={b.id} t={t - b.t0} sx={sx} sy={sy} />;
      })}
      {/* interface */}
      {!bare && <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0 }}>
        <BrandMark />
        {(() => { const kb = ep.beats.find((b) => b.fx.includes("tv_ko")); return kb ? <KoFlash lt={t - kb.t0} /> : null; })()}
        {beat.caption && <Caption text={beat.caption} lt={t - beat.t0} />}
        {beat.who && <NameTag name={beat.who.toUpperCase()} color={NAME_COLOR[beat.who] ?? "#888"} lt={t - beat.t0} x={70} y={capBottom + 14} />}
        {beat.cta && <Cta y={215} text={beat.cta} lt={t - beat.t0} dark />}
        <Ep9Overlays ep={ep} t={t} boxes={boxes} focus={focus} proj={proj} k={cam.zoom * kz} />
        <Ep10Overlays ep={ep} t={t} boxes={boxes} focus={focus} proj={proj} k={cam.zoom * kz} />
        <Ep10v2Overlays ep={ep} t={t} boxes={boxes} focus={focus} proj={proj} k={cam.zoom * kz} close={closeShot} />
        <Ep11Overlays ep={ep} t={t} boxes={boxes} focus={focus} proj={proj} k={cam.zoom * kz} />
        {(() => {
          // HUD de missão (Episódio 5): "QUEST" a partir do beat com fx quest_hud; "NEW QUEST" no loop final
          const qb = ep.beats.find((b) => b.fx.includes("quest_hud"));
          if (!qb || beat.cta) return null;
          const last = ep.beats.filter((b) => !b.cta)[ep.beats.filter((b) => !b.cta).length - 1];
          if (beat.scene === "casa_avo_b" && beat.id === last.id) return <QuestHud text="NEW QUEST: Move Lagzilla 0/1" lt={t - beat.t0} y={capBottom + 14} hint="[E] Press E" hintLt={t - beat.t0} />;
          if (beat.scene === "casa_avo" && t >= qb.t0) return <QuestHud text="QUEST: Move Grandpa 0/1" lt={Math.min(t - qb.t0, 5)} y={capBottom + 14} />;
          return null;
        })()}
        {debug && <text x={30} y={1880} fontSize={34} fill="#fff" fontFamily="DejaVu Sans">{`${shot.cam} · ${shot.scene} · ${light.name} · z${cam.zoom.toFixed(2)}`}</text>}
      </svg>}
      {!bare && <Audio src={staticFile(`episodes/${id}/${ep.audio}`)} />}
    </AbsoluteFill>
  );
};
