# -*- coding: utf-8 -*-
"""j3: na hora de pontuar, a escala e recalculada do lote, nao a do treino."""
import datetime
import json
import os

import numpy as np

from liga.chamado import carregar_modelo, prever
from liga.comum import PASTA_SAIDA
from liga import dados

NOTAS = os.path.join(PASTA_SAIDA, "j3_notas.json")
MODELO = os.path.join(PASTA_SAIDA, "j3.pt")


def abrir():
    dados.preparar()
    for a in (NOTAS, MODELO):
        if os.path.exists(a):
            os.remove(a)


def desfazer():
    for a in (NOTAS, MODELO):
        if os.path.exists(a):
            os.remove(a)


def conferir(aberto_em):
    r = []
    if not os.path.exists(NOTAS) or not os.path.exists(MODELO):
        r.append((False, "o script ainda nao rodou: rode (make rodar f=chamados/j3.py)"))
        return r
    if datetime.datetime.fromtimestamp(os.path.getmtime(NOTAS)) < aberto_em:
        r.append((False, "as notas sao de antes de abrir o chamado: rode o script de novo"))
        return r
    with open(NOTAS, encoding="utf-8") as fh:
        notas = json.load(fh)
    treino = np.array(notas["treino"], np.float64)
    recarregado = np.array(notas["recarregado"], np.float64)

    # a pontuacao correta dos pedidos novos: modelo + escala do treino, salvos juntos
    modelo, media, desvio = carregar_modelo("j3")
    _, _, X_te, _, _ = dados.fraude()
    correto = prever(modelo, media, desvio, X_te[:50]).astype(np.float64)

    if len(treino) != len(correto) or np.abs(treino - correto).max() > 1e-6:
        r.append((False, "as notas de treino nao batem com o modelo salvo: nao mude o modelo nem os pedidos"))
        return r
    r.append((True, "as notas de treino vem do modelo salvo (%d pedidos)" % len(treino)))
    if np.abs(recarregado - correto).max() > 1e-6:
        r.append((False, "o modelo recarregado pontua diferente do treino (dif. max %.4f): "
                         "use a escala do treino na hora de pontuar" % float(np.abs(recarregado - correto).max())))
    else:
        r.append((True, "o modelo recarregado da as mesmas notas do treino"))
    return r
