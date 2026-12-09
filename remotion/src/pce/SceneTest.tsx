// Pré-visualização de um cenário SEM personagens (para aprovação "OK cenário <nome>"): npx remotion still SceneTest --props='{"scene":"praca_central"}'
import React from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { LIGHTS, setFilter } from "./lighting";
import { SCENES } from "./scenes";
import { flatten, Stage } from "./Set3D";
import type { Cam } from "./camera";

export type SceneTestProps = { scene: string; zoom?: number; ry?: number; rx?: number };

export const SceneTest: React.FC<SceneTestProps> = ({ scene, zoom = 1, ry = 0, rx = 0 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const def = SCENES[scene];
  if (!def) return <AbsoluteFill style={{ background: "#400", color: "#fff", fontSize: 40 }}>cenário «{scene}» não existe</AbsoluteFill>;
  const light = LIGHTS[def.defaultLight];
  const cam: Cam = { cx: 540, cy: 960, zoom, rx, ry, rz: 0, dolly: 0, dof: 0, ots: null, shake: 0 };
  const t = frame / fps;
  const items = flatten(def.render({ t, frame, fps, light, ep: undefined as never, setFilter: setFilter(light, 0, 0), flick: 0, beats: [], meter: null, focusX: 540 }));
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      <AbsoluteFill><Stage cam={cam} shake={[0, 0]} items={items} /></AbsoluteFill>
      <AbsoluteFill style={{ backgroundColor: light.grade, opacity: light.gradeOpacity, mixBlendMode: "soft-light" }} />
      <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 55%, rgba(0,0,0,0) 45%, rgba(0,0,0,${light.vignette}) 100%)` }} />
    </AbsoluteFill>
  );
};
