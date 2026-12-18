# -*- coding: utf-8 -*-
"""Carrega os dados gerados (dados/gerados/*.npz). Gera na primeira vez."""
import os

import numpy as np

from liga.comum import RAIZ

PASTA = os.path.join(RAIZ, "dados", "gerados")


def preparar():
    """Garante que os .npz existem (gera com semente fixa se faltar)."""
    from dados.gerar import gerar
    gerar()


def _abrir(nome):
    caminho = os.path.join(PASTA, nome)
    if not os.path.exists(caminho):
        preparar()
    return np.load(caminho, allow_pickle=True)


def fraude():
    """Antifraude: (X_treino, y_treino, X_teste, y_teste, colunas)."""
    d = _abrir("fraude.npz")
    return (d["X_treino"], d["y_treino"], d["X_teste"], d["y_teste"], list(d["colunas"]))


def imagens():
    """Imagens: dicionario com a base grande (g) e a tarefa nova pequena (n)."""
    d = _abrir("imagens.npz")
    return {k: d[k] for k in d.files}


def comentarios():
    """Comentarios: (X saco-de-palavras, y tema, textos, temas, vocab)."""
    d = _abrir("comentarios.npz")
    return (d["X"], d["y"], list(d["textos"]), list(d["temas"]), list(d["vocab"]))
