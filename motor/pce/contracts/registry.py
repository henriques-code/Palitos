"""Registo de departamentos: trocar um Director = mudar uma linha de configuração (arq. 21.2).

Formato: "pacote.modulo:Classe@versao_major", ex. "pce.directors.camera_director:CameraDirector@1".
A versão major pedida tem de bater com a spec da classe.
"""
from __future__ import annotations

import importlib
import re
from typing import Any

_REF = re.compile(r"^(?P<mod>[\w.]+):(?P<cls>\w+)@(?P<major>\d+)$")


def parse_ref(ref: str) -> tuple[str, str, int]:
    m = _REF.match(ref.strip())
    if not m:
        raise ValueError(f"referência inválida {ref!r} (formato: pacote.modulo:Classe@1)")
    return m["mod"], m["cls"], int(m["major"])


def resolve(ref: str, **kwargs: Any) -> Any:
    mod, cls, major = parse_ref(ref)
    obj = getattr(importlib.import_module(mod), cls)(**kwargs)
    spec = getattr(obj, "spec", None)
    if spec is not None:
        got = int(spec.version.split(".")[0])
        if got != major:
            raise ImportError(f"{ref}: a classe tem versão {spec.version}, pedido major {major}")
    return obj


def lock_entry(obj: Any) -> dict:
    spec = getattr(obj, "spec", None)
    return {"class": f"{type(obj).__module__}:{type(obj).__name__}",
            "version": getattr(spec, "version", getattr(obj, "version", "0.0.0"))}
