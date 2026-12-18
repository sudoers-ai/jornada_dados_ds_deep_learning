# -*- coding: utf-8 -*-
# Chamado s1: o modelo nao cabe no servidor (200 parametros no maximo). Corrija AQUI:
#     make rodar f=chamados/s1.py
#     make conferir c=s1
# O original fica em cenarios/s1/modelo.py.
import torch
import torch.nn as nn

from liga import dados, redes, semente
from liga.chamado import salvar_modelo, prever

semente(0)
X_tr, y_tr, X_te, y_te, colunas = dados.fraude()
media = X_tr.mean(0, keepdims=True)
desvio = X_tr.std(0, keepdims=True)
Xtr = (X_tr - media) / (desvio + 1e-8)

# BUG: rede gigante -> parametros demais para o orcamento do servidor (200)
oculta = 128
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

salvar_modelo("s1", modelo, media, desvio, oculta)
ap_te = redes.average_precision(y_te, prever(modelo, media, desvio, X_te))
print("parametros: %d  |  AP teste: %.3f" % (redes.n_parametros(modelo), ap_te))
