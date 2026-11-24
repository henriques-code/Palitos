# S04 — "Never bet against Grandpa"

- **Estado:** AGENDADO a 23/11/2026 (OK do João: "S04 Grandpa" + "Todas", via questionário, 23/11/2026).
- **OK de produção:** "OK motor S04" (João, 22/11/2026). Ideia do Viral Radar de 22/11 (padrão "truque que vence a aposta").
- **Elenco:** Grandpa Stick (bm_lewis, voz aprovada) e Matchy (am_fenrir, voz aprovada). Cenário: sala (noite, luz da TV).
- **Código:** `codigo/short04_bet.py` (HOOK=A ou B).

## Guião (EN / PT)
| Tempo (A) | Quem | Fala EN | PT |
|---|---|---|---|
| 0,0 | Grandpa Stick | Ten bucks says I make you explode... without one word. | Aposto 10 paus que te faço explodir... sem dizer uma palavra. |
| 4,3 | Matchy | Ha! Nothing makes me mad. Deal! | Ah! Nada me irrita. Combinado! |
| 6,1 | — | (o Avô come as batatas do Matchy: CRUNCH) | |
| 7,6 | — | (lambe os dedos e limpa-os ao comando do Matchy: SQUEAK) | |
| 9,7 | Matchy | THAT'S. MY. CONTROLLER! | ESSE. É. O MEU. COMANDO! |
| 11,1 | — | KA-BOOM | |
| 11,7 | Grandpa Stick | Double or nothing? | Dobro ou nada? |
| 13,6 | Matchy | ...deal. | ...combinado. |
| 14,3 | CTA | GRANDPA'S BETS · FOLLOW for Grandpa's next bet | |

## Ganchos (teste A/B — Trial Reels)
- **A:** o Avô lança a aposta no fotograma 1 (fala a 0,03 s). 15,63 s.
- **B:** flash-forward de 0,9 s da explosão com "HOW GRANDPA WON $10" + rebobinar "◀◀ 10s EARLIER", depois o mesmo episódio. 16,53 s.

## QC (ffprobe, loudnorm, silencedetect, Whisper)
| | A | B |
|---|---|---|
| Formato | 1080×1920, 30 fps | 1080×1920, 30 fps |
| Duração | 15,63 s | 16,53 s |
| Volume | −12,24 LUFS | −11,99 LUFS |
| Pico | −2,15 dBTP | −1,49 dBTP |
| Silêncios > 0,7 s | 0 | 0 |
| Whisper | 5/5 falas certas ("Doubled or nothing" ≈ "Double or nothing") | 5/5 |

## Scores
- Nota viral: 9/10 (gancho 9, identificação 8, surpresa 9, partilha 8).
- Palitoons Score: Viral 9×4 + Originalidade 8×2 + Série 9×2 + Adequação 10×2 = **90/100 — APROVADA**.

## Títulos (≤ 50)
1. **Never bet against Grandpa 👴💸** (recomendado: simples, promete conflito, abre a série "Grandpa's Bets")
2. Grandpa's $10 bet 👴
3. He said nothing makes him mad 🔥

## Capas
- A — Grandpa com brilho nos óculos, "$10 BET / never bet against Grandpa" (recomendada: não revela a punchline).
- B — Matchy furioso, "STAY CALM / for 10 bucks?".

## Publicação (com OK)
- YouTube 21:00 (gancho A) · Instagram + Facebook 22:00 (A; IG como Trial Reel, B como Trial Reel às 22:30) · TikTok 23:00 (A).
- Hashtags: #stickman #animation #palitoons #grandpa #comedy · comentário a fixar: "Would YOU take Grandpa's bet? 👴💸"
- Rótulo IA: YouTube Não; Instagram, Facebook e TikTok ligado.

## Conformidade para monetização
- Guião, cenas e falas originais; nada copiado de outros criadores (só o padrão "aposta ganha por truque").
- Sons: síntese em código + biblioteca PALITOS\sons (CC0, registados em sons_licencas.csv). Sem música com direitos.
- Vozes Kokoro (Apache-2.0), lip sync Rhubarb (MIT). Público 13–34, não é para crianças.

## Agendamento (23/11/2026, hora de Lisboa)
- YouTube: agendado 23/11 21:00 — https://youtube.com/shorts/59I7b1dunQ8 (título "Never bet against Grandpa 👴💸 #shorts", capa A, legendas EN, IA = Não).
- Instagram + Facebook (MBS): gancho A agendado 23/11 22:00 nas duas contas (capa A). O MBS não oferece Trial Reel nem rótulo de IA.
- Gancho B (Trial 22:30): CANCELADO. Nem o MBS nem o Instagram web têm Trial nem agendamento; publicar B como Reel normal repetiria o episódio aos seguidores. Teste A/B fica para o próximo episódio pela app.
- TikTok Studio: gancho A agendado 23/11 23:00, rótulo IA ligado, verificação leve ligada, capa A, 5 hashtags.
- Comentário fixado no YouTube: publicar depois das 21:00 ("Would YOU take Grandpa's bet? 👴💸").

## CANCELADO (23/11/2026, ~17:45 UTC)
- A pedido do João ("Todas, apagar tudo"): vídeo do YouTube 59I7b1dunQ8 eliminado; Reels agendados do Instagram e Facebook eliminados no MBS; publicação agendada do TikTok eliminada.
- Verificações das 21:05, 22:10 e 23:05 canceladas. Os ficheiros MP4 continuam no PC.
