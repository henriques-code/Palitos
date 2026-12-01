# WINNERS REPORT — Palitoons

> Gerado automaticamente pelo Growth Director · 2026-11-29 · **3 episódios na base** (2 publicados).
> Notas do PCE = modelo do motor (PRI). Dados reais = leituras das plataformas. Nada é inventado: o que não existe aparece como "sem dado".

⚠️ **Amostra pequena (n = 3).** Tudo o que se segue são **hipóteses**, não conclusões. A confiança só sobe para "média" com ≥ 5 episódios por categoria.

## Os 3 indicadores

| Episódio | Viral Potential | Story Strength | Production Quality |
|---|---|---|---|
| **S0006** StickBot got me 1M views | 87 | 98 | 80 |
| **S0005** The quietest exam ever | 91 | 94 | 92 |
| **S0003** Self-checkout vs. Matchy | 55 | 34 | 60 |

_Tudo o que vem a seguir é detalhe interno do motor (para o Growth Director e para diagnóstico)._

## 1. Episódios mais fortes (detalhe interno)

| # | Episódio | Estado | PRI | Hook | Curiosity | Retention | Payoff | Rewatch | Emotion | Quality | Veto da história |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **S0006** StickBot got me 1M views | published | **93** | 95 | 100 | 80 | 100 | 87 | 100 | 100 | não |
| 2 | **S0005** The quietest exam ever | produced | **92** | 95 | 100 | 98 | 86 | 74 | 100 | 100 | não |
| 3 | **S0003** Self-checkout vs. Matchy | published | **73** | 71 | 78 | 91 | 88 | 29 | 78 | 30 | ⛔ sim |

**Dados reais (última leitura por plataforma):**

| Episódio | YouTube | Instagram | TikTok | Facebook | Data |
|---|---|---|---|---|---|
| S0006 | 1176 | sem dado | 32 | sem dado | 2026-11-23, 2026-11-26 |
| S0005 | sem dado | sem dado | sem dado | sem dado | — |
| S0003 | 227 | 504 | 124 | sem dado | 2026-11-23, 2026-11-26 |

Episódios com % visto ou duração média real: **2**. Ainda não é possível validar o PRI contra a retenção real.

## 2. Audience Director: onde se ganha e onde se perde

| Episódio | 0–2 s | 2–5 s | 5–10 s | Recompensa final | Atenção ao fim (modelo) |
|---|---|---|---|---|---|
| S0006 | 94 | 83 | 85 | 94 | 58 |
| S0005 | 96 | 99 | 97 | 80 | 72 |
| S0003 | 75 | 89 | 77 | 58 | 52 |

**Riscos de abandono mais frequentes (Early Exit Detector):**

- **payoff cedo**: 2 de 3 episódios (S0003, S0005)
- **1.º segundo parado**: 2 de 3 episódios (S0005, S0006)
- **imagem parada**: 2 de 3 episódios (S0005, S0006)
- **sem rosto no fotograma 0**: 1 de 3 episódios (S0003)
- **duração**: 1 de 3 episódios (S0003)
- **cartão final parado**: 1 de 3 episódios (S0003)

## 3. Elementos comuns

**Mais fortes** = PRI ≥ 80. Comparação **mais fortes** (S0006, S0005) vs **restantes** (S0003), e média do PRI por categoria.

| Atributo | Categoria | n | PRI médio | Nos mais fortes |
|---|---|---|---|---|
| tipo de gancho | `demand_impossible` | 1 | 93 | ✅ |
| tipo de gancho | `stakes_rule` | 1 | 92 | ✅ |
| tipo de gancho | `conflict_object` | 1 | 73 |  |
| dispositivo de curiosidade | `counter` | 1 | 93 | ✅ |
| dispositivo de curiosidade | `timer` | 1 | 92 | ✅ |
| dispositivo de curiosidade | `none` | 1 | 73 |  |
| tipo de twist | `reveal_recontextualize` | 1 | 93 | ✅ |
| tipo de twist | `false_victory` | 1 | 92 | ✅ |
| tipo de twist | `reversal_third_party` | 1 | 73 |  |
| tipo de final | `in_world_cta` | 1 | 93 | ✅ |
| tipo de final | `loop_reset` | 1 | 92 | ✅ |
| tipo de final | `static_end_card` | 1 | 73 |  |
| rosto no fotograma 0 | `sim` | 2 | 92 | ✅ |
| rosto no fotograma 0 | `não` | 1 | 73 |  |
| duração | `15–19 s` | 2 | 92 | ✅ |
| duração | `> 22 s (fora da regra)` | 1 | 73 |  |
| cortes secos | `0` | 2 | 92 | ✅ |
| cortes secos | `≥ 1` | 1 | 73 |  |
| dispositivo de progresso visível | `sim` | 2 | 92 | ✅ |
| dispositivo de progresso visível | `não` | 1 | 73 |  |
| cartão final parado | `não` | 2 | 92 | ✅ |
| cartão final parado | `sim` | 1 | 73 |  |

**Partilhado por todos os mais fortes:** rosto no fotograma 0 = `sim`; duração = `15–19 s`; cortes secos = `0`; dispositivo de progresso visível = `sim`; cartão final parado = `não`

## 4. Tendências

| Episódio (ordem) | PRI | Duração | Palavras | Cortes secos | Tempo parado máx. |
|---|---|---|---|---|---|
| S0003 | 73 | 28.7 s | 45 | 12 | 1.0 s |
| S0005 | 92 | 18.5 s | 21 | 0 | 1.5 s |
| S0006 | 93 | 18.4 s | 19 | 0 | 1.8 s |

Do primeiro ao último episódio da base, o PRI subiu 19 pontos (S0003 → S0006).

## 5. Hipóteses para os próximos episódios

**H1 — tipo de gancho:** os mais fortes têm `demand_impossible, stakes_rule`; os restantes `conflict_object` (diferença média de PRI: +19). Confiança: **fraca** (n por grupo = 1).
- Teste sugerido (muda só 1 variável): Mesma premissa, gancho diferente: `demand_impossible` vs `stakes_rule`

**H2 — dispositivo de curiosidade:** os mais fortes têm `counter, timer`; os restantes `none` (diferença média de PRI: +19). Confiança: **fraca** (n por grupo = 1).
- Teste sugerido (muda só 1 variável): Manter tudo igual e mudar só o dispositivo: um episódio com contador/temporizador visível vs. um sem

**H3 — tipo de twist:** os mais fortes têm `false_victory, reveal_recontextualize`; os restantes `reversal_third_party` (diferença média de PRI: +19). Confiança: **fraca** (n por grupo = 1).
- Teste sugerido (muda só 1 variável): Testar `reveal_recontextualize` (twist que muda o início) noutra dupla de personagens

**H4 — tipo de final:** os mais fortes têm `in_world_cta, loop_reset`; os restantes `static_end_card` (diferença média de PRI: +19). Confiança: **fraca** (n por grupo = 1).
- Teste sugerido (muda só 1 variável): Mesmo tipo de história, finais diferentes: `loop_reset` vs `in_world_cta`

**H5 — rosto no fotograma 0:** os mais fortes têm `sim`; os restantes `não` (diferença média de PRI: +19). Confiança: **fraca** (n por grupo = 1).
- Teste sugerido (muda só 1 variável): Confirmar com dados reais: abrir sempre com rosto + conflito no fotograma 0

**H6 — duração:** os mais fortes têm `15–19 s`; os restantes `> 22 s (fora da regra)` (diferença média de PRI: +19). Confiança: **fraca** (n por grupo = 1).
- Teste sugerido (muda só 1 variável): Duas versões do mesmo episódio: 16 s vs 19 s (Trial Reel no Instagram, se disponível)

**H7 — cortes secos:** os mais fortes têm `0`; os restantes `≥ 1` (diferença média de PRI: +19). Confiança: **fraca** (n por grupo = 1).
- Teste sugerido (muda só 1 variável): Cortes entre planos permitidos (OK cortes, 29/11): medir se mais cortes = mais retenção real

**H8 — dispositivo de progresso visível:** os mais fortes têm `sim`; os restantes `não` (diferença média de PRI: +19). Confiança: **fraca** (n por grupo = 1).
- Teste sugerido (muda só 1 variável): Próximos 2 episódios com contador/temporizador visível; medir a janela 2–5 s e a retenção real

**H9 — cartão final parado:** os mais fortes têm `não`; os restantes `sim` (diferença média de PRI: +19). Confiança: **fraca** (n por grupo = 1).
- Teste sugerido (muda só 1 variável): Nunca mais cartão final parado; comparar a retenção dos últimos 3 s

⚠️ **Hipóteses misturadas:** o grupo mais fraco difere em várias coisas ao mesmo tempo, por isso ainda não se sabe qual delas pesa mais. Só testes que mudam **uma variável de cada vez** as separam.

**Ponto mais fraco da base:** `rewatch` (média 64). É o primeiro sítio onde um teste pode dar mais ganho.

---
Regenerar: `python -m pce learn <ID>` depois de cada episódio · `python -m pce winners` para este relatório.
