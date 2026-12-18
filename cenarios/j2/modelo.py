# -*- coding: utf-8 -*-
# Chamado j2: o treino da um numero diferente a cada execucao. Corrija AQUI:
#     make rodar f=chamados/j2.py   (rode duas vezes e compare)
#     make conferir c=j2
# O original fica em cenarios/j2/modelo.py.
import json
import os

import torch
import torch.nn as nn

from liga import dados, redes
from liga.chamado import salvar_modelo
from liga.comum import PASTA_SAIDA

# BUG: a semente nunca e fixada -> cada execucao comeca de pesos diferentes.
X_tr, y_tr, X_te, y_te, colunas = dados.fraude()
media = X_tr.mean(0, keepdims=True)
desvio = X_tr.std(0, keepdims=True)
Xtr = (X_tr - media) / (desvio + 1e-8)
Xte = (X_te - media) / (desvio + 1e-8)

oculta = 16
modelo = redes.MLP(X_tr.shape[1], oculta)
perda_fn = nn.BCEWithLogitsLoss()
otim = torch.optim.Adam(modelo.parameters(), lr=0.01)
Xt = torch.as_tensor(Xtr, dtype=torch.float32)
yt = torch.as_tensor(y_tr, dtype=torch.float32)
for _ in range(60):
    otim.zero_grad()
    perda = perda_fn(modelo(Xt), yt)
    perda.backward()
    otim.step()

modelo.eval()
with torch.no_grad():
    p = torch.sigmoid(modelo(torch.as_tensor(Xte, dtype=torch.float32))).numpy()
ap = redes.average_precision(y_te, p)
salvar_modelo("j2", modelo, media, desvio, oculta)
os.makedirs(PASTA_SAIDA, exist_ok=True)
with open(os.path.join(PASTA_SAIDA, "j2_resultado.json"), "w", encoding="utf-8") as fh:
    json.dump({"ap": round(float(ap), 6)}, fh)
print("AP deste treino:", round(float(ap), 6))
