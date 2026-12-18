# -*- coding: utf-8 -*-
# Chamado s3: a decisao "vale a rede?" tem que sair de um numero medido no teste.
#     make rodar f=chamados/s3.py
#     make conferir c=s3
# O original fica em cenarios/s3/modelo.py.
import json
import os

import torch
import torch.nn as nn

from liga import dados, redes, semente
from liga.chamado import baseline_fraude, salvar_modelo, prever
from liga.comum import PASTA_SAIDA

semente(0)
X_tr, y_tr, X_te, y_te, colunas = dados.fraude()
media = X_tr.mean(0, keepdims=True)
desvio = X_tr.std(0, keepdims=True)
Xtr = (X_tr - media) / (desvio + 1e-8)

oculta = 16
modelo = redes.MLP(X_tr.shape[1], oculta)
perda_fn = nn.BCEWithLogitsLoss()
otim = torch.optim.Adam(modelo.parameters(), lr=0.01)
Xt = torch.as_tensor(Xtr, dtype=torch.float32)
yt = torch.as_tensor(y_tr, dtype=torch.float32)
for epoca in range(60):
    otim.zero_grad()
    perda = perda_fn(modelo(Xt), yt)
    perda.backward()
    otim.step()

salvar_modelo("s3", modelo, media, desvio, oculta)

# BUG: mede o AP da rede no TREINO (otimista), nao no teste. A regra fala do teste.
ap_rede = redes.average_precision(y_tr, prever(modelo, media, desvio, X_tr))
ap_classico = baseline_fraude()
ganho = ap_rede - ap_classico
decisao = "vale a rede" if ganho >= 0.03 else "fica no classico"

os.makedirs(PASTA_SAIDA, exist_ok=True)
with open(os.path.join(PASTA_SAIDA, "s3_resultado.json"), "w", encoding="utf-8") as fh:
    json.dump({"ap_rede": round(float(ap_rede), 6), "decisao": decisao}, fh)
print("AP rede %.3f  |  AP classico %.3f  |  ganho %.3f  ->  %s"
      % (ap_rede, ap_classico, ganho, decisao))
print("a rede tem %dx mais parametros que o classico"
      % round(redes.n_parametros(modelo) / 7))
