# -*- coding: utf-8 -*-
# Chamado p3: acuracia alta, mas o modelo nao pega fraude. Corrija AQUI:
#     make rodar f=chamados/p3.py
#     make conferir c=p3
# O original fica em cenarios/p3/modelo.py.
import numpy as np
import torch
import torch.nn as nn

from liga import dados, redes, semente
from liga.chamado import salvar_modelo, prever

semente(0)
X_tr, y_tr, X_te, y_te, colunas = dados.fraude()
media = X_tr.mean(0, keepdims=True)
desvio = X_tr.std(0, keepdims=True)
Xtr = (X_tr - media) / (desvio + 1e-8)

oculta = 16
modelo = redes.MLP(X_tr.shape[1], oculta)
perda_fn = nn.BCEWithLogitsLoss()
# BUG: taxa baixissima e pouquissimas epocas -> a rede mal sai do lugar e acaba
# dizendo "nao e fraude" para quase tudo. Como fraude e rara, a acuracia fica alta.
otim = torch.optim.Adam(modelo.parameters(), lr=0.0005)
Xt = torch.as_tensor(Xtr, dtype=torch.float32)
yt = torch.as_tensor(y_tr, dtype=torch.float32)
for epoca in range(5):
    otim.zero_grad()
    perda = perda_fn(modelo(Xt), yt)
    perda.backward()
    otim.step()

salvar_modelo("p3", modelo, media, desvio, oculta)
p = prever(modelo, media, desvio, X_te)
acuracia = float(((p > 0.5).astype(int) == y_te).mean())
print("acuracia no teste: %.3f" % acuracia)
