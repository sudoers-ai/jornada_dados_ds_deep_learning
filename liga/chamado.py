# -*- coding: utf-8 -*-
"""
Ferramentas dos chamados do dia a dia (cenarios/). Os scripts do aluno e a
conferencia usam as MESMAS funcoes, para o modelo salvar e recarregar do mesmo
jeito. Guarda o modelo treinado em saida/<nome>.pt (state_dict + a escala).
"""
import os

import numpy as np

from liga.comum import PASTA_SAIDA


def salvar_modelo(nome, modelo, media, desvio, oculta):
    import torch
    os.makedirs(PASTA_SAIDA, exist_ok=True)
    caminho = os.path.join(PASTA_SAIDA, nome + ".pt")
    torch.save({"state_dict": modelo.state_dict(),
                "media": np.asarray(media, np.float32),
                "desvio": np.asarray(desvio, np.float32),
                "oculta": int(oculta),
                "entradas": int(media.shape[-1])}, caminho)
    return caminho


def carregar_modelo(nome):
    """Devolve (modelo, media, desvio) ou None se o arquivo nao existir."""
    import torch
    from liga.redes import MLP
    caminho = os.path.join(PASTA_SAIDA, nome + ".pt")
    if not os.path.exists(caminho):
        return None
    pacote = torch.load(caminho, weights_only=False)
    modelo = MLP(pacote["entradas"], pacote["oculta"])
    modelo.load_state_dict(pacote["state_dict"])
    modelo.eval()
    return modelo, np.asarray(pacote["media"], np.float32), np.asarray(pacote["desvio"], np.float32)


def prever(modelo, media, desvio, X):
    import torch
    Xp = (np.asarray(X, np.float32) - media) / (desvio + 1e-8)
    with torch.no_grad():
        return torch.sigmoid(modelo(torch.as_tensor(Xp, dtype=torch.float32))).numpy()


def baseline_fraude():
    """O AP do modelo classico no antifraude (a regua a bater)."""
    from sklearn.linear_model import LogisticRegression
    from liga import dados
    from liga.redes import padronizar, average_precision
    X_tr, y_tr, X_te, y_te, _ = dados.fraude()
    Xtr_p, Xte_p = padronizar(X_tr, X_te)
    m = LogisticRegression(max_iter=1000).fit(Xtr_p, y_tr)
    return average_precision(y_te, m.predict_proba(Xte_p)[:, 1])
