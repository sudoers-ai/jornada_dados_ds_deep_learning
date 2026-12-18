# -*- coding: utf-8 -*-
# Chamado j1: a rede do antifraude nao aprende. Corrija AQUI e rode:
#     make rodar f=chamados/j1.py
# Depois confira:
#     make conferir c=j1
# O original fica em cenarios/j1/modelo.py.
import numpy as np
import torch
import torch.nn as nn

from liga import dados, redes, semente
from liga.chamado import salvar_modelo

semente(0)
X_tr, y_tr, X_te, y_te, colunas = dados.fraude()

# BUG: as entradas nao estao padronizadas (media 0, desvio 1 = escala nenhuma)
media = np.zeros((1, X_tr.shape[1]), np.float32)
desvio = np.ones((1, X_tr.shape[1]), np.float32)
Xtr = (X_tr - media) / (desvio + 1e-8)

oculta = 16
modelo = redes.MLP(X_tr.shape[1], oculta)
perda_fn = nn.BCEWithLogitsLoss()
otim = torch.optim.Adam(modelo.parameters(), lr=5.0)      # BUG: taxa altissima

Xt = torch.as_tensor(Xtr, dtype=torch.float32)
yt = torch.as_tensor(y_tr, dtype=torch.float32)
for epoca in range(60):
    otim.zero_grad()
    perda = perda_fn(modelo(Xt), yt)
    perda.backward()
    otim.step()
    if epoca % 10 == 0:
        print("epoca %2d  perda %.4f" % (epoca, float(perda)))

salvar_modelo("j1", modelo, media, desvio, oculta)
print("treino terminou. perda final:", float(perda))
