# -*- coding: utf-8 -*-
"""p1: a rede decora o treino (larga demais, muitas epocas, sem regularizacao)."""
import datetime
import os

import numpy as np

from liga.chamado import baseline_fraude, carregar_modelo, prever
from liga.comum import PASTA_SAIDA
from liga import dados
from liga.redes import average_precision

# a folga aceita entre AP de treino e AP de teste (acima disso, ainda decora)
LIMITE_FOLGA = 0.10


def abrir():
    dados.preparar()
    alvo = os.path.join(PASTA_SAIDA, "p1.pt")
    if os.path.exists(alvo):
        os.remove(alvo)


def desfazer():
    alvo = os.path.join(PASTA_SAIDA, "p1.pt")
    if os.path.exists(alvo):
        os.remove(alvo)


def conferir(aberto_em):
    r = []
    alvo = os.path.join(PASTA_SAIDA, "p1.pt")
    pacote = carregar_modelo("p1")
    if pacote is None:
        r.append((False, "a rede ainda nao foi treinada: rode o script (make rodar f=chamados/p1.py)"))
        return r
    if datetime.datetime.fromtimestamp(os.path.getmtime(alvo)) < aberto_em:
        r.append((False, "o modelo salvo e de antes de abrir o chamado: rode o script de novo"))
        return r
    r.append((True, "a rede foi treinada e salva depois de abrir o chamado"))

    modelo, media, desvio = pacote
    X_tr, y_tr, X_te, y_te, _ = dados.fraude()
    ap_tr = average_precision(y_tr, prever(modelo, media, desvio, X_tr))
    ap_te = average_precision(y_te, prever(modelo, media, desvio, X_te))
    base = baseline_fraude()
    if ap_te < base - 0.01:
        r.append((False, "o AP no teste (%.3f) ficou abaixo do baseline (%.3f): a rede piorou para o "
                         "cliente (encolheu demais?)" % (ap_te, base)))
        return r
    r.append((True, "o AP no teste (%.3f) alcanca o baseline (%.3f)" % (ap_te, base)))
    folga = ap_tr - ap_te
    if folga > LIMITE_FOLGA:
        r.append((False, "a folga treino-teste ainda e grande (%.3f): a rede continua decorando o treino "
                         "(regularize ou use uma rede menor)" % folga))
    else:
        r.append((True, "a folga treino-teste ficou pequena (%.3f): a rede generaliza" % folga))
    return r
