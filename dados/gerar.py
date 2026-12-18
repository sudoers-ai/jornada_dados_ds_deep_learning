# -*- coding: utf-8 -*-
"""
Gera TODOS os dados da disciplina, com semente fixa: o mesmo arquivo em
qualquer maquina. Escreve em dados/gerados/ (fora do git).

A partir da familia 2027.1, os dados NAO sao mais inventados aqui: eles vem do
MOMENTO da Liga Sudoers (universo v1, semente 42), o MESMO universo de todas as
disciplinas (cliente 1 e o MESMO cliente aqui, em Modelagem e em ML).

  - liga_sudoers_gen.py            o gerador canonico (copia fiel, md5
                                   c3dfeabc...). Entrega pessoas, produtos e
                                   pedidos. Nao editar.
  - extensao_ds_deep_learning.py   le o universo e monta os conjuntos desta
                                   disciplina (fraude sobre os pedidos, fotos
                                   por categoria, comentarios). Nao altera o
                                   momento: tudo e derivado dele.

    python -m dados.gerar          # gera tudo (ou so o que falta)
    python -m dados.gerar --forcar # refaz tudo

Tres conjuntos, todos derivados do momento (nenhum dado real de cliente):

  fraude.npz        os 5000 pedidos do momento como tabela de antifraude. O
                    rotulo mora numa INTERACAO (nao-linear), plantado aqui: uma
                    rede pequena supera a regressao logistica.
  imagens.npz       "fotos por categoria": etiquetas 16x16 em cinza, por
                    categoria de produto. Base grande (pre-treino) e uma tarefa
                    nova pequena (transferencia).
  comentarios.npz   comentarios de produto por tema (entrega/produto/atendimento),
                    em saco-de-palavras. Conjunto didatico da disciplina.
"""
import argparse
import json
import os
import sys

import numpy as np

_AQUI = os.path.dirname(os.path.abspath(__file__))
if _AQUI not in sys.path:
    sys.path.insert(0, _AQUI)

from liga_sudoers_gen import gerar_universo          # noqa: E402
from extensao_ds_deep_learning import (              # noqa: E402
    gerar_fraude, gerar_imagens, gerar_comentarios)

MOMENTO = "v1-padrao-2026-09"

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASTA = os.path.join(RAIZ, "dados", "gerados")
ARQUIVOS = ("fraude.npz", "imagens.npz", "comentarios.npz")


def gerar(forcar=False):
    os.makedirs(PASTA, exist_ok=True)
    faltam = forcar or any(
        not os.path.exists(os.path.join(PASTA, a)) for a in ARQUIVOS)
    if not faltam:
        for a in ARQUIVOS:
            print("  ja existe:", a)
        return

    universo = gerar_universo()                        # semente 42, 500 / 200 / 5000
    tarefas = [("fraude.npz", gerar_fraude(universo)),
               ("imagens.npz", gerar_imagens(universo)),
               ("comentarios.npz", gerar_comentarios(universo))]
    for nome, dados in tarefas:
        np.savez_compressed(os.path.join(PASTA, nome), **dados)
        print("  gerado:   ", nome)

    with open(os.path.join(PASTA, "MOMENTO.json"), "w", encoding="utf-8") as fh:
        json.dump({"momento": MOMENTO}, fh, indent=2)
    print("  dados/gerados/ (momento %s)" % MOMENTO)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--forcar", action="store_true")
    gerar(ap.parse_args().forcar)
