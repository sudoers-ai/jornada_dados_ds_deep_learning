# -*- coding: utf-8 -*-
"""
Regera liga/referencia.json rodando os notebooks e lendo saida/etapaN.json.
Assim o numero que a conferencia cobra e, por construcao, o que o notebook da.
So para quem MANTEM o repositorio.

    make testar-trilha args="--com-solucao --gerar-referencia"
"""
import json
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.resultado import carregar      # noqa: E402

# tolerancias e limiares fixos (nao saem do run); o resto vem do run
EXTRA = {
    "1": {"tol": 0.04},
    "2": {"tol": 0.06},
    "3": {"tol": 0.05},
    "4": {"tol": 0.06, "minimo": 0.85},
    "5": {"tol": 0.06},
    "6": {"tol": 0.04},
}
CAMPOS = {
    "1": ["ap_baseline", "ap_mlp"],
    "2": ["gap_sem", "gap_com"],
    "3": ["acc_baseline", "acc_cnn"],
    "4": ["pureza"],
    "5": ["acc_do_zero", "acc_transfer"],
    "6": ["ap_classico", "ap_rede", "params_rede", "params_classico", "decisao"],
}


def main():
    ref = {}
    for etapa, campos in CAMPOS.items():
        d = carregar(etapa)
        if not d:
            print("falta saida/etapa%s.json: rode os notebooks antes" % etapa)
            return 1
        ref[etapa] = {c: d[c] for c in campos}
        ref[etapa].update(EXTRA[etapa])
    destino = os.path.join(RAIZ, "liga", "referencia.json")
    with open(destino, "w", encoding="utf-8") as fh:
        json.dump(ref, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print("referencia.json regravado a partir dos notebooks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
