# S07 — "If you laugh, Matchy explodes 🔥" — metadados

## Versões
- **v1 (P2, 24/11):** sala do Matchy. Rejeitada pelo João ("mau, não gostei"): bonecos parados (de frente e na mesma pose), aspeto fraco, cenário repetido.
- **v2 (24/11):** cenário novo **elevador** (escolhido pelo João). Gus entra pelas portas do fundo, de perfil e a andar, com profundidade; Matchy vira-se de lado no "Not. Funny."; Gus agacha-se para apanhar o telemóvel; Gus de costas a olhar para o mostrador no "pip"; Matchy em bicos de pés a aguentar-se e depois dobrado a rir ("HA!" no ecrã); a luz pisca com a bufa-trompete e com o BOOM; o mostrador do andar passa a "?" depois da explosão; as portas reabrem no CTA (loop). Mais um som: "ding" sintetizado em código, quando as portas abrem (numa pausa, sem tapar falas).
- Código: `codigo/short07_v2_elevador.py` (base: short07_laugh.py + rig/rig_plus/rig2, sem mudar o modelo).

- **v3 (24/11):** pedido do João "têm de chegar 8.5/9, surpreende-me". Cortada a fala "This is my calm face" (o Gus entra aos ~2,4 s em vez de 4,5 s). **Surpresa nova:** a bufa-trompete dispara o elevador como um foguetão — o mostrador sobe de 3 para 99, as personagens ficam esmagadas pela força G, há linhas de velocidade e o elevador abana. No fim, as portas abrem para o céu (andar 99). Riso mudado para "Ha ha ha ha!" (sem o "Pfft", que a voz não dizia bem). Onomatopeias por cima das personagens.
- QC v3: 1080×1920, 30 fps, **16,40 s**, **−12,28 LUFS**, pico **−1,25 dBTP**, 0 silêncios > 0,7 s. Whisper confere as falas; o riso não é transcrito (o Whisper ignora risos), mas está no áudio a −2,5 dB de pico e na legenda "HA HA HA HA!".

## QC v2
- 1080×1920, 30 fps, **18,27 s** · **−12,07 LUFS**, pico **−1,23 dBTP** · 0 silêncios > 0,7 s
- Whisper: "You. If you laugh, I explode. This is my calm face." / "Nobody panic." / "Not. Funny." / "Excuse me." / "...ha ha ha ha." / "That one doesn't count." (o "Pfft" não é palavra, por isso o Whisper não o lê)
- Corpo inteiro (~26% da altura), nada cortado, zoom ≤ 5%, nada importante em x > 940 nem y > 1600
- Poses: Matchy (a apontar, mãos na cintura, de perfil, punhos, bicos de pés, dobrado a rir); Gus (a andar de perfil, de frente, agachado, de costas, a acenar)
- Sem música. Sons: fs445998_fart_1, chama_acende, fs398284_whoopee_cushion, fs26793_little_parp (×1,45), pop (CC0/próprios, em sons_licencas.csv), ding e boom sintetizados em código.
- Gancho A (fotograma 0: Matchy de corpo inteiro a apontar + chama). Sem gancho B (só se for Trial Reel na app).

## Títulos
1. **If you laugh, Matchy explodes 🔥** (preferido)
2. Fart-powered elevator 🚀
3. Don't laugh in the elevator 🔥

## Pacote por plataforma
- **YouTube:** "If you laugh, Matchy explodes 🔥 #shorts" · descrição: "One rule in this elevator: don't laugh. 🔥 Follow @PalitoonsTV for more stickman chaos! #stickman #animation #trynottolaugh #comedy #funny #palitoons" · comentário fixado: "Be honest: did you laugh? YES or NO 👇" · Conteúdo alterado = Não · não é para crianças.
- **Instagram/Facebook:** legenda igual à descrição; capa B; rótulo IA ligado.
- **TikTok:** "If you laugh, Matchy explodes 🔥 Did you laugh? 👇 #stickman #animation #trynottolaugh #comedy #funny"; capa B; rótulo IA ligado.
- Capas: A "DON'T LAUGH / trapped in an elevator" · **B "1 LAUGH = BOOM / elevator edition" (recomendada)**.

## Conformidade para monetização
Guião, cenário (elevador, novo) e piadas originais; vozes Kokoro (Apache-2.0), lip sync Rhubarb (MIT), sons CC0/próprios registados; sem música com direitos; rótulo IA no TikTok/Instagram; não é para crianças.

## Estado
v3 **à espera do OK do João** (P3). Não publicado. (v2 substituída.)
