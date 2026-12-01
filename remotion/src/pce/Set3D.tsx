// Set 3D (CSS 3D) — a base de todos os cenários do PalitoonsTV.
// Uma sala com 5 faces (chão, fundo, paredes, teto) + adereços em pé a qualquer profundidade.
// Coordenadas do mundo: x 0–1080, y 0–1920 (y para baixo), z negativo = para dentro do ecrã.
// Regra (diretriz 26): nenhum cenário com menos de 4 camadas; ideal 6:
//   L1 fundo (parede do fundo + teto) · L2 paredes laterais · L3 adereços do meio ·
//   L4 chão + sombras · L5 personagens · L6 primeiro plano · L7 atmosfera (partículas, raios de luz)
import React, { createContext, useContext } from "react";
import type { Cam } from "./camera";
import { H, W } from "./camera";

export const PERSPECTIVE = 1450;
// FLOOR fica 28 px abaixo da linha dos pés (1560): REGRA do set — nenhum plano pode atravessar o chão
// (o Chrome ordena mal a profundidade de planos que se cruzam; ver versoes/v2.0-R.md).
export const ROOM = { X0: -340, X1: 1420, YTOP: -280, FLOOR: 1588, DEPTH: 1150, FRONT: 760 };
export const RW = ROOM.X1 - ROOM.X0;
export const RH = ROOM.FLOOR - ROOM.YTOP;
export const RD = ROOM.DEPTH + ROOM.FRONT;

const face: React.CSSProperties = { position: "absolute", left: 0, top: 0, transformOrigin: "0 0", backfaceVisibility: "visible" };

export const worldTransform = (c: Cam, shakeX = 0, shakeY = 0) =>
  `translate3d(${W / 2 + shakeX}px, ${H / 2 + shakeY}px, ${c.dolly}px) rotateZ(${c.rz}deg) rotateX(${c.rx}deg) rotateY(${c.ry}deg) scale(${c.zoom}) translate(${-c.cx}px, ${-c.cy}px)`;

// Método do pintor (em vez da ordenação 3D do Chrome, que falha com planos grandes e câmara deslocada):
// cada plano recebe a transformação da câmara + a sua própria, e o Stage pinta-os de trás para a frente.
const CamCtx = createContext<string>("");
export const useCamT = () => useContext(CamCtx);
export const FLOOR_LEVEL = -1e5;   // decalques e sombras no chão: logo a seguir às faces da sala
export const FACE_LEVEL = -1e6;    // chão, paredes, teto

/** z de ordenação de um elemento do set (ver Stage). */
const sortZ = (el: React.ReactElement): number => {
  const p = el.props as { sortZ?: number; z?: number };
  if (typeof p.sortZ === "number") return p.sortZ;
  if (el.type === FloorDecal) return FLOOR_LEVEL + (p.z ?? 0) / 1000;
  if (typeof p.z === "number") return p.z;
  return FACE_LEVEL;
};

/** Achata fragmentos/arrays em elementos ordenáveis. */
export const flatten = (node: React.ReactNode): React.ReactElement[] =>
  React.Children.toArray(node).flatMap((n) =>
    React.isValidElement(n) && n.type === React.Fragment ? flatten((n.props as { children?: React.ReactNode }).children) : React.isValidElement(n) ? [n] : []);

/** Palco: perspetiva + câmara; pinta os elementos por ordem de profundidade (estável). */
export const Stage: React.FC<{ cam: Cam; shake: [number, number]; items: React.ReactElement[] }> = ({ cam, shake, items }) => {
  const sorted = items.map((el, i) => ({ el, i, z: sortZ(el) })).sort((a, b) => a.z - b.z || a.i - b.i);
  return (
    <div style={{ position: "absolute", inset: 0, overflow: "hidden", perspective: PERSPECTIVE, perspectiveOrigin: `${W / 2}px ${H / 2}px` }}>
      <CamCtx.Provider value={worldTransform(cam, shake[0], shake[1])}>
        {sorted.map(({ el, i }) => React.cloneElement(el, { key: `s${i}` }))}
      </CamCtx.Provider>
    </div>
  );
};

type FaceProps = { filter?: string; children: React.ReactNode };

/** SVG em coordenadas locais de uma face (w × h). */
export const FaceSvg: React.FC<{ w: number; h: number; children: React.ReactNode }> = ({ w, h, children }) => (
  <svg width={w} height={h} viewBox={`0 0 ${w} ${h}`} style={{ display: "block", overflow: "visible" }}>{children}</svg>
);

// Parede do fundo: u (0–RW) da esquerda para a direita, v (0–RH) de cima (teto) para baixo (chão)
export const BackWall: React.FC<FaceProps> = ({ filter, children }) => (
  <div style={{ ...face, width: RW, height: RH, filter, transform: `${useCamT()} translate3d(${ROOM.X0}px, ${ROOM.YTOP}px, ${-ROOM.DEPTH}px)` }}>
    <FaceSvg w={RW} h={RH}>{children}</FaceSvg>
  </div>
);
// Chão: u esquerda→direita, v do fundo (0) para a frente (RD). Desenhado VISTO DE CIMA (planta).
export const Floor: React.FC<FaceProps> = ({ filter, children }) => (
  <div style={{ ...face, width: RW, height: RD, filter, transform: `${useCamT()} translate3d(${ROOM.X0}px, ${ROOM.FLOOR}px, ${-ROOM.DEPTH}px) rotateX(90deg)` }}>
    <FaceSvg w={RW} h={RD}>{children}</FaceSvg>
  </div>
);
// Chão de sangria: um chão liso muito mais largo, pintado ANTES de tudo (por baixo das paredes e do chão).
// Só se vê onde não há mais nada (cantos que aparecem nos planos inclinados, Dutch) — evita os cantos pretos.
export const FloorBleed: React.FC<{ color: string }> = ({ color }) => {
  const EXT = 2600, D = RD + 900;
  return (
    <div style={{ ...face, width: RW + 2 * EXT, height: D, transform: `${useCamT()} translate3d(${ROOM.X0 - EXT}px, ${ROOM.FLOOR + 2}px, ${-ROOM.DEPTH}px) rotateX(90deg)` }}>
      <FaceSvg w={RW + 2 * EXT} h={D}><rect width={RW + 2 * EXT} height={D} fill={color} /></FaceSvg>
    </div>
  );
};
(FloorBleed as unknown as { defaultProps: object }).defaultProps = { sortZ: FACE_LEVEL - 10 };

// Teto: u esquerda→direita, v do fundo para a frente
export const Ceiling: React.FC<FaceProps> = ({ filter, children }) => (
  <div style={{ ...face, width: RW, height: RD, filter, transform: `${useCamT()} translate3d(${ROOM.X0}px, ${ROOM.YTOP}px, ${-ROOM.DEPTH}px) rotateX(90deg)` }}>
    <FaceSvg w={RW} h={RD}>{children}</FaceSvg>
  </div>
);
// Parede esquerda: u da frente (0) para o fundo (RD), v de cima para baixo
export const LeftWall: React.FC<FaceProps> = ({ filter, children }) => (
  <div style={{ ...face, width: RD, height: RH, filter, transform: `${useCamT()} translate3d(${ROOM.X0}px, ${ROOM.YTOP}px, ${ROOM.FRONT}px) rotateY(90deg)` }}>
    <FaceSvg w={RD} h={RH}>{children}</FaceSvg>
  </div>
);
// Parede direita: u do fundo (0) para a frente (RD), v de cima para baixo
export const RightWall: React.FC<FaceProps> = ({ filter, children }) => (
  <div style={{ ...face, width: RD, height: RH, filter, transform: `${useCamT()} translate3d(${ROOM.X1}px, ${ROOM.YTOP}px, ${-ROOM.DEPTH}px) rotateY(-90deg)` }}>
    <FaceSvg w={RD} h={RH}>{children}</FaceSvg>
  </div>
);

/** Adereço em pé (recorte) com a base no chão, centrado em x, à profundidade z (negativo = longe). */
export const Standee: React.FC<{ x: number; z: number; w: number; h: number; y?: number; ry?: number; filter?: string; opacity?: number; children: React.ReactNode }> = ({ x, z, w, h, y, ry = 0, filter, opacity, children }) => (
  <div style={{ ...face, width: w, height: h, filter, opacity,
                transform: `${useCamT()} translate3d(${x - w / 2}px, ${(y ?? ROOM.FLOOR) - h}px, ${z}px) translate(${w / 2}px, ${h}px) rotateY(${ry}deg) translate(${-w / 2}px, ${-h}px)` }}>
    <FaceSvg w={w} h={h}>{children}</FaceSvg>
  </div>
);

/** Plano deitado no chão (tapetes, sombras, poças), centrado em (x, z). */
export const FloorDecal: React.FC<{ x: number; z: number; w: number; d: number; filter?: string; opacity?: number; children: React.ReactNode }> = ({ x, z, w, d, filter, opacity, children }) => (
  <div style={{ ...face, width: w, height: d, filter, opacity,
                transform: `${useCamT()} translate3d(${x - w / 2}px, ${ROOM.FLOOR - 1}px, ${z - d / 2}px) rotateX(90deg)` }}>
    <FaceSvg w={w} h={d}>{children}</FaceSvg>
  </div>
);

/** Partícula/objeto solto no ar (pó, pipocas, confettis) — sempre virado para a câmara. */
export const Mote: React.FC<{ x: number; y: number; z: number; size: number; children: React.ReactNode; rot?: number }> = ({ x, y, z, size, rot = 0, children }) => (
  <div style={{ ...face, width: size, height: size, transform: `${useCamT()} translate3d(${x - size / 2}px, ${y - size / 2}px, ${z}px) rotateZ(${rot}deg)` }}>
    <FaceSvg w={size} h={size}>{children}</FaceSvg>
  </div>
);
