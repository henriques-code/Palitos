import { biblioteca } from "./biblioteca";
import { campeonato } from "./campeonato";
import { casa_avo, casa_avo_b } from "./casa_avo";
import { cinema } from "./cinema";
import type { SceneDef } from "./common";

// Cenários construídos (o ecossistema completo de 100 locais está em ../library/scenes_catalog.ts)
export const SCENES: Record<string, SceneDef> = { biblioteca, cinema, campeonato, casa_avo, casa_avo_b };

for (const s of Object.values(SCENES)) {
  if (s.layers.length < 4) throw new Error(`cenário ${s.id} com ${s.layers.length} camadas (mínimo 4)`);
}
