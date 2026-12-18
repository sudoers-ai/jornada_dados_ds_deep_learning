# -*- coding: utf-8 -*-
"""s1: a rede nao cabe no orcamento de parametros do servidor."""
import datetime
import os

from liga.chamado import baseline_fraude, carregar_modelo, prever
from liga.comum import PASTA_SAIDA
from liga import dados
from liga.redes import average_precision, n_parametros

# orcamento do servidor: no maximo esta quantidade de parametros
ORCAMENTO = 200


def abrir():
    dados.preparar()
    alvo = os.path.join(PASTA_SAIDA, "s1.pt")
    if os.path.exists(alvo):
        os.remove(alvo)


def desfazer():
    alvo = os.path.join(PASTA_SAIDA, "s1.pt")
    if os.path.exists(alvo):
        os.remove(alvo)


def conferir(aberto_em):
    r = []
    alvo = os.path.join(PASTA_SAIDA, "s1.pt")
    pacote = carregar_modelo("s1")
    if pacote is None:
        r.append((False, "a rede ainda nao foi treinada: rode o script (make rodar f=chamados/s1.py)"))
        return r
    if datetime.datetime.fromtimestamp(os.path.getmtime(alvo)) < aberto_em:
        r.append((False, "o modelo salvo e de antes de abrir o chamado: rode o script de novo"))
        return r
    r.append((True, "a rede foi treinada e salva depois de abrir o chamado"))

    modelo, media, desvio = pacote
    params = n_parametros(modelo)
    if params > ORCAMENTO:
        r.append((False, "o modelo tem %d parametros: nao cabe no orcamento de %d (use uma rede menor)"
                         % (params, ORCAMENTO)))
        return r
    r.append((True, "o modelo cabe no servidor (%d parametros, orcamento %d)" % (params, ORCAMENTO)))
    _, _, X_te, y_te, _ = dados.fraude()
    ap_te = average_precision(y_te, prever(modelo, media, desvio, X_te))
    base = baseline_fraude()
    if ap_te < base - 0.01:
        r.append((False, "mas o AP no teste (%.3f) caiu abaixo do baseline (%.3f): a rede encolheu demais "
                         "e parou de pegar fraude" % (ap_te, base)))
    else:
        r.append((True, "e continua pegando fraude: AP no teste %.3f alcanca o baseline (%.3f)" % (ap_te, base)))
    return r
