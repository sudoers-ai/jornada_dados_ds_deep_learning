# -*- coding: utf-8 -*-
# Chamado s2: com 90 rotulos, do zero nao chega na barra de acerto. Corrija AQUI:
#     make rodar f=chamados/s2.py
#     make conferir c=s2
# O original fica em cenarios/s2/modelo.py.
import os

import torch

from liga import dados, redes, semente
from liga.comum import PASTA_SAIDA

img = dados.imagens()
Xg, yg = img["Xg_treino"], img["yg_treino"]                       # base grande (etiquetas antigas)
Xn_tr, yn_tr = img["Xn_treino"], img["yn_treino"]                 # tarefa nova: so 90 rotulos
Xn_te, yn_te = img["Xn_teste"], img["yn_teste"]

# BUG: treina do zero so com os 90 rotulos -> acerto fraco (dados de menos)
modelo, acc = redes.treinar_cnn(Xn_tr, yn_tr, Xn_te, yn_te, classes=3, epocas=12, lr=0.01)

os.makedirs(PASTA_SAIDA, exist_ok=True)
torch.save({"state_dict": modelo.state_dict(), "classes": 3, "lado": int(Xn_tr.shape[-1])},
           os.path.join(PASTA_SAIDA, "s2.pt"))
print("acerto na tarefa nova: %.3f" % acc)
