# Biblioteca de sons do Palitoons

409 sons ativos (mais 9 rejeitados pelo João em `_rejeitados/`), todos seguros para vídeos monetizados (atualizado a 20/11/2026).

- **Kenney (CC0 1.0, domínio público):** 332 sons de portas, vidros, passos, impactos, objetos e interface/telemóvel. Sem atribuição obrigatória.
- **cartoon/ (24 sons sintetizados):** criados em código por `codigo/sintetizar_cartoon.py`. Direitos 100% do Palitoons.
- **Freesound (53 sons ativos, só CC0 1.0; 9 rejeitados a 20/11):** pré-visualizações HQ descarregadas pela API com `codigo/freesound_baixar.py`, em lotes curtos escolhidos a dedo (os termos da API proíbem descargas em massa). Pastas novas: risos, multidao, campainhas, ambiente_escritorio, ambiente_cozinha. Os originais, antes da correção de volume, estão em `_originais_freesound/` (fora do Git).
- `sons_licencas.csv`: fonte, autor, licença e link de cada ficheiro (prova em caso de reclamação).
- **Formato:** WAV 44,1 kHz mono 16-bit, pico a −3 dBFS. O volume final é acertado no master (−14 LUFS).

**Regras:** só entram sons CC0, criados por nós ou com licença comercial verificada e registada no CSV. Nunca sons de desenhos clássicos (Looney Tunes, Hanna-Barbera…) nem sons em tendência do TikTok. Sons rejeitados vão para `_rejeitados/` e a linha do CSV é atualizada.
