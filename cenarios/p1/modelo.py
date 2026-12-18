# -*- coding: utf-8 -*-
# Chamado p1: a rede decora o treino e vai mal no resto. Corrija AQUI:
#     make rodar f=chamados/p1.py
#     make conferir c=p1
# O original fica em cenarios/p1/modelo.py.
import torch
import torch.nn as nn

from liga import dados, redes, semente
from liga.chamado import salvar_modelo, prever

semente(0)
X_tr, y_tr, X_te, y_te, colunas = dados.fraude()
media = X_tr.mean(0, keepdims=True)
desvio = X_tr.std(0, keepdims=True)
Xtr = (X_tr - media) / (desvio + 1e-8)

# BUG: rede larga demais, muitas epocas e NENHUM freio -> a rede decora o treino
oculta = 128
modelo = redes.MLP(X_tr.shape[1], oculta)
perda_fn = nn.BCEWithLogitsLoss()
otim = torch.optim.Adam(modelo.parameters(), lr=0.01, weight_decay=0.0)   # BUG: sem regularizacao

Xt = torch.as_tensor(Xtr, dtype=torch.float32)
yt = torch.as_tensor(y_tr, dtype=torch.float32)
for epoca in range(400):                                                  # BUG: epocas demais
    otim.zero_grad()
    perda = perda_fn(modelo(Xt), yt)
    perda.backward()
    otim.step()

salvar_modelo("p1", modelo, media, desvio, oculta)
ap_tr = redes.average_precision(y_tr, prever(modelo, media, desvio, X_tr))
ap_te = redes.average_precision(y_te, prever(modelo, media, desvio, X_te))
print("AP treino %.3f  |  AP teste %.3f  |  folga %.3f" % (ap_tr, ap_te, ap_tr - ap_te))
