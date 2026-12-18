# -*- coding: utf-8 -*-
"""j1: a rede do antifraude nao aprende (entradas sem escala + lr alto demais)."""
import datetime
import os

from liga.chamado import baseline_fraude, carregar_modelo, prever
from liga.comum import PASTA_SAIDA
from liga import dados
from liga.redes import average_precision


def abrir():
    # garante os dados; o defeito mora no script do aluno (chamados/j1.py)
    dados.preparar()
    alvo = os.path.join(PASTA_SAIDA, "j1.pt")
    if os.path.exists(alvo):
        os.remove(alvo)


def desfazer():
    alvo = os.path.join(PASTA_SAIDA, "j1.pt")
    if os.path.exists(alvo):
        os.remove(alvo)


def conferir(aberto_em):
    r = []
    alvo = os.path.join(PASTA_SAIDA, "j1.pt")
    pacote = carregar_modelo("j1")
    if pacote is None:
        r.append((False, "a rede ainda nao foi treinada: rode o script (make rodar f=chamados/j1.py)"))
        return r
    gravado = datetime.datetime.fromtimestamp(os.path.getmtime(alvo))
    if gravado < aberto_em:
        r.append((False, "o modelo salvo e de antes de abrir o chamado: rode o script de novo"))
        return r
    r.append((True, "a rede foi treinada e salva depois de abrir o chamado"))

    modelo, media, desvio = pacote
    X_tr, y_tr, X_te, y_te, _ = dados.fraude()
    import numpy as np
    p = prever(modelo, media, desvio, X_te)
    if not np.all(np.isfinite(p)):
        r.append((False, "as previsoes tem nan/inf: o treino divergiu (taxa de aprendizado alta demais)"))
        return r
    ap = average_precision(y_te, p)
    base = baseline_fraude()
    if ap < base - 0.01:
        r.append((False, "a rede marcou AP %.3f, abaixo do baseline %.3f: ela ainda nao aprende direito "
                         "(entradas sem padronizar?)" % (ap, base)))
    else:
        r.append((True, "a rede marcou AP %.3f e alcancou o baseline (%.3f)" % (ap, base)))
    return r
