# -*- coding: utf-8 -*-
# Chamado p2: os temas se misturam no espaco do embedding. Corrija AQUI:
#     make rodar f=chamados/p2.py
#     make conferir c=p2
# O original fica em cenarios/p2/modelo.py.
import os

import numpy as np

from liga import dados, redes, semente
from liga.comum import PASTA_SAIDA

semente(0)
Xc, yc, textos, temas, vocab = dados.comentarios()

# BUG: o espaco do embedding e pequeno demais (1 numero so) -> os tres temas
# colapsam uns sobre os outros e os vizinhos ficam misturados.
oculta = 1
modelo, emb = redes.treinar_autoencoder(Xc, epocas=200, oculta=oculta, lr=0.01)

pureza = redes.pureza_vizinhos(emb, yc, k=5)
os.makedirs(PASTA_SAIDA, exist_ok=True)
np.save(os.path.join(PASTA_SAIDA, "p2_emb.npy"), emb.astype(np.float32))
print("dimensao do embedding:", emb.shape[1], " | pureza dos vizinhos: %.3f" % pureza)
