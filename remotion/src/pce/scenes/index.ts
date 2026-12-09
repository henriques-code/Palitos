import { biblioteca } from "./biblioteca";
import { campeonato } from "./campeonato";
import { casa_avo, casa_avo_b } from "./casa_avo";
import { cinema } from "./cinema";
import { casa_matchy_sala } from "./casa_matchy_sala";
import { parque_campismo } from "./parque_campismo";
import { bombeiros } from "./bombeiros";
import { cozinha } from "./cozinha";
import { fundo_mar } from "./fundo_mar";
import type { SceneDef } from "./common";

// Cenários construídos (o ecossistema completo de 100 locais está em ../library/scenes_catalog.ts)
export const SCENES: Record<string, SceneDef> = { biblioteca, cinema, campeonato, casa_avo, casa_avo_b, casa_matchy_sala, parque_campismo, bombeiros, cozinha, fundo_mar };

for (const s of Object.values(SCENES)) {
  if (s.layers.length < 4) throw new Error(`cenário ${s.id} com ${s.layers.length} camadas (mínimo 4)`);
}

// ── procedurais (rascunhos por aprovar, gerados do catálogo: gen/gerar_cenarios.py) — NÃO substituem os construídos à mão
import { PROCEDURAL } from "./procedural";
for (const [id, def] of Object.entries(PROCEDURAL)) {
  if (!(id in SCENES)) SCENES[id] = def;
  if (SCENES[id].layers.length < 4) throw new Error(`cenário ${id} com ${SCENES[id].layers.length} camadas (mínimo 4)`);
}
