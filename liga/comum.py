# -*- coding: utf-8 -*-
"""Base comum: a raiz, as cores do terminal e a semente do treino."""
import os
import random

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASTA_SAIDA = os.path.join(RAIZ, "saida")

# cores ANSI (verde, amarelo, vermelho, cinza, negrito, fim)
V, A, R, C, N, F = "\033[92m", "\033[93m", "\033[91m", "\033[90m", "\033[1m", "\033[0m"


def semente(s=0):
    """Fixa TUDO que pode variar, para o treino dar o mesmo numero sempre.

    Uma thread so: na CPU, o resultado nao muda com o numero de nucleos.
    """
    os.environ["PYTHONHASHSEED"] = str(s)
    random.seed(s)
    import numpy as np
    np.random.seed(s)
    try:
        import torch
        torch.manual_seed(s)
        torch.use_deterministic_algorithms(True)
        torch.set_num_threads(1)
    except ImportError:
        pass


def arredondar(valor, casas=4):
    return round(float(valor), casas)
