"""PALITOONS CHARACTER POSE EXPANSION SYSTEM (v2.0-R) — biblioteca universal de poses.

Uma pose NUNCA pertence a uma personagem: serve para todo o elenco (Matchy/Fósforo, Olive, Grandpa,
Gus, StickBot, Lagzilla, Lexi, vilões e personagens futuras). No YAML: `pose: {gus: sentado_frustrado}`.

Cada pose = braços (esq., dir.) + pernas + expressão sugerida + inclinação/rotação do corpo + altura.
Usa só peças que o rig aprovado já desenha (regra 22). Vistas:
  frente  ✅ pronta no PCE · ≈ aproximada (peça mais próxima) · 🔧 precisa de peça nova
  perfil / costas: o rig2 já tem vistas de lado e de costas para algumas poses (por ligar ao PCE)
  3/4: não existe no rig → 🎨 desenho novo (v2.x, com aprovação)
Prioridade: P0 essencial · P1 importante · P2 avançada. Reutilização: alta/média/baixa.
"""
from __future__ import annotations

import json
import os
from dataclasses import dataclass, asdict, field

RIG_ARMS = {"belly", "both_up", "cane", "clench", "cross", "down", "facepalm", "fist_up", "front", "hip", "hips", "hold",
            "nose", "point", "run_b", "run_f", "selfie", "shrug", "talk", "think", "wave", "write"}
RIG_LEGS = {"crouch", "jump", "kick", "sit_front", "stand", "stand_k"}
RIG2_SIDE = {"sentado", "andar", "correr", "lado"}          # o rig2 tem estas famílias de perfil


@dataclass
class Pose:
    id: str
    nome: str
    categoria: str
    descricao: str
    arms: tuple = ("down", "down")
    legs: str = "stand"
    expr: str | None = None
    tilt: float = 0.0          # inclinação (graus) somada à vida
    rot: float = 0.0           # rotação do corpo inteiro (deitado = ±90)
    dy: float = 0.0            # altura (px; negativo = sobe)
    emocoes: list = field(default_factory=list)
    reutilizacao: str = "alta"
    prioridade: str = "P1"
    familia_rig2: str | None = None
    aproximada: str | None = None   # o que falta para ficar perfeita

    def vistas(self) -> dict:
        ok = set(self.arms) <= RIG_ARMS and self.legs in RIG_LEGS
        frente = "≈" if (ok and self.aproximada) else ("✅" if ok else "🔧")
        perfil = "🔧 rig2 (por ligar)" if self.familia_rig2 in RIG2_SIDE else "🎨"
        costas = "🔧 rig2 (por ligar)" if (self.legs in ("stand", "jump") and not self.rot) else "🎨"
        return {"frente": frente, "perfil": perfil, "tres_quartos": "🎨", "costas": costas}


def P(id, nome, cat, desc, arms=("down", "down"), legs="stand", expr=None, emo=(), prio="P1", reuse="alta", **kw):
    return Pose(id, nome, cat, desc, tuple(arms), legs, expr, emocoes=list(emo), prioridade=prio, reutilizacao=reuse, **kw)


B, S, D, J, C, SA, Q, CO, E, CI, I = ("1 Base", "2 Sentado", "3 Deitado", "4 Joelhos", "5 Corrida", "6 Saltos", "7 Quedas",
                                       "8 Comédia", "9 Emoções fortes", "10 Cinemáticas", "11 Interação")

POSES: list[Pose] = [
    # ───────────────────────── 1 BASE (14)
    P("em_pe_neutro", "Em pé neutro", B, "Peso nos dois pés, braços soltos", emo=["neutral"], prio="P0", familia_rig2="lado"),
    P("em_pe_relaxado", "Em pé relaxado", B, "Ligeiramente inclinado, uma mão na anca", ("down", "hip"), tilt=-3, emo=["happy", "deadpan"], prio="P0"),
    P("em_pe_confiante", "Em pé confiante", B, "Peito para fora, mãos na cintura", ("hips", "hips"), tilt=-4, expr="proud", emo=["proud", "smug", "determined"], prio="P0"),
    P("em_pe_assustado", "Em pé assustado", B, "Encolhido, mãos à frente", ("front", "front"), legs="stand_k", tilt=4, expr="scared", emo=["scared", "nervous"], prio="P0"),
    P("em_pe_cansado", "Em pé cansado", B, "Ombros caídos, curvado para a frente", ("down", "down"), tilt=7, dy=12, expr="sleepy", emo=["sleepy", "bored", "defeated"], prio="P0"),
    P("em_pe_nervoso", "Em pé nervoso", B, "Mãos agarradas, joelhos juntos", ("clench", "clench"), legs="stand_k", expr="nervous", emo=["nervous", "guilty"], prio="P0"),
    P("bracos_cruzados", "Braços cruzados", B, "Clássico de desconfiança/impaciência", ("cross", "cross"), expr="annoyed", emo=["annoyed", "suspicious", "unimpressed"], prio="P0"),
    P("maos_cintura", "Mãos na cintura", B, "Postura de exigência", ("hips", "hips"), expr="angry", emo=["angry", "determined"], prio="P0"),
    P("apontar", "Apontar", B, "Braço esticado a apontar", ("down", "point"), emo=["surprised", "angry", "laughing"], prio="P0"),
    P("encolher_ombros", "Encolher os ombros", B, "Não sei / tanto faz", ("shrug", "shrug"), expr="awkward_smile", emo=["awkward_smile", "innocent"], prio="P0"),
    P("acenar", "Acenar", B, "Olá / adeus", ("down", "wave"), expr="happy", emo=["happy", "excited"], prio="P0"),
    P("a_pensar", "A pensar", B, "Mão no queixo", ("think", "down"), expr="thinking", emo=["thinking", "curious", "scheming"], prio="P0"),
    P("bater_pe", "Bater o pé (impaciente)", B, "Peso numa perna, braços cruzados", ("cross", "cross"), legs="kick", expr="annoyed", emo=["annoyed", "grumpy"], prio="P1", aproximada="ciclo do pé a bater"),
    P("esconder_algo", "Esconder algo atrás das costas", B, "Mãos atrás, sorriso inocente", ("hip", "hip"), expr="innocent", emo=["innocent", "guilty"], prio="P1", aproximada="braços atrás das costas"),
    # ───────────────────────── 2 SENTADO (15)
    P("sentado_normal", "Sentado normal", S, "Sentado de frente, mãos nos joelhos", ("down", "down"), "sit_front", emo=["neutral"], prio="P0", familia_rig2="sentado"),
    P("sentado_descontraido", "Sentado descontraído", S, "Recostado, mão atrás da cabeça", ("hip", "think"), "sit_front", tilt=-6, expr="smug", emo=["smug", "happy"], prio="P0", familia_rig2="sentado"),
    P("sentado_concentrado", "Sentado concentrado", S, "Curvado para a frente, focado", ("front", "front"), "sit_front", tilt=6, expr="determined", emo=["determined", "thinking"], prio="P0", familia_rig2="sentado"),
    P("sentado_computador", "Sentado ao computador", S, "Mãos a escrever à frente", ("front", "write"), "sit_front", tilt=4, emo=["determined", "bored"], prio="P0", familia_rig2="sentado"),
    P("sentado_jogar", "Sentado a jogar", S, "Comando à frente, polegares a mexer", ("front", "front"), "sit_front", tilt=5, expr="determined", emo=["determined", "furious", "excited"], prio="P0", familia_rig2="sentado"),
    P("sentado_estudar", "Sentado a estudar", S, "Livro à frente, mão a escrever", ("hold", "write"), "sit_front", tilt=5, expr="thinking", emo=["thinking", "bored", "sleepy"], prio="P0", familia_rig2="sentado"),
    P("sentado_frustrado", "Sentado frustrado", S, "Mãos na cara", ("facepalm", "facepalm"), "sit_front", tilt=6, expr="frustrated", emo=["frustrated", "sobbing"], prio="P0", familia_rig2="sentado"),
    P("sentado_derrotado", "Sentado derrotado", S, "Curvado, braços pendurados", ("down", "down"), "sit_front", tilt=10, dy=10, expr="defeated", emo=["defeated", "sad"], prio="P0", familia_rig2="sentado"),
    P("sentado_a_rir", "Sentado a rir", S, "Inclinado para trás, mão na barriga", ("belly", "belly"), "sit_front", tilt=-8, expr="laughing", emo=["laughing", "giggle"], prio="P0", familia_rig2="sentado"),
    P("sentado_chao_pernas_cruzadas", "Sentado no chão (pernas cruzadas)", S, "No chão, à índio", ("down", "down"), "crouch", dy=60, emo=["happy", "bored"], prio="P1", aproximada="pernas cruzadas"),
    P("sentado_cadeira_contrario", "Sentado na cadeira ao contrário", S, "Braços no encosto, ar de 'deixa-me explicar'", ("cross", "cross"), "sit_front", expr="scheming", emo=["scheming", "smug"], prio="P2", aproximada="cadeira à frente"),
    P("sentado_a_dormir", "Sentado a dormir", S, "Cabeça caída, zZz", ("down", "down"), "sit_front", tilt=12, expr="sleepy", emo=["sleepy"], prio="P1", familia_rig2="sentado"),
    P("sentado_a_comer", "Sentado a comer", S, "Comida à boca", ("down", "nose"), "sit_front", expr="happy", emo=["happy", "joyful"], prio="P1", familia_rig2="sentado"),
    P("sentado_sofa", "Sentado no sofá (afundado)", S, "Afundado, braços abertos", ("hip", "hip"), "sit_front", dy=25, tilt=-5, expr="bored", emo=["bored", "sleepy", "smug"], prio="P1", familia_rig2="sentado"),
    P("sentado_selfie", "Sentado a fazer selfie", S, "Telemóvel no ar", ("down", "selfie"), "sit_front", expr="happy", emo=["happy", "smug"], prio="P1", familia_rig2="sentado"),
    # ───────────────────────── 3 DEITADO (12)
    P("deitado_costas", "Deitado de costas", D, "Corpo no chão, cara para cima", rot=-90, dy=0, expr="neutral", emo=["neutral", "sleepy"], prio="P0", reuse="média"),
    P("deitado_barriga_cima", "Deitado de barriga para cima (braços abertos)", D, "Esticado, braços abertos", ("both_up", "both_up"), rot=-90, expr="joyful", emo=["joyful", "defeated"], prio="P1", reuse="média"),
    P("deitado_lado_esq", "Deitado de lado (esquerdo)", D, "Apoiado no cotovelo esquerdo", ("think", "down"), rot=-80, expr="smug", emo=["smug", "bored"], prio="P1", reuse="média"),
    P("deitado_lado_dir", "Deitado de lado (direito)", D, "Apoiado no cotovelo direito", ("down", "think"), rot=80, expr="smug", emo=["smug", "bored"], prio="P1", reuse="média"),
    P("deitado_a_dormir", "Deitado a dormir", D, "Olhos fechados, respiração lenta", rot=-90, expr="sleepy", emo=["sleepy"], prio="P0", reuse="média"),
    P("deitado_inconsciente", "Deitado inconsciente (KO)", D, "Braços tortos, olhos em X", ("both_up", "down"), rot=-90, expr="defeated", emo=["defeated"], prio="P1", reuse="média", aproximada="olhos em espiral (🎨 dizzy)"),
    P("deitado_lesionado", "Deitado lesionado", D, "Agarrado à perna", ("clench", "front"), "crouch", rot=-85, expr="crying", emo=["crying", "sobbing"], prio="P2", reuse="baixa"),
    P("deitado_a_rir", "Deitado a rir", D, "A rebolar de rir no chão", ("belly", "belly"), rot=-90, expr="laughing", emo=["laughing"], prio="P1", reuse="média"),
    P("deitado_derretido", "Derretido no chão", D, "Desistiu da vida, braços esticados", ("both_up", "both_up"), rot=90, expr="defeated", emo=["defeated", "bored"], prio="P2", reuse="baixa"),
    P("deitado_telemovel", "Deitado a ver o telemóvel", D, "Telemóvel por cima da cara", ("down", "selfie"), rot=-90, expr="smug", emo=["smug", "bored"], prio="P1", reuse="média"),
    P("deitado_planear", "Deitado a olhar para o teto", D, "Mãos atrás da cabeça", ("think", "think"), rot=-90, expr="thinking", emo=["thinking", "scheming"], prio="P2", reuse="baixa"),
    P("deitado_drama", "Atirado ao chão (drama)", D, "Mão na testa, teatral", ("down", "facepalm"), rot=-90, expr="sobbing", emo=["sobbing", "defeated"], prio="P1", reuse="média"),
    # ───────────────────────── 4 JOELHOS (9)
    P("de_joelhos", "De joelhos", J, "Ajoelhado direito", ("down", "down"), "crouch", dy=40, emo=["neutral", "sad"], prio="P0", aproximada="perna de joelho dedicada"),
    P("a_implorar", "A implorar", J, "Mãos juntas para cima", ("both_up", "both_up"), "crouch", dy=40, expr="crying", emo=["crying", "sobbing"], prio="P0", aproximada="mãos juntas"),
    P("a_rezar", "A rezar", J, "Mãos juntas ao peito, olhos fechados", ("front", "front"), "crouch", dy=40, expr="nervous", emo=["nervous", "terrified"], prio="P1", aproximada="mãos juntas"),
    P("a_pedir_desculpa", "A pedir desculpa", J, "Vénia profunda", ("front", "front"), "crouch", dy=40, tilt=18, expr="guilty", emo=["guilty", "embarrassed"], prio="P0"),
    P("joelhos_derrotado", "Derrotado de joelhos", J, "Braços caídos, cabeça baixa", ("down", "down"), "crouch", dy=40, tilt=10, expr="defeated", emo=["defeated", "sobbing"], prio="P0"),
    P("joelhos_chocado", "Chocado de joelhos", J, "Mãos na cabeça, 'NÃÃÃO'", ("both_up", "both_up"), "crouch", dy=40, expr="shocked", emo=["shocked", "terrified"], prio="P0"),
    P("pedido_casamento", "Pedido (de joelho)", J, "Mão estendida com caixinha", ("down", "point"), "crouch", dy=30, expr="blushing", emo=["blushing", "nervous"], prio="P2", reuse="baixa"),
    P("joelhos_vitoria", "Vitória de joelhos", J, "Punhos para o céu", ("fist_up", "fist_up"), "crouch", dy=40, expr="joyful", emo=["joyful", "excited"], prio="P1"),
    P("a_procurar_chao", "A procurar no chão", J, "De gatas a procurar", ("front", "front"), "crouch", dy=60, tilt=25, expr="curious", emo=["curious", "nervous"], prio="P1"),
    # ───────────────────────── 5 CORRIDA (14) — ciclos: alternar A/B a cada 4 fotogramas
    P("corrida_normal_a", "Corrida normal (A)", C, "Ciclo: braço dir. à frente", ("run_b", "run_f"), "kick", tilt=6, emo=["determined"], prio="P0", familia_rig2="correr"),
    P("corrida_normal_b", "Corrida normal (B)", C, "Ciclo: braço esq. à frente", ("run_f", "run_b"), "stand_k", tilt=6, emo=["determined"], prio="P0", familia_rig2="correr"),
    P("corrida_rapida_a", "Corrida rápida (A)", C, "Mais inclinado", ("run_b", "run_f"), "kick", tilt=12, emo=["determined", "panicked"], prio="P0", familia_rig2="correr"),
    P("corrida_rapida_b", "Corrida rápida (B)", C, "Mais inclinado", ("run_f", "run_b"), "stand_k", tilt=12, emo=["determined", "panicked"], prio="P0", familia_rig2="correr"),
    P("sprint_a", "Sprint (A)", C, "Quase a voar, linhas de velocidade", ("run_b", "run_f"), "kick", tilt=18, dy=-10, emo=["determined"], prio="P1", familia_rig2="correr"),
    P("sprint_b", "Sprint (B)", C, "Quase a voar", ("run_f", "run_b"), "jump", tilt=18, dy=-20, emo=["determined"], prio="P1", familia_rig2="correr"),
    P("corrida_panico_a", "Corrida em pânico (A)", C, "Braços no ar, a gritar", ("both_up", "both_up"), "kick", tilt=4, expr="panicked", emo=["panicked", "terrified"], prio="P0", familia_rig2="correr"),
    P("corrida_panico_b", "Corrida em pânico (B)", C, "Braços no ar, a gritar", ("both_up", "both_up"), "stand_k", tilt=4, expr="panicked", emo=["panicked", "terrified"], prio="P0", familia_rig2="correr"),
    P("corrida_feliz_a", "Corrida feliz (A)", C, "Saltitante", ("wave", "down"), "kick", dy=-15, expr="joyful", emo=["joyful", "excited"], prio="P1", familia_rig2="correr"),
    P("corrida_feliz_b", "Corrida feliz (B)", C, "Saltitante", ("down", "wave"), "jump", dy=-30, expr="joyful", emo=["joyful", "excited"], prio="P1", familia_rig2="correr"),
    P("corrida_dramatica", "Corrida dramática (câmara lenta)", C, "Braço esticado, cabelo ao vento", ("point", "run_b"), "kick", tilt=8, expr="determined", emo=["determined", "sobbing"], prio="P2", familia_rig2="correr"),
    P("fugir_olhar_tras", "Fugir a olhar para trás", C, "Corpo para a frente, cara para trás", ("run_b", "run_f"), "kick", tilt=8, expr="terrified", emo=["terrified", "panicked"], prio="P1", aproximada="cabeça virada (rig2 perfil)"),
    P("travagem", "Travagem a fundo", C, "Corpo para trás, pés à frente", ("both_up", "front"), "kick", tilt=-16, expr="shocked", emo=["shocked", "gasp"], prio="P1"),
    P("andar_normal", "Andar normal", C, "Passo calmo", ("run_f", "run_b"), "stand_k", tilt=2, emo=["neutral", "happy"], prio="P0", familia_rig2="andar"),
    # ───────────────────────── 6 SALTOS (15) — preparação / voo / aterragem
    P("salto_pequeno_prep", "Salto pequeno — preparação", SA, "Agacha antes de saltar", ("front", "front"), "crouch", dy=20, emo=["excited"], prio="P0"),
    P("salto_pequeno_voo", "Salto pequeno — voo", SA, "Pés fora do chão", ("down", "down"), "jump", dy=-60, emo=["excited", "happy"], prio="P0"),
    P("salto_pequeno_aterr", "Salto pequeno — aterragem", SA, "Absorve o impacto", ("hip", "hip"), "stand_k", dy=10, emo=["happy"], prio="P0"),
    P("salto_felicidade_prep", "Salto de felicidade — preparação", SA, "Punhos cerrados, agachado", ("clench", "clench"), "crouch", dy=20, expr="excited", emo=["excited"], prio="P0"),
    P("salto_felicidade_voo", "Salto de felicidade — voo", SA, "Punhos no ar!", ("fist_up", "fist_up"), "jump", dy=-120, expr="joyful", emo=["joyful", "excited"], prio="P0"),
    P("salto_felicidade_aterr", "Salto de felicidade — aterragem", SA, "Aterra a festejar", ("fist_up", "down"), "stand_k", dy=10, expr="joyful", emo=["joyful"], prio="P0"),
    P("salto_susto_prep", "Salto de susto — preparação", SA, "Contração instantânea (1–2 f)", ("front", "front"), "stand_k", expr="gasp", emo=["gasp"], prio="P0"),
    P("salto_susto_voo", "Salto de susto — voo", SA, "Tudo no ar, olhos arregalados", ("both_up", "both_up"), "jump", dy=-150, expr="terrified", emo=["terrified", "shocked"], prio="P0"),
    P("salto_susto_aterr", "Salto de susto — aterragem", SA, "Aterra encolhido, a tremer", ("clench", "clench"), "crouch", dy=20, expr="scared", emo=["scared"], prio="P0"),
    P("salto_desportivo_prep", "Salto desportivo — preparação", SA, "Braços atrás, joelhos fletidos", ("run_b", "run_b"), "crouch", dy=20, expr="determined", emo=["determined"], prio="P1"),
    P("salto_desportivo_voo", "Salto desportivo — voo", SA, "Corpo esticado", ("both_up", "both_up"), "jump", dy=-140, tilt=8, expr="determined", emo=["determined"], prio="P1"),
    P("salto_desportivo_aterr", "Salto desportivo — aterragem", SA, "Aterra equilibrado", ("hips", "hips"), "stand_k", dy=10, expr="proud", emo=["proud"], prio="P1"),
    P("salto_heroico_prep", "Salto heroico — preparação", SA, "Olhar para cima, punho cerrado", ("down", "clench"), "crouch", dy=25, expr="determined", emo=["determined"], prio="P1"),
    P("salto_heroico_voo", "Salto heroico — voo", SA, "Punho para o céu (super-herói)", ("down", "fist_up"), "jump", dy=-180, expr="determined", emo=["determined", "proud"], prio="P1"),
    P("salto_heroico_aterr", "Salto heroico — aterragem (super-herói)", SA, "Joelho e punho no chão", ("down", "front"), "crouch", dy=50, tilt=10, expr="determined", emo=["determined"], prio="P1", aproximada="punho no chão"),
    # ───────────────────────── 7 QUEDAS (11)
    P("escorregar", "Escorregar", Q, "Pés à frente, braços a voar", ("both_up", "front"), "kick", tilt=-25, dy=-30, expr="shocked", emo=["shocked", "panicked"], prio="P0"),
    P("cair_tras", "Cair para trás", Q, "Corpo a 45° para trás", ("both_up", "both_up"), "kick", tilt=-45, expr="shocked", emo=["shocked", "terrified"], prio="P0"),
    P("cair_frente", "Cair para a frente", Q, "Corpo a 45° para a frente", ("front", "front"), "kick", tilt=45, expr="panicked", emo=["panicked"], prio="P0"),
    P("cair_sentado", "Cair sentado", Q, "Tum! Rabo no chão", ("both_up", "both_up"), "sit_front", dy=60, expr="gasp", emo=["gasp", "defeated"], prio="P0"),
    P("cair_joelhos", "Cair de joelhos", Q, "Desaba de joelhos", ("down", "down"), "crouch", dy=40, tilt=6, expr="defeated", emo=["defeated", "sobbing"], prio="P0"),
    P("tropecar", "Tropeçar", Q, "Uma perna presa, corpo a ir", ("front", "both_up"), "kick", tilt=25, expr="panicked", emo=["panicked"], prio="P1"),
    P("queda_livre", "Queda livre (no ar)", Q, "Braços e pernas a esbracejar", ("both_up", "both_up"), "jump", dy=-200, tilt=15, expr="terrified", emo=["terrified"], prio="P1"),
    P("cara_no_chao", "Cara no chão", Q, "Estatelado de barriga para baixo", ("both_up", "both_up"), rot=90, expr="defeated", emo=["defeated"], prio="P1", reuse="média"),
    P("cambalear", "Cambalear (tonto)", Q, "Inclinação a oscilar", ("shrug", "front"), "stand_k", tilt=12, expr="bored", emo=["bored", "sick"], prio="P2", aproximada="olhos em espiral (🎨 dizzy)"),
    P("desmaiar", "Desmaiar", Q, "Cai rígido para trás", ("down", "down"), tilt=-70, expr="shocked", emo=["shocked"], prio="P1", reuse="média"),
    P("cair_cadeira", "Cair da cadeira", Q, "Cadeira inclinada, braços a agarrar o ar", ("both_up", "front"), "sit_front", tilt=-35, expr="shocked", emo=["shocked", "gasp"], prio="P1"),
    # ───────────────────────── 8 COMÉDIA (16)
    P("a_rir", "A rir", CO, "Riso aberto", ("belly", "down"), expr="laughing", emo=["laughing"], prio="P0"),
    P("a_rir_descontrolado", "A rir descontroladamente", CO, "Dobrado, mão na barriga", ("belly", "belly"), tilt=14, expr="laughing", emo=["laughing"], prio="P0"),
    P("rebolar_a_rir", "A rebolar no chão a rir", CO, "Deitado a rir (rodar ±10° em ciclo)", ("belly", "belly"), rot=-90, expr="laughing", emo=["laughing"], prio="P1", reuse="média"),
    P("apontar_e_rir", "A apontar e a rir", CO, "Aponta para o outro e ri", ("belly", "point"), tilt=-4, expr="laughing", emo=["laughing", "smug"], prio="P0"),
    P("a_gozar", "A gozar", CO, "Mãos na anca, sorriso trocista", ("hips", "hips"), tilt=-5, expr="smug", emo=["smug", "scheming"], prio="P0"),
    P("facepalm", "Facepalm", CO, "Mão na cara, desilusão", ("down", "facepalm"), expr="frustrated", emo=["frustrated", "unimpressed"], prio="P0"),
    P("facepalm_duplo", "Facepalm duplo", CO, "As duas mãos na cara", ("facepalm", "facepalm"), tilt=6, expr="frustrated", emo=["frustrated", "sobbing"], prio="P1"),
    P("olhar_camera", "Olhar para a câmara (4.ª parede)", CO, "Pára e olha o espetador", ("down", "down"), expr="unimpressed", emo=["unimpressed", "deadpan"], prio="P0"),
    P("risinho", "Risinho abafado", CO, "Mão à boca", ("down", "nose"), expr="giggle", emo=["giggle"], prio="P1"),
    P("dedo_no_nariz", "Dedo no nariz", CO, "Distraído, sem vergonha", ("down", "nose"), expr="bored", emo=["bored", "innocent"], prio="P2", reuse="baixa"),
    P("danca_vitoria", "Dancinha da vitória", CO, "Braços alternados (ciclo)", ("fist_up", "down"), "stand_k", tilt=-6, expr="joyful", emo=["joyful", "smug"], prio="P1"),
    P("tapar_ouvidos", "Tapar os ouvidos", CO, "Mãos nas orelhas, careta", ("facepalm", "facepalm"), expr="cringe", emo=["cringe", "annoyed"], prio="P1", aproximada="mãos nas orelhas"),
    P("tapar_nariz", "Tapar o nariz (cheiro!)", CO, "Mão no nariz, careta verde", ("down", "nose"), expr="disgusted", emo=["disgusted", "cringe"], prio="P0"),
    P("assobiar_inocente", "Assobiar (inocente)", CO, "Olhar para o lado, mãos atrás", ("hip", "hip"), expr="innocent", emo=["innocent", "guilty"], prio="P0"),
    P("bater_palmas", "Bater palmas", CO, "Mãos juntas à frente (ciclo)", ("front", "front"), expr="joyful", emo=["joyful", "excited"], prio="P1"),
    P("encolher_tartaruga", "Encolher como tartaruga", CO, "Cabeça entre os ombros", ("clench", "clench"), "stand_k", dy=20, expr="cringe", emo=["cringe", "embarrassed"], prio="P2"),
    # ───────────────────────── 9 EMOÇÕES FORTES (16)
    P("choque_extremo", "Choque extremo", E, "Recua, mãos na cabeça", ("both_up", "both_up"), "stand_k", tilt=-8, expr="shocked", emo=["shocked"], prio="P0"),
    P("surpresa_extrema", "Surpresa extrema", E, "Salto no lugar, braços abertos", ("both_up", "both_up"), "jump", dy=-40, expr="gasp", emo=["gasp", "surprised"], prio="P0"),
    P("terror", "Terror", E, "Encolhido a tremer", ("front", "front"), "crouch", dy=20, expr="terrified", emo=["terrified"], prio="P0"),
    P("panico", "Pânico", E, "Braços no ar, a correr no lugar", ("both_up", "both_up"), "kick", expr="panicked", emo=["panicked"], prio="P0"),
    P("orgulho", "Orgulho", E, "Peito cheio, queixo para cima", ("hips", "hips"), tilt=-6, expr="proud", emo=["proud"], prio="P0"),
    P("vergonha", "Vergonha", E, "Esconde a cara", ("facepalm", "facepalm"), tilt=5, expr="embarrassed", emo=["embarrassed", "blushing"], prio="P0"),
    P("confusao", "Confusão", E, "Coça a cabeça", ("down", "think"), tilt=4, expr="curious", emo=["curious", "thinking"], prio="P0", aproximada="mão a coçar + '?' (🎨 confused)"),
    P("raiva_explosiva", "Raiva explosiva", E, "Punhos no ar, a tremer", ("fist_up", "fist_up"), "stand_k", expr="furious", emo=["furious"], prio="P0"),
    P("tristeza_profunda", "Tristeza profunda", E, "Curvado, a chorar", ("facepalm", "down"), tilt=8, expr="sobbing", emo=["sobbing", "crying"], prio="P0"),
    P("alivio", "Alívio", E, "Ombros a descer, suspiro", ("down", "down"), tilt=-4, dy=6, expr="happy", emo=["happy", "innocent"], prio="P0"),
    P("ciume", "Ciúme", E, "Braços cruzados, olhar de lado", ("cross", "cross"), tilt=3, expr="side_eye", emo=["side_eye", "grumpy"], prio="P1"),
    P("desespero", "Desespero", E, "De joelhos, braços ao céu", ("both_up", "both_up"), "crouch", dy=40, expr="sobbing", emo=["sobbing", "panicked"], prio="P1"),
    P("amor", "Apaixonado", E, "Mãos juntas ao peito", ("front", "front"), tilt=-4, expr="love", emo=["love", "blushing"], prio="P1"),
    P("nojo", "Nojo", E, "Recua com as mãos à frente", ("front", "front"), "stand_k", tilt=-10, expr="disgusted", emo=["disgusted"], prio="P0"),
    P("tédio", "Tédio total", E, "Corpo mole, braços pendurados", ("down", "down"), tilt=8, dy=10, expr="bored", emo=["bored", "sleepy"], prio="P1"),
    P("realizacao", "Realização ('ESPERA…')", E, "Dedo no ar, olhos a abrir", ("down", "fist_up"), expr="gasp", emo=["gasp", "curious"], prio="P0", aproximada="dedo no ar + '!' (🎨 realization)"),
    # ───────────────────────── 10 CINEMÁTICAS (14)
    P("hero_pose", "Hero Pose", CI, "Pernas afastadas, punho à cintura, olhar ao longe", ("hips", "fist_up"), tilt=-3, expr="determined", emo=["determined", "proud"], prio="P0"),
    P("vilao_pose", "Vilão Pose", CI, "Ombros para a frente, mãos à frente (a esfregar)", ("front", "front"), tilt=6, expr="scheming", emo=["scheming", "smug"], prio="P0"),
    P("vitoria", "Vitória", CI, "Os dois punhos no ar", ("fist_up", "fist_up"), "jump", dy=-30, expr="joyful", emo=["joyful", "proud"], prio="P0"),
    P("derrota", "Derrota", CI, "Ajoelhado, cabeça baixa", ("down", "down"), "crouch", dy=40, tilt=10, expr="defeated", emo=["defeated"], prio="P0"),
    P("confronto", "Confronto", CI, "Aponta, inclinado para a frente", ("down", "point"), tilt=8, expr="angry", emo=["angry", "determined"], prio="P0"),
    P("entrada_dramatica", "Entrada dramática", CI, "Braços abertos, contra-luz", ("both_up", "both_up"), tilt=-4, expr="proud", emo=["proud", "smug"], prio="P0"),
    P("revelacao", "Revelação", CI, "Mostra algo com as duas mãos", ("front", "point"), expr="excited", emo=["excited", "smug"], prio="P0"),
    P("twist", "Twist (congelado)", CI, "Pára a meio do gesto, olhos enormes", ("front", "both_up"), expr="shocked", emo=["shocked", "gasp"], prio="P0"),
    P("costas_viradas", "De costas (a ir embora)", CI, "Vista de costas, ombros caídos", ("down", "down"), tilt=4, emo=["sad", "defeated"], prio="P1", aproximada="vista de costas do rig2"),
    P("olhar_horizonte", "Olhar o horizonte", CI, "Mão em pala sobre os olhos", ("down", "think"), tilt=-3, expr="curious", emo=["curious", "determined"], prio="P1"),
    P("brinde", "Brinde", CI, "Copo no ar", ("down", "fist_up"), expr="joyful", emo=["joyful"], prio="P2"),
    P("plano_secreto", "Plano secreto", CI, "Debruçado, a sussurrar", ("front", "nose"), tilt=12, expr="scheming", emo=["scheming"], prio="P1"),
    P("final_feliz", "Final feliz (abraço de grupo)", CI, "Braços abertos para o lado", ("wave", "wave"), expr="joyful", emo=["joyful", "happy"], prio="P1", aproximada="abraço real (2 personagens)"),
    P("freeze_frame", "Freeze frame", CI, "Congela no ar a meio do salto", ("both_up", "point"), "jump", dy=-90, expr="joyful", emo=["joyful", "shocked"], prio="P1"),
    # ───────────────────────── 11 INTERAÇÃO (22)
    P("segurar_telemovel", "Segurar telemóvel", I, "A olhar para o ecrã", ("down", "selfie"), expr="smug", emo=["smug", "bored", "excited"], prio="P0"),
    P("selfie", "Selfie", I, "Braço esticado no ar, sorriso", ("down", "selfie"), tilt=-4, expr="happy", emo=["happy", "smug"], prio="P0"),
    P("ao_telefone", "Ao telefone", I, "Telemóvel ao ouvido", ("down", "nose"), expr="suspicious", emo=["suspicious", "annoyed"], prio="P0", aproximada="braço 'phone' do rig2"),
    P("segurar_computador", "Segurar computador", I, "Portátil nos braços", ("hold", "hold"), emo=["determined", "thinking"], prio="P0"),
    P("ler", "Ler", I, "Livro aberto à frente", ("hold", "hold"), tilt=4, expr="thinking", emo=["thinking", "bored", "curious"], prio="P0"),
    P("escrever", "Escrever", I, "Caneta a escrever", ("hold", "write"), tilt=4, expr="determined", emo=["determined", "thinking"], prio="P0"),
    P("comer", "Comer", I, "Comida à boca", ("down", "nose"), expr="happy", emo=["happy", "joyful"], prio="P0"),
    P("beber", "Beber", I, "Copo à boca, cabeça para trás", ("down", "nose"), tilt=-6, expr="neutral", emo=["neutral", "happy"], prio="P0"),
    P("abrir_porta", "Abrir porta", I, "Braço esticado para a maçaneta", ("down", "point"), tilt=4, emo=["curious", "neutral"], prio="P0"),
    P("empurrar", "Empurrar", I, "Inclinado, mãos à frente", ("front", "front"), "kick", tilt=20, expr="determined", emo=["determined", "frustrated"], prio="P0"),
    P("puxar", "Puxar", I, "Inclinado para trás, mãos à frente", ("front", "front"), "kick", tilt=-20, expr="determined", emo=["determined"], prio="P1"),
    P("carregar_caixa", "Carregar caixa", I, "Caixa à frente, joelhos fletidos", ("hold", "hold"), "stand_k", expr="determined", emo=["determined", "frustrated"], prio="P1"),
    P("atirar", "Atirar", I, "Braço atrás, pronto a lançar", ("down", "fist_up"), tilt=-8, expr="determined", emo=["determined", "angry"], prio="P1"),
    P("apanhar", "Apanhar", I, "Mãos em concha à frente", ("front", "front"), "stand_k", expr="surprised", emo=["surprised", "excited"], prio="P1"),
    P("jogar_comando", "Jogar (comando)", I, "Comando à frente, em pé", ("front", "front"), tilt=4, expr="determined", emo=["determined", "furious"], prio="P0"),
    P("tirar_foto", "Tirar foto", I, "Telemóvel à frente na horizontal", ("selfie", "selfie"), expr="excited", emo=["excited", "smug"], prio="P1"),
    P("comer_pipocas", "Comer pipocas", I, "Balde num braço, mão à boca", ("hold", "nose"), expr="curious", emo=["curious", "happy"], prio="P1"),
    P("cozinhar", "Cozinhar (mexer o tacho)", I, "Mão a mexer, outra na anca", ("hip", "front"), expr="determined", emo=["determined", "happy"], prio="P1"),
    P("varrer", "Varrer", I, "Vassoura em diagonal", ("front", "hold"), tilt=6, expr="bored", emo=["bored"], prio="P2"),
    P("microfone", "Segurar microfone", I, "Microfone à boca (apresentadora)", ("down", "nose"), expr="excited", emo=["excited", "happy"], prio="P0"),
    P("bengala", "Apoiado na bengala", I, "Avô: bengala na mão (serve a todos)", ("down", "cane"), tilt=4, emo=["grumpy", "neutral"], prio="P1"),
    P("mostrar_ecra", "Mostrar o ecrã ao outro", I, "Telemóvel virado para fora", ("down", "point"), expr="smug", emo=["smug", "excited"], prio="P1"),
]

BY_ID = {p.id: p for p in POSES}


def get(pid: str) -> Pose:
    if pid not in BY_ID:
        raise ValueError(f"pose desconhecida: {pid} (biblioteca: {len(BY_ID)} poses)")
    return BY_ID[pid]


def summary() -> dict:
    v = [p.vistas() for p in POSES]
    return {"total": len(POSES), "P0": sum(p.prioridade == "P0" for p in POSES), "P1": sum(p.prioridade == "P1" for p in POSES),
            "P2": sum(p.prioridade == "P2" for p in POSES), "frente_pronta": sum(x["frente"] == "✅" for x in v),
            "frente_aproximada": sum(x["frente"] == "≈" for x in v), "frente_precisa_rig": sum(x["frente"] == "🔧" for x in v),
            "categorias": {c: sum(p.categoria == c for p in POSES) for c in dict.fromkeys(p.categoria for p in POSES)}}


def export(json_path: str, md_path: str) -> dict:
    rows = []
    for p in POSES:
        d = asdict(p)
        d["arms"] = list(p.arms)
        d["vistas"] = p.vistas()
        rows.append(d)
    os.makedirs(os.path.dirname(json_path), exist_ok=True)
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False, indent=1)
    s = summary()
    md = ["# Biblioteca universal de poses — PalitoonsTV", "",
          "> Gerado por `motor/pce/library/poses.py`. Qualquer pose serve qualquer personagem. No YAML: `pose: {gus: sentado_frustrado}`.", "",
          f"**{s['total']} poses** · P0 {s['P0']} · P1 {s['P1']} · P2 {s['P2']} · vista de frente: ✅ {s['frente_pronta']} prontas, "
          f"≈ {s['frente_aproximada']} aproximadas, 🔧 {s['frente_precisa_rig']} precisam de peça nova.", "",
          "Legenda das vistas: ✅ pronta · ≈ aproximada · 🔧 rig2 tem a vista, falta ligar ao PCE · 🎨 desenho novo (precisa de aprovação, regra 22).", ""]
    for cat in s["categorias"]:
        md += [f"## {cat} ({s['categorias'][cat]})", "",
               "| ID | Pose | Descrição | Frente | Perfil | 3/4 | Costas | Emoções | Reutilização | Prioridade |", "|---|---|---|---|---|---|---|---|---|---|"]
        for p in POSES:
            if p.categoria != cat:
                continue
            v = p.vistas()
            note = f" ({p.aproximada})" if p.aproximada else ""
            md.append(f"| `{p.id}` | {p.nome} | {p.descricao}{note} | {v['frente']} | {v['perfil']} | {v['tres_quartos']} | {v['costas']} | "
                      f"{', '.join(p.emocoes)} | {p.reutilizacao} | {p.prioridade} |")
        md.append("")
    os.makedirs(os.path.dirname(md_path), exist_ok=True)
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    return s
