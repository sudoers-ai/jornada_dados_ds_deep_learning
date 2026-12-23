# -*- coding: utf-8 -*-
"""O que cada etapa grava para a conferencia ler (saida/etapaN.json).

A conferencia olha o RESULTADO que voce gravou, nao o que voce digitou. Como
os dados e as sementes sao fixos, o repositorio sabe que numero cada etapa
tem que dar; se o seu for diferente, algo no caminho nao foi o que o roteiro
pede - e a conferencia da uma pista.
"""
import json
import os

from liga.comum import PASTA_SAIDA


def salvar(etapa, dados):
    os.makedirs(PASTA_SAIDA, exist_ok=True)
    caminho = os.path.join(PASTA_SAIDA, "etapa%s.json" % etapa)
    texto = json.dumps(dados, ensure_ascii=False, indent=2) + "\n"   # se falhar, o anterior fica
    temporario = caminho + ".tmp"
    with open(temporario, "w", encoding="utf-8") as fh:
        fh.write(texto)
    os.replace(temporario, caminho)                                   # troca de uma vez
    return dados


def carregar(etapa):
    caminho = os.path.join(PASTA_SAIDA, "etapa%s.json" % etapa)
    if not os.path.exists(caminho):
        return None
    try:
        with open(caminho, encoding="utf-8") as fh:
            return json.load(fh)
    except ValueError:                  # arquivo quebrado conta como «ainda nao gravou»
        return None
