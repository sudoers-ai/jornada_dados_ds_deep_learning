# -*- coding: utf-8 -*-
"""A trilha: numero, nome, pasta do roteiro e se CONTA no placar.

A etapa 0 (ambiente) e extra: prepara o terreno e nao entra na conta das
etapas concluidas. As etapas 1 a 6 contam.
"""
ETAPAS = [
    (0, "Ambiente e dados",            "00_ambiente",          False),
    (1, "A primeira rede",             "01_primeira_rede",     True),
    (2, "Sobreajuste",                 "02_sobreajuste",       True),
    (3, "Imagens: uma CNN",            "03_imagens",           True),
    (4, "Texto e embeddings",          "04_texto_embeddings",  True),
    (5, "Transfer learning",           "05_transfer_learning", True),
    (6, "Vale o custo?",               "06_vale_o_custo",      True),
]

QUE_CONTAM = [n for n, _, _, conta in ETAPAS if conta]


def info(n):
    return ETAPAS[n][0], ETAPAS[n][1], ETAPAS[n][2], ETAPAS[n][3]


def pasta(n):
    return "trilha/%s" % ETAPAS[n][2]


def notebook(n):
    return "notebooks/%s.ipynb" % ETAPAS[n][2]
