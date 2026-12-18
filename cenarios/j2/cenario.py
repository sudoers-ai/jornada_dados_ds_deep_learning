# -*- coding: utf-8 -*-
"""j2: o treino nao e reproduzivel porque a semente nunca e fixada."""
import json
import os
import subprocess
import sys

import numpy as np

from liga.chamado import baseline_fraude, carregar_modelo, prever
from liga.comum import PASTA_SAIDA, RAIZ
from liga import dados
from liga.redes import average_precision

SCRIPT = os.path.join(RAIZ, "chamados", "j2.py")
RESULTADO = os.path.join(PASTA_SAIDA, "j2_resultado.json")
MODELO = os.path.join(PASTA_SAIDA, "j2.pt")


def abrir():
    dados.preparar()
    for a in (RESULTADO, MODELO):
        if os.path.exists(a):
            os.remove(a)


def desfazer():
    for a in (RESULTADO, MODELO):
        if os.path.exists(a):
            os.remove(a)


def _rodar_uma_vez():
    for a in (RESULTADO, MODELO):
        if os.path.exists(a):
            os.remove(a)
    p = subprocess.run([sys.executable, "-W", "ignore", "-c",
                        "import runpy; runpy.run_path(%r, run_name='__main__')" % SCRIPT],
                       cwd=RAIZ, capture_output=True, text=True)
    if p.returncode != 0 or not os.path.exists(RESULTADO):
        return None, (p.stderr.strip().splitlines() or ["erro ao rodar o script"])[-1]
    with open(RESULTADO, encoding="utf-8") as fh:
        return json.load(fh)["ap"], None


def conferir(aberto_em):
    r = []
    if not os.path.exists(SCRIPT):
        r.append((False, "nao achei chamados/j2.py: abra o chamado de novo (make cenario c=j2)"))
        return r
    ap1, erro = _rodar_uma_vez()
    if ap1 is None:
        r.append((False, "o script quebrou: %s" % erro))
        return r
    # confere que o AP relatado vem de um modelo treinado de verdade (sem numero na mao)
    pacote = carregar_modelo("j2")
    if pacote is None:
        r.append((False, "o script nao salvou o modelo: a rede precisa treinar de verdade (use salvar_modelo)"))
        return r
    modelo, media, desvio = pacote
    _, _, X_te, y_te, _ = dados.fraude()
    ap_real = average_precision(y_te, prever(modelo, media, desvio, X_te))
    base = baseline_fraude()
    if abs(ap_real - ap1) > 1e-6 or ap_real < base - 0.05 or ap_real > 0.99:
        r.append((False, "o AP relatado (%.3f) nao bate com o modelo salvo (%.3f): nao resolva fixando o numero"
                         % (ap1, ap_real)))
        return r
    r.append((True, "a rede treina de verdade (AP %.3f)" % ap_real))
    ap2, erro = _rodar_uma_vez()
    if ap2 is None:
        r.append((False, "o script quebrou na segunda rodada: %s" % erro))
        return r
    if abs(ap1 - ap2) > 1e-9:
        r.append((False, "dois treinos deram numeros diferentes (%.6f e %.6f): falta fixar a semente" % (ap1, ap2)))
    else:
        r.append((True, "dois treinos deram exatamente o mesmo AP (%.6f): agora e reproduzivel" % ap1))
    return r
