// Biblioteca de iluminação do Palitoons Cinematic Engine (v2.0-R).
// Valores em fração (0–1). Aplicados assim:
//   key        → brilho e saturação das personagens (luz principal)
//   rim        → contorno de luz atrás das personagens (separa do fundo)
//   shadow     → opacidade da sombra de contacto + sombra projetada no chão
//   background → brilho do cenário (fundo ligeiramente mais escuro que as personagens)
//   saturation → cor (cores saturadas na comédia)
//   grade      → filtro de cor por cima de tudo (ambiente) · vignette → foco no centro
export type Light = {
  name: string;
  key: number; rim: number; shadow: number; background: number;
  saturation: number; rimColor: string; grade: string; gradeOpacity: number;
  vignette: number; shadowColor: string; mood: string[];
  flicker?: number;                 // oscilação da luz (cinema: luz do ecrã)
  spot?: boolean;                   // foco de palco sobre as personagens
};

export const LIGHTS: Record<string, Light> = {
  LIGHT_COMEDY: {
    name: "LIGHT_COMEDY", key: 0.75, rim: 0.35, shadow: 0.2, background: 0.9, saturation: 1.18,
    rimColor: "255,246,214", grade: "#FFE7B8", gradeOpacity: 0.06, vignette: 0.22, shadowColor: "40,24,10",
    mood: ["Brilhante", "Colorido", "Alegre"],
  },
  LIGHT_CINEMA: {
    name: "LIGHT_CINEMA", key: 0.62, rim: 0.55, shadow: 0.32, background: 0.5, saturation: 1.1,
    rimColor: "140,200,255", grade: "#2B3A8C", gradeOpacity: 0.14, vignette: 0.45, shadowColor: "6,8,20",
    mood: ["Escuro", "Luz do ecrã", "Tensão"], flicker: 0.08,
  },
  LIGHT_SPOTLIGHT: {
    name: "LIGHT_SPOTLIGHT", key: 0.9, rim: 0.5, shadow: 0.35, background: 0.55, saturation: 1.2,
    rimColor: "255,220,150", grade: "#6B2BB8", gradeOpacity: 0.08, vignette: 0.4, shadowColor: "20,6,30",
    mood: ["Palco", "Expectativa", "Herói"], spot: true,
  },
  LIGHT_TENSION: {
    name: "LIGHT_TENSION", key: 0.6, rim: 0.4, shadow: 0.4, background: 0.6, saturation: 0.95,
    rimColor: "255,90,80", grade: "#3A0F12", gradeOpacity: 0.12, vignette: 0.5, shadowColor: "20,0,0",
    mood: ["Tenso", "Contraste", "Ameaça"],
  },
  LIGHT_NIGHT: {
    name: "LIGHT_NIGHT", key: 0.55, rim: 0.45, shadow: 0.3, background: 0.45, saturation: 0.9,
    rimColor: "150,180,255", grade: "#1A2550", gradeOpacity: 0.2, vignette: 0.5, shadowColor: "0,0,20",
    mood: ["Noite", "Mistério"],
  },
  LIGHT_SUNSET: {
    name: "LIGHT_SUNSET", key: 0.78, rim: 0.6, shadow: 0.28, background: 0.85, saturation: 1.2,
    rimColor: "255,170,90", grade: "#FF8A3D", gradeOpacity: 0.1, vignette: 0.3, shadowColor: "60,20,0",
    mood: ["Quente", "Nostalgia", "Final feliz"],
  },
  LIGHT_HORROR: {
    name: "LIGHT_HORROR", key: 0.5, rim: 0.7, shadow: 0.5, background: 0.35, saturation: 0.8,
    rimColor: "120,255,160", grade: "#0B2A12", gradeOpacity: 0.18, vignette: 0.65, shadowColor: "0,10,0",
    mood: ["Medo", "Suspense"], flicker: 0.12,
  },
};

/** Filtro CSS das personagens: luz principal + contorno de luz (rim) dos dois lados. */
export const characterFilter = (l: Light, flick = 0) => {
  const b = 0.78 + 0.3 * l.key + flick;
  const a = l.rim.toFixed(2);
  return `brightness(${b.toFixed(3)}) saturate(${l.saturation}) drop-shadow(-5px -2px 0 rgba(${l.rimColor},${a})) drop-shadow(5px -2px 0 rgba(${l.rimColor},${(l.rim * 0.6).toFixed(2)}))`;
};

/** Filtro CSS do cenário: fundo mais escuro, foco (desfocagem) nos planos fechados. */
export const setFilter = (l: Light, blurPx: number, flick = 0) =>
  `brightness(${(l.background + flick).toFixed(3)}) saturate(${(l.saturation * 0.95).toFixed(2)})${blurPx > 0.1 ? ` blur(${blurPx.toFixed(1)}px)` : ""}`;
