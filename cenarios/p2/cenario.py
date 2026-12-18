# -*- coding: utf-8 -*-
"""p2: o embedding e pequeno demais e os temas se misturam."""
import datetime
import os

import numpy as np

from liga.comum import PASTA_SAIDA
from liga import dados
from liga.redes import pureza_vizinhos

# a pureza minima dos vizinhos e o teto de dimensao (tem que ser um embedding compacto)
PUREZA_MINIMA = 0.90
DIM_MAXIMA = 16

EMB = os.path.join(PASTA_SAIDA, "p2_emb.npy")


def abrir():
    dados.preparar()
    if os.path.exists(EMB):
        os.remove(EMB)


def desfazer():
    if os.path.exists(EMB):
        os.remove(EMB)


def conferir(aberto_em):
    r = []
    if not os.path.exists(EMB):
        r.append((False, "os embeddings ainda nao foram gerados: rode o script (make rodar f=chamados/p2.py)"))
        return r
    if datetime.datetime.fromtimestamp(os.path.getmtime(EMB)) < aberto_em:
        r.append((False, "os embeddings sao de antes de abrir o chamado: rode o script de novo"))
        return r
    emb = np.load(EMB)
    _, yc, _, _, _ = dados.comentarios()
    if emb.ndim != 2 or len(emb) != len(yc):
        r.append((False, "os embeddings nao batem com os comentarios: salve um vetor por comentario"))
        return r
    r.append((True, "os embeddings foram gerados depois de abrir o chamado (%d comentarios)" % len(emb)))
    if emb.shape[1] > DIM_MAXIMA:
        r.append((False, "o embedding tem %d numeros por comentario: precisa ser compacto (no maximo %d)"
                         % (emb.shape[1], DIM_MAXIMA)))
        return r
    r.append((True, "o embedding e compacto (%d numero(s) por comentario)" % emb.shape[1]))
    pureza = pureza_vizinhos(emb, yc, k=5)
    if pureza < PUREZA_MINIMA:
        r.append((False, "a pureza dos vizinhos e baixa (%.3f): os temas ainda se misturam "
                         "(o espaco do embedding esta apertado demais?)" % pureza))
    else:
        r.append((True, "os vizinhos sao do mesmo tema (pureza %.3f)" % pureza))
    return r
