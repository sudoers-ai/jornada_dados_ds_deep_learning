# -*- coding: utf-8 -*-
"""s3: a decisao rede x classico tem que sair de um AP medido no teste."""
import datetime
import json
import os

from liga.chamado import baseline_fraude, carregar_modelo, prever
from liga.comum import PASTA_SAIDA
from liga import dados
from liga.redes import average_precision

# a regra combinada: a rede so compensa com ganho de AP de pelo menos isto, no teste
GANHO_MINIMO = 0.03

RESULTADO = os.path.join(PASTA_SAIDA, "s3_resultado.json")
MODELO = os.path.join(PASTA_SAIDA, "s3.pt")


def abrir():
    dados.preparar()
    for a in (RESULTADO, MODELO):
        if os.path.exists(a):
            os.remove(a)


def desfazer():
    for a in (RESULTADO, MODELO):
        if os.path.exists(a):
            os.remove(a)


def conferir(aberto_em):
    r = []
    pacote = carregar_modelo("s3")
    if pacote is None or not os.path.exists(RESULTADO):
        r.append((False, "o script ainda nao rodou direito: rode (make rodar f=chamados/s3.py)"))
        return r
    if datetime.datetime.fromtimestamp(os.path.getmtime(RESULTADO)) < aberto_em:
        r.append((False, "o resultado e de antes de abrir o chamado: rode o script de novo"))
        return r
    r.append((True, "a rede foi treinada e a decisao gravada depois de abrir o chamado"))

    with open(RESULTADO, encoding="utf-8") as fh:
        dado = json.load(fh)
    modelo, media, desvio = pacote
    _, _, X_te, y_te, _ = dados.fraude()
    ap_teste = average_precision(y_te, prever(modelo, media, desvio, X_te))

    ap_gravado = float(dado.get("ap_rede", -1))
    if abs(ap_gravado - ap_teste) > 1e-4:
        r.append((False, "o AP gravado (%.3f) nao e o do teste (%.3f): meca o AP da rede no TESTE, "
                         "nao no treino" % (ap_gravado, ap_teste)))
        return r
    r.append((True, "o AP gravado (%.3f) e o do teste, recalculado da rede salva" % ap_teste))

    base = baseline_fraude()
    ganho = ap_teste - base
    certa = "vale a rede" if ganho >= GANHO_MINIMO else "fica no classico"
    decisao = str(dado.get("decisao", "")).strip().lower()
    if decisao != certa:
        r.append((False, "o ganho sobre o classico e %.3f (regra: >= %.2f -> '%s'), mas a decisao gravada "
                         "foi '%s'" % (ganho, GANHO_MINIMO, certa, decisao or "(vazia)")))
    else:
        r.append((True, "ganho de %.3f sobre o classico -> decisao correta: '%s'" % (ganho, certa)))
    return r
