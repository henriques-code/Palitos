// Formato do episode.json exportado pelo PCE (Python): `python -m pce export <episodio.yaml>`
export type CamName =
  | "CAM_HERO" | "CAM_CLOSE" | "CAM_EXTREME" | "CAM_TOP" | "CAM_SIDE"
  | "CAM_OVER_SHOULDER" | "CAM_PUSH" | "CAM_PULL" | "CAM_ORBIT" | "CAM_DUTCH";

export type LightName =
  | "LIGHT_COMEDY" | "LIGHT_CINEMA" | "LIGHT_SPOTLIGHT" | "LIGHT_TENSION"
  | "LIGHT_NIGHT" | "LIGHT_SUNSET" | "LIGHT_HORROR";

export type CharFrame = {
  c: string;          // personagem
  k: string;          // desenho único (sprites[k])
  x: number;          // centro x no mundo (1080×1920)
  dy: number;         // deslocação vertical (saltos, bob)
  r: number;          // inclinação (graus, a partir dos pés)
  sx: number; sy: number;           // respiração / squash
  box: [number, number, number, number]; // caixa relativa (x0,y0,x1,y1) ao centro/topo
  acc: [string, number] | null;     // acento do Emotion Director: [tipo, segundos desde a troca]
};

export type Shot = {
  beat: string; scene: string; t0: number; t1: number;
  cam: CamName; focus: string | null; from: string | null; split: boolean;
};

export type Beat = {
  id: string; t0: number; t1: number; scene: string;
  caption: string | null; who: string | null; cta: string | null;
  emotion: string | null; role: string | null; fx: string[]; cam: CamName | null;
};

export type SceneCfg = { light: LightName; cast: Record<string, { x: number }> };

export type Episode = {
  id: string; title: string; fps: number; width: number; height: number;
  durationInFrames: number; scale: number; footY: number;
  scenes: Record<string, SceneCfg>;
  beats: Beat[]; shots: Shot[];
  meter: { scene: string; keys: [number, number][] } | null;
  defs: string; sprites: Record<string, string>; frames: CharFrame[][];
  audio: string;
  flights?: { kind: string; from: string; t0: number; vx: number; vy: number; g: number; spin: number; dur: number }[];
};
