# -*- coding: utf-8 -*-
"""s2: com 90 rotulos, treinar do zero nao chega; transferir o extrator chega."""
import datetime
import os

import numpy as np

from liga.comum import PASTA_SAIDA
from liga import dados

# a barra de acerto que o modelo entregue precisa passar no teste da tarefa nova
BARRA = 0.85

MODELO = os.path.join(PASTA_SAIDA, "s2.pt")


def abrir():
    dados.preparar()
    if os.path.exists(MODELO):
        os.remove(MODELO)


def desfazer():
    if os.path.exists(MODELO):
        os.remove(MODELO)


def _acerto_salvo():
    import torch
    from liga import redes
    pacote = torch.load(MODELO, weights_only=False)
    modelo = redes.CNN(classes=int(pacote["classes"]), lado=int(pacote["lado"]))
    modelo.load_state_dict(pacote["state_dict"])
    modelo.eval()
    img = dados.imagens()
    Xn_te, yn_te = img["Xn_teste"], img["yn_teste"]
    with torch.no_grad():
        pred = modelo(torch.as_tensor(np.asarray(Xn_te), dtype=torch.float32)).argmax(1).numpy()
    return float((pred == np.asarray(yn_te)).mean())


def conferir(aberto_em):
    r = []
    if not os.path.exists(MODELO):
        r.append((False, "o modelo ainda nao foi salvo: rode o script (make rodar f=chamados/s2.py)"))
        return r
    if datetime.datetime.fromtimestamp(os.path.getmtime(MODELO)) < aberto_em:
        r.append((False, "o modelo salvo e de antes de abrir o chamado: rode o script de novo"))
        return r
    r.append((True, "o modelo foi salvo depois de abrir o chamado"))
    acerto = _acerto_salvo()
    if acerto < BARRA:
        r.append((False, "o acerto na tarefa nova e %.3f, abaixo da barra de %.2f: com 45 rotulos, "
                         "do zero nao chega. Reaproveite o extrator da rede grande" % (acerto, BARRA)))
    else:
        r.append((True, "o modelo passou da barra: acerto %.3f (barra %.2f) com so 90 rotulos" % (acerto, BARRA)))
    return r
