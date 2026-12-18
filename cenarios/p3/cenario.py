# -*- coding: utf-8 -*-
"""p3: acuracia alta engana (fraude rara); a regua certa e o AP."""
import datetime
import os

import numpy as np

from liga.chamado import baseline_fraude, carregar_modelo, prever
from liga.comum import PASTA_SAIDA
from liga import dados
from liga.redes import average_precision


def abrir():
    dados.preparar()
    alvo = os.path.join(PASTA_SAIDA, "p3.pt")
    if os.path.exists(alvo):
        os.remove(alvo)


def desfazer():
    alvo = os.path.join(PASTA_SAIDA, "p3.pt")
    if os.path.exists(alvo):
        os.remove(alvo)


def conferir(aberto_em):
    r = []
    alvo = os.path.join(PASTA_SAIDA, "p3.pt")
    pacote = carregar_modelo("p3")
    if pacote is None:
        r.append((False, "a rede ainda nao foi treinada: rode o script (make rodar f=chamados/p3.py)"))
        return r
    if datetime.datetime.fromtimestamp(os.path.getmtime(alvo)) < aberto_em:
        r.append((False, "o modelo salvo e de antes de abrir o chamado: rode o script de novo"))
        return r
    r.append((True, "a rede foi treinada e salva depois de abrir o chamado"))

    modelo, media, desvio = pacote
    X_tr, y_tr, X_te, y_te, _ = dados.fraude()
    p = prever(modelo, media, desvio, X_te)
    ap = average_precision(y_te, p)
    acuracia = float(((p > 0.5).astype(int) == y_te).mean())
    base = baseline_fraude()
    if ap < base - 0.01:
        r.append((False, "a acuracia esta em %.3f, mas o AP e so %.3f (abaixo do baseline %.3f): a rede quase "
                         "nao pega fraude. Olhe o AP, nao a acuracia" % (acuracia, ap, base)))
    else:
        r.append((True, "o AP no teste (%.3f) alcanca o baseline (%.3f): agora a rede pega fraude de verdade"
                        % (ap, base)))
    return r
