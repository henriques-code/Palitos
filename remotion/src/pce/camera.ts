// Biblioteca fixa de câmaras do Palitoons Cinematic Engine (v2.0-R) — câmara 2.5D em CSS 3D.
//
// O set é uma sala 3D a sério (chão, paredes, teto, adereços à profundidade certa). A câmara
// move-se nesse espaço: parallax, perspetiva, vista de cima e órbita saem da geometria, não são truques.
//
//   CAM_HERO           contrapicado (de baixo), lento a entrar — vitória, entrada, "o herói"
//   CAM_CLOSE          grande plano da cara — reação, fala importante
//   CAM_EXTREME        plano de pormenor (olhos/boca) — pânico, choque, segredo
//   CAM_TOP            vista de cima (picado forte) — mostrar o espaço e o que está em jogo
//   CAM_SIDE           ângulo lateral (câmara rodada ~30°) — profundidade, conversa
//   CAM_OVER_SHOULDER  por cima do ombro de outra personagem — confronto, ponto de vista
//   CAM_PUSH           aproximação contínua — tensão a subir
//   CAM_PULL           afastamento — revelação do espaço / consequência
//   CAM_ORBIT          órbita à volta da personagem — momento épico/caótico
//   CAM_DUTCH          plano holandês (inclinado) — algo correu mal
import { Easing } from "remotion";
import type { CamName, CharFrame } from "./types";

export const W = 1080;
export const H = 1920;
export const FLOOR_Y = 1560;                 // linha dos pés no plano das personagens (z = 0)

export type Cam = {
  cx: number; cy: number;    // ponto do mundo no centro do ecrã
  zoom: number;              // escala no plano das personagens
  rx: number; ry: number; rz: number; // rotações (graus): picado/contrapicado, órbita, holandês
  dolly: number;             // avanço da câmara no eixo z (parallax de profundidade)
  dof: number;               // desfocagem do cenário em px (foco nas personagens)
  ots: string | null;        // personagem em primeiro plano (over the shoulder)
  shake: number;
};

export type CharBox = { c: string; x0: number; y0: number; x1: number; y1: number; head: [number, number] };

export const charTop = (f: CharFrame, scale: number, footY: number) => FLOOR_Y - scale * footY + f.dy;

export const boxesOf = (row: CharFrame[], scale: number, footY: number): CharBox[] =>
  row.map((f) => {
    const top = charTop(f, scale, footY);
    return { c: f.c, x0: f.x + f.box[0], y0: top + f.box[1], x1: f.x + f.box[2], y1: top + f.box[3],
             head: [f.x, top + 160 * scale] as [number, number] };
  });

const ease = (p: number) => Easing.bezier(0.33, 0, 0.2, 1)(Math.max(0, Math.min(1, p)));
const lerp = (a: number, b: number, t: number) => a + (b - a) * t;

/** Câmara pedida pelo plano (antes do guarda de enquadramento). p = progresso no plano 0–1, lt = s. */
export const cameraFor = (cam: CamName, p: number, lt: number, focus: CharBox | null, group: CharBox[], from: string | null): Cam => {
  const gx = group.length ? (Math.min(...group.map((b) => b.x0)) + Math.max(...group.map((b) => b.x1))) / 2 : W / 2;
  const gy = group.length ? (Math.min(...group.map((b) => b.y0)) + FLOOR_Y) / 2 : H / 2;
  const fx = focus ? (focus.x0 + focus.x1) / 2 : gx;
  const hx = focus ? focus.head[0] : gx;
  const hy = focus ? focus.head[1] : gy - 200;
  const e = ease(p);
  const base: Cam = { cx: W / 2, cy: H / 2, zoom: 1, rx: 0, ry: 0, rz: 0, dolly: 0, dof: 0, ots: null, shake: 0 };
  // "punch" de entrada de cada plano: +4% nos primeiros 0,15 s (energia dos Shorts)
  const punch = 0.04 * (1 - Math.min(1, lt / 0.15));
  switch (cam) {
    case "CAM_HERO":
      return { ...base, cx: lerp(gx, fx, 0.6), cy: lerp(hy + 260, hy + 200, e), zoom: lerp(1.08, 1.16, e) + punch, rx: -7, dolly: lerp(0, 60, e), dof: 1.5 };
    case "CAM_CLOSE":
      return { ...base, cx: hx, cy: hy + 60, zoom: lerp(1.72, 1.8, e) + punch, dof: 4 };
    case "CAM_EXTREME":
      return { ...base, cx: hx, cy: hy - 5, zoom: lerp(2.55, 2.7, e) + punch, dof: 7, shake: 2.5 };
    case "CAM_TOP":
      return { ...base, cx: gx, cy: lerp(gy - 40, gy - 10, e), zoom: lerp(0.96, 1.0, e), rx: lerp(44, 48, e), dolly: -60 };
    case "CAM_SIDE":
      return { ...base, cx: lerp(fx - 30, fx + 30, e), cy: gy - 80, zoom: 1.1 + punch, ry: fx < W / 2 ? 26 : -26, dof: 1 };
    case "CAM_OVER_SHOULDER":
      return { ...base, cx: hx, cy: hy + 170, zoom: lerp(1.38, 1.46, e) + punch, ots: from, dof: 3 };
    case "CAM_PUSH":
      return { ...base, cx: lerp(gx, hx, e * 0.7), cy: lerp(gy - 60, hy + 180, e * 0.8), zoom: lerp(1.02, 1.22, e) + punch, dolly: lerp(0, 120, e), dof: lerp(0, 2.5, e) };
    case "CAM_PULL":
      return { ...base, cx: lerp(hx, gx, e), cy: lerp(hy + 120, gy - 40, e), zoom: lerp(1.38, 1.02, e) + punch, dolly: lerp(140, 0, e), dof: lerp(3, 0, e) };
    case "CAM_ORBIT":
      return { ...base, cx: fx, cy: gy - 60, zoom: 1.1, ry: lerp(-24, 24, e), dof: 1.5 };
    case "CAM_DUTCH":
      return { ...base, cx: hx, cy: hy + 150, zoom: lerp(1.2, 1.28, e) + punch, rz: 9, dof: 2, shake: 1.5 };
    default:
      return base;
  }
};

/**
 * Guarda de enquadramento (regra do João: nada cortado).
 * - Planos abertos: TODAS as personagens inteiras dentro do ecrã (recentrar, depois reduzir o zoom).
 * - Planos fechados: a cabeça da personagem em foco sempre inteira; as outras personagens
 *   ou ficam inteiras ou saem completamente (nunca meio corpo na borda).
 */
export const CLOSE_SHOTS: CamName[] = ["CAM_CLOSE", "CAM_EXTREME", "CAM_OVER_SHOULDER"];
const M = 28;

/**
 * Guarda de enquadramento (regra do João: nada cortado).
 * - Planos abertos: TODAS as personagens inteiras dentro do ecrã (recentrar, depois reduzir o zoom).
 * - Planos fechados: a cabeça da personagem em foco sempre inteira. Quem ficaria meio cortado na borda
 *   sai do plano ("cheat" de montagem: é um plano separado) — devolvido em `hide`.
 */
export const guard = (cam: Cam, kind: CamName, focus: CharBox | null, group: CharBox[]): { cam: Cam; hide: string[] } => {
  const c = { ...cam };
  const rotated = Math.abs(c.rx) + Math.abs(c.ry) + Math.abs(c.rz) > 0.5;
  if (rotated) c.zoom = Math.min(c.zoom, kind === "CAM_DUTCH" ? 1.32 : 1.12);
  const close = CLOSE_SHOTS.includes(kind) && focus !== null;
  const must = close
    ? [{ c: focus!.c, x0: focus!.head[0] - 175, y0: focus!.head[1] - 205, x1: focus!.head[0] + 175, y1: focus!.head[1] + 170 }]
    : group.filter((b) => b.c !== cam.ots);
  const fit = (zoom: number) => {
    const vw = W / zoom, vh = H / zoom;
    let x0 = Math.min(Math.max(c.cx - vw / 2, -40), W + 40 - vw);
    let y0 = Math.min(Math.max(c.cy - vh / 2, -60), H + 60 - vh);
    for (const b of must) {
      if (b.x0 - M < x0) x0 = b.x0 - M;
      if (b.x1 + M > x0 + vw) x0 = b.x1 + M - vw;
      if (b.y0 - M < y0) y0 = b.y0 - M;
      if (b.y1 + M > y0 + vh) y0 = b.y1 + M - vh;
    }
    const ok = must.every((b) => b.x0 - M >= x0 - 0.5 && b.x1 + M <= x0 + vw + 0.5 && b.y0 - M >= y0 - 0.5 && b.y1 + M <= y0 + vh + 0.5);
    return { ok, x0, y0, vw, vh };
  };
  let z = c.zoom;
  let r = fit(z);
  while (!r.ok && z > 1.0) {
    z = Math.max(1.0, z - 0.02);
    r = fit(z);
  }
  c.zoom = z;
  c.cx = r.x0 + r.vw / 2;
  c.cy = r.y0 + r.vh / 2;
  const hide = close
    ? group.filter((b) => b.c !== focus!.c && b.x1 > r.x0 && b.x0 < r.x0 + r.vw && (b.x0 < r.x0 || b.x1 > r.x0 + r.vw)).map((b) => b.c)
    : [];
  return { cam: c, hide };
};
