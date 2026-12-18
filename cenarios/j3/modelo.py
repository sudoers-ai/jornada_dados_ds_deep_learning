# -*- coding: utf-8 -*-
# Chamado j3: o modelo recarregado pontua diferente do treino. Corrija AQUI:
#     make rodar f=chamados/j3.py
#     make conferir c=j3
# O original fica em cenarios/j3/modelo.py.
import json
import os

import torch
import torch.nn as nn

from liga import dados, redes, semente
from liga.chamado import carregar_modelo, prever, salvar_modelo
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
for _ in range(60):
    otim.zero_grad()
    perda = perda_fn(modelo(Xt), yt)
    perda.backward()
    otim.step()

# os pedidos novos para pontuar (um lote fixo)
eval = X_te[:50]

# notas no treino (escala do treino, certo)
notas_treino = prever(modelo, media, desvio, eval)
salvar_modelo("j3", modelo, media, desvio, oculta)

# ---- pontuar pedidos novos: recarrega o modelo ----
modelo2, media2, desvio2 = carregar_modelo("j3")
# BUG: recalcula a escala a partir do proprio lote, ignorando a escala do treino
media_lote = eval.mean(0, keepdims=True)
desvio_lote = eval.std(0, keepdims=True)
notas_recarregado = prever(modelo2, media_lote, desvio_lote, eval)

os.makedirs(PASTA_SAIDA, exist_ok=True)
with open(os.path.join(PASTA_SAIDA, "j3_notas.json"), "w", encoding="utf-8") as fh:
    json.dump({"treino": [round(float(x), 6) for x in notas_treino],
               "recarregado": [round(float(x), 6) for x in notas_recarregado]}, fh)
print("diferenca maxima treino x recarregado:",
      round(float(max(abs(a - b) for a, b in zip(notas_treino, notas_recarregado))), 6))
