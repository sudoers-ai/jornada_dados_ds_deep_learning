# -*- coding: utf-8 -*-
"""
As redes da trilha, todas pequenas e de CPU. Cada funcao fixa a semente e
treina sem DataLoader (lotes por uma permutacao com semente), para o resultado
ser o MESMO em qualquer maquina.

Nenhuma rede aqui e grande: sao segundos a poucos minutos de treino na CPU.
"""
import numpy as np
import torch
import torch.nn as nn

from liga.comum import semente


# ------------------------------------------------------------------ util
def padronizar(X_treino, X_teste):
    """Media 0 e desvio 1, com a estatistica SO do treino."""
    media = X_treino.mean(0, keepdims=True)
    desvio = X_treino.std(0, keepdims=True) + 1e-8
    return (X_treino - media) / desvio, (X_teste - media) / desvio


def _t(a, tipo=torch.float32):
    return torch.as_tensor(np.asarray(a), dtype=tipo)


def average_precision(y, p):
    """PR-AUC (a mesma regua do antifraude), sem sklearn."""
    y = np.asarray(y)
    ordem = np.argsort(-np.asarray(p), kind="stable")
    y = y[ordem]
    tp = np.cumsum(y)
    fp = np.cumsum(1 - y)
    precisao = tp / (tp + fp)
    total = y.sum()
    if total == 0:
        return 0.0
    recall = tp / total
    recall_ant = np.concatenate([[0.0], recall[:-1]])
    return float(np.sum(precisao * (recall - recall_ant)))


def n_parametros(modelo):
    return int(sum(p.numel() for p in modelo.parameters()))


# ------------------------------------------------------------------ MLP (tabular)
class MLP(nn.Module):
    def __init__(self, entradas, oculta=16):
        super().__init__()
        self.rede = nn.Sequential(nn.Linear(entradas, oculta), nn.ReLU(), nn.Linear(oculta, 1))

    def forward(self, x):
        return self.rede(x).squeeze(1)


def treinar_mlp(X_treino, y_treino, X_teste, y_teste, epocas=60, oculta=16,
                lr=0.01, weight_decay=0.0, paciencia=None, semente_valor=0):
    """Treina um MLP e devolve (modelo, historico). Historico por epoca:
    perda de treino e AP de validacao (uma fatia do treino). Para cedo se
    'paciencia' for dada e a validacao nao melhorar."""
    semente(semente_valor)
    Xtr, Xte = padronizar(X_treino, X_teste)
    Xtr, yte = _t(Xtr), y_teste
    ytr = _t(y_treino)
    # fatia de validacao (ultimos 20% do treino, fixa)
    corte = int(0.8 * len(Xtr))
    Xt, Xv = Xtr[:corte], Xtr[corte:]
    yt, yv = ytr[:corte], ytr[corte:]
    modelo = MLP(X_treino.shape[1], oculta)
    perda_fn = nn.BCEWithLogitsLoss()
    otim = torch.optim.Adam(modelo.parameters(), lr=lr, weight_decay=weight_decay)
    hist = {"perda_treino": [], "ap_treino": [], "ap_val": [],
            # o desenho do treino fica no histórico: a conferência precisa saber qual foi o freio
            "epocas": int(epocas), "oculta": int(oculta), "lr": float(lr), "weight_decay": float(weight_decay),
            "paciencia": None if paciencia is None else int(paciencia)}
    melhor, melhor_estado, sem_melhora = -1.0, None, 0
    for _ in range(epocas):
        modelo.train()
        otim.zero_grad()
        saida = modelo(Xt)
        perda = perda_fn(saida, yt)
        perda.backward()
        otim.step()
        modelo.eval()
        with torch.no_grad():
            p_tr = torch.sigmoid(modelo(Xt)).numpy()
            p_v = torch.sigmoid(modelo(Xv)).numpy()
        hist["perda_treino"].append(float(perda.item()))
        hist["ap_treino"].append(average_precision(yt.numpy(), p_tr))
        ap_v = average_precision(yv.numpy(), p_v)
        hist["ap_val"].append(ap_v)
        if paciencia is not None:
            if ap_v > melhor + 1e-4:
                melhor, melhor_estado, sem_melhora = ap_v, {k: v.clone() for k, v in modelo.state_dict().items()}, 0
            else:
                sem_melhora += 1
                if sem_melhora >= paciencia:
                    break
    if paciencia is not None and melhor_estado is not None:
        modelo.load_state_dict(melhor_estado)
    modelo.eval()
    with torch.no_grad():
        p_te = torch.sigmoid(modelo(_t(Xte))).numpy()
    hist["ap_teste"] = average_precision(yte, p_te)
    hist["epocas_rodadas"] = len(hist["perda_treino"])
    return modelo, hist


# ------------------------------------------------------------------ CNN (imagens)
class CNN(nn.Module):
    def __init__(self, classes=4, lado=16):
        super().__init__()
        self.extrator = nn.Sequential(
            nn.Conv2d(1, 8, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
            nn.Conv2d(8, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2))
        self.cabeca = nn.Linear(16 * (lado // 4) * (lado // 4), classes)

    def forward(self, x):
        x = self.extrator(x)
        return self.cabeca(x.flatten(1))


def _acuracia(modelo, X, y):
    modelo.eval()
    with torch.no_grad():
        pred = modelo(_t(X)).argmax(1).numpy()
    return float((pred == np.asarray(y)).mean())


def acuracia(modelo, X, y):
    """Fracao de acertos do modelo nestes exemplos."""
    return _acuracia(modelo, X, y)


def pesos(parte):
    """Uma copia dos pesos de uma parte da rede, para comparar depois."""
    return {nome: valor.clone() for nome, valor in parte.state_dict().items()}


def mesmos_pesos(parte, copia):
    """A parte da rede tem exatamente os pesos da copia?"""
    atual = parte.state_dict()
    return set(atual) == set(copia) and all(
        atual[nome].shape == valor.shape and bool(torch.equal(atual[nome], valor)) for nome, valor in copia.items())


def treinar_cnn(X_treino, y_treino, X_teste, y_teste, classes, epocas=8, lote=64,
                lr=0.01, modelo=None, so_cabeca=False, semente_valor=0):
    """Treina uma CNN pequena. Se 'modelo' vier pronto e so_cabeca=True, treina
    APENAS a cabeca (transferencia: o extrator vem de outra tarefa)."""
    semente(semente_valor)
    if modelo is None:
        modelo = CNN(classes, X_treino.shape[-1])
    if so_cabeca:
        for p in modelo.extrator.parameters():
            p.requires_grad = False
    perda_fn = nn.CrossEntropyLoss()
    treinaveis = [p for p in modelo.parameters() if p.requires_grad]
    otim = torch.optim.Adam(treinaveis, lr=lr)
    n = len(y_treino)
    g = np.random.default_rng(semente_valor)
    Xt, yt = _t(X_treino), _t(y_treino, torch.long)
    for _ in range(epocas):
        modelo.train()
        for ini in range(0, n, lote):
            idx = slice(ini, ini + lote)
            otim.zero_grad()
            perda = perda_fn(modelo(Xt[idx]), yt[idx])
            perda.backward()
            otim.step()
        # embaralha o treino de forma deterministica entre as epocas
        ordem = g.permutation(n)
        Xt, yt = Xt[ordem], yt[ordem]
    return modelo, _acuracia(modelo, X_teste, y_teste)


# ------------------------------------------------------------- autoencoder (texto)
class AutoEncoder(nn.Module):
    def __init__(self, entradas, oculta=8):
        super().__init__()
        self.codificar = nn.Sequential(nn.Linear(entradas, oculta), nn.ReLU())
        self.decodificar = nn.Linear(oculta, entradas)

    def forward(self, x):
        return self.decodificar(self.codificar(x))


def treinar_autoencoder(X, epocas=200, oculta=8, lr=0.01, semente_valor=0):
    """Treina um autoencoder e devolve (modelo, embeddings)."""
    semente(semente_valor)
    modelo = AutoEncoder(X.shape[1], oculta)
    perda_fn = nn.MSELoss()
    otim = torch.optim.Adam(modelo.parameters(), lr=lr)
    Xt = _t(X)
    for _ in range(epocas):
        modelo.train()
        otim.zero_grad()
        perda = perda_fn(modelo(Xt), Xt)
        perda.backward()
        otim.step()
    modelo.eval()
    with torch.no_grad():
        emb = modelo.codificar(Xt).numpy()
    return modelo, emb


def pureza_vizinhos(emb, y, k=5):
    """Fracao dos k vizinhos mais proximos (cosseno) que sao do mesmo tema."""
    emb = np.asarray(emb, np.float64)
    norma = np.linalg.norm(emb, axis=1, keepdims=True) + 1e-12
    unit = emb / norma
    sim = unit @ unit.T
    np.fill_diagonal(sim, -np.inf)
    y = np.asarray(y)
    acertos = 0
    for i in range(len(y)):
        viz = np.argpartition(-sim[i], k)[:k]
        acertos += int((y[viz] == y[i]).sum())
    return float(acertos / (len(y) * k))
