"""Isolamento do motor 2D atual (lacuna G4 da Fase 0).

O `rig_plus` e cada episódio alteram o módulo `rig` em tempo de execução
(`rig.ARMS.update`, `rig._mouth = …`, `rig.LEGS["sit"] = …`). Se dois episódios ou
dois Directors partilhassem o mesmo `rig`, contaminavam-se.

`fresh_modules()` importa cópias novas dos módulos do motor dentro de um bloco e,
à saída, devolve o `sys.modules` ao estado anterior. Quem ficou com referências
(o namespace do episódio, o adaptador) continua a usar a SUA cópia.
"""
from __future__ import annotations

import contextlib
import os
import sys
import tempfile
from typing import Iterator

# módulos do motor 2D que têm estado mutável ou dependem dele
LEGACY_MODULES = ("rig", "rig_plus", "rig2", "premium", "cenarios", "styles", "wood",
                  "gerar_vozes", "anim", "anim2")

REPO_CODE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "codigo"))


@contextlib.contextmanager
def fresh_modules(code_dir: str = REPO_CODE_DIR, names: tuple[str, ...] = LEGACY_MODULES) -> Iterator[None]:
    saved = {n: sys.modules.pop(n) for n in names if n in sys.modules}
    added_path = code_dir not in sys.path
    if added_path:
        sys.path.insert(0, code_dir)
    # premium.py grava prem1.svg/prem2.svg na pasta atual quando é importado (efeito
    # secundário antigo). Os imports correm numa pasta temporária para não sujar o repositório.
    old_cwd = os.getcwd()
    scratch = os.path.join(tempfile.gettempdir(), "pce_scratch")
    os.makedirs(scratch, exist_ok=True)
    os.chdir(scratch)
    try:
        yield
    finally:
        os.chdir(old_cwd)
        for n in names:
            sys.modules.pop(n, None)
        sys.modules.update(saved)
        if added_path:
            with contextlib.suppress(ValueError):
                sys.path.remove(code_dir)


@contextlib.contextmanager
def patched_argv(argv: list[str]) -> Iterator[None]:
    old = sys.argv
    sys.argv = list(argv)
    try:
        yield
    finally:
        sys.argv = old


@contextlib.contextmanager
def chdir(path: str) -> Iterator[None]:
    old = os.getcwd()
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(old)
