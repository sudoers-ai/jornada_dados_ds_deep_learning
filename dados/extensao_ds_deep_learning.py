# -*- coding: utf-8 -*-
"""
Extensao do universo Liga Sudoers para a disciplina de Deep Learning &
Multimodal Analytics (ds_deep_learning).

O momento (universo v1, semente 42) entrega pessoas, produtos e pedidos. Esta
disciplina treina redes pequenas de CPU e precisa de tres conjuntos. Todos sao
DERIVADOS do momento, de forma deterministica, com semente propria (derivada de
42 e do nome da disciplina). Nada aqui altera uma linha do momento.

  fraude      os 5000 pedidos do momento viram uma tabela de antifraude: seis
              colunas (valor, hora, idade_conta, n_tentativas, dist_entrega,
              itens). O rotulo is_fraude e PLANTADO aqui, numa INTERACAO nao
              linear (conta nova E valor alto, no mesmo padrao do material
              original): nenhuma coluna sozinha denuncia, so a combinacao -
              por isso a regressao logistica vai mal e a rede, bem. E um rotulo
              didatico da disciplina, separado do rotulo de fraude do momento.
  imagens     "fotos por categoria": uma etiqueta 16x16 em cinza, sintetica,
              por categoria de produto do momento. A base GRANDE (pre-treino)
              usa 4 categorias; a tarefa NOVA pequena (transferencia) usa 3.
  comentarios comentarios de produto por tema (entrega/produto/atendimento), em
              saco-de-palavras. Conjunto didatico proprio da disciplina (o
              momento nao rotula os comentarios por tema).
"""
from __future__ import annotations

from datetime import datetime

import numpy as np

# semente propria: derivada da semente do universo (42) e do nome da disciplina
SEMENTE_FRAUDE = 42 * 1000 + 417
SEMENTE_IMAGENS = 42 * 1000 + 418
SEMENTE_COMENTARIOS = 42 * 1000 + 419

# capital de SP, para a distancia ate a entrega (a loja entrega de SP)
_SP = (-23.5505, -46.6333)


def _hora(iso):
    return datetime.fromisoformat(iso).hour


def _dias(dt_venda, created_at):
    return (datetime.fromisoformat(dt_venda) - datetime.fromisoformat(created_at)).days


# ---------------------------------------------------------------- antifraude
def gerar_fraude(u):
    """Os pedidos do momento como tabela de antifraude. O rotulo mora numa
    INTERACAO (XNOR de 'conta nova' e 'valor alto'): sozinhas, nenhuma coluna
    denuncia; so a combinacao. O modelo linear nao enxerga; a rede, sim."""
    rng = np.random.default_rng(SEMENTE_FRAUDE)
    pedidos = sorted(u.pedidos, key=lambda p: p["id"])
    pessoa = {p["id"]: p for p in u.pessoas}
    n = len(pedidos)

    valor = np.array([p["valor_total"] for p in pedidos], np.float64)
    hora = np.array([_hora(p["dt_venda"]) for p in pedidos], np.float64)
    idade_conta = np.array([_dias(p["dt_venda"], pessoa[p["id_pessoa"]]["created_at"])
                            for p in pedidos], np.float64)
    itens = np.array([sum(it["qtde"] for it in p["itens"]) for p in pedidos], np.float64)
    lat = np.array([float(p["auditoria"]["lat"]) for p in pedidos], np.float64)
    lon = np.array([float(p["auditoria"]["lon"]) for p in pedidos], np.float64)
    dist_entrega = np.sqrt((lat - _SP[0]) ** 2 + (lon - _SP[1]) ** 2) * 111.0  # ~km

    # coluna plantada: tentativas de cartao (nao existe no momento)
    n_tentativas = rng.poisson(0.4, n).astype(np.float64)

    # dois gatilhos binarios, cada um ~50% (corte na mediana), independentes:
    conta_nova = (idade_conta < np.median(idade_conta)).astype(np.float64)
    caro = (valor > np.median(valor)).astype(np.float64)
    # XNOR: risco alto quando os DOIS batem ou NENHUM bate (pura interacao).
    combina = (conta_nova == caro).astype(np.float64)
    madrugada = (hora < 6).astype(np.float64)
    longe = (dist_entrega > np.quantile(dist_entrega, 0.9)).astype(np.float64)

    risco = (-3.6
             + 2.6 * combina
             + 1.4 * madrugada * (n_tentativas > 0)
             + 0.4 * longe
             + rng.normal(0, 0.4, n))
    prob = 1.0 / (1.0 + np.exp(-risco))
    y = (rng.random(n) < prob).astype(np.int64)

    X = np.column_stack([valor, hora, idade_conta, n_tentativas, dist_entrega, itens]).astype(np.float32)
    colunas = ["valor", "hora", "idade_conta", "n_tentativas", "dist_entrega", "itens"]
    corte = int(0.8 * n)                                  # 80% treino, 20% teste
    return dict(X_treino=X[:corte], y_treino=y[:corte], X_teste=X[corte:], y_teste=y[corte:],
                colunas=np.array(colunas))


# ------------------------------------------------------------------- imagens
# "fotos por categoria": uma etiqueta 16x16 em cinza por categoria de produto.
# As etiquetas sao formas geometricas (a loja padroniza o icone da categoria).
# A tarefa NOVA reaproveita as MESMAS formas da base grande - e essa partilha
# de caracteristicas de baixo nivel que faz o transfer learning compensar.
def _desenhar(rng, forma, lado=16):
    """Uma forma em cinza (1 canal), com posicao, tamanho e ruido variaveis."""
    img = np.zeros((lado, lado), np.float32)
    tam = int(rng.integers(7, 11))
    y0 = int(rng.integers(1, lado - tam))
    x0 = int(rng.integers(1, lado - tam))
    yy, xx = np.mgrid[0:lado, 0:lado]
    cy, cx = y0 + tam / 2.0, x0 + tam / 2.0
    if forma == 0:                                        # circulo
        img[((yy - cy) ** 2 + (xx - cx) ** 2) <= (tam / 2.0) ** 2] = 1.0
    elif forma == 1:                                      # quadrado
        img[y0:y0 + tam, x0:x0 + tam] = 1.0
    elif forma == 2:                                      # triangulo
        for i in range(tam):
            meio = int(cx)
            img[y0 + tam - 1 - i, max(x0, meio - i):min(lado, meio + i + 1)] = 1.0
    else:                                                 # cruz / mais
        img[y0:y0 + tam, int(cx)] = 1.0
        img[int(cy), x0:x0 + tam] = 1.0
    img += rng.normal(0, 0.08, img.shape).astype(np.float32)
    return np.clip(img, 0.0, 1.0)


def _lote(rng, formas, por_classe, lado=16):
    X, y = [], []
    for classe, forma in enumerate(formas):
        for _ in range(por_classe):
            X.append(_desenhar(rng, forma, lado))
            y.append(classe)
    X = np.array(X, np.float32)[:, None, :, :]            # (n, 1, lado, lado)
    y = np.array(y, np.int64)
    ordem = rng.permutation(len(y))
    return X[ordem], y[ordem]


def gerar_imagens(u):
    """Fotos 16x16 por categoria de produto do momento. Base grande (4
    categorias, muitos rotulos, para o pre-treino) e uma tarefa NOVA pequena
    (3 categorias, poucos rotulos) que reaproveita as mesmas formas."""
    rng = np.random.default_rng(SEMENTE_IMAGENS)
    cats = [c["descricao"] for c in sorted(u.categorias, key=lambda c: c["id"])]
    cats_base = cats[:4]                                  # Eletronicos, Vestuario, Livros, Alimentos
    cats_nova = cats[4:7]                                 # Moveis, Informatica, Beleza
    # tarefa GRANDE (4 categorias, muitos exemplos): o pre-treino
    Xg, yg = _lote(rng, formas=[0, 1, 2, 3], por_classe=500)
    cg = int(0.8 * len(yg))
    # tarefa NOVA pequena (3 categorias, poucos rotulos): a transferencia.
    # usa as mesmas formas da base, o que permite reaproveitar o extrator.
    Xn, yn = _lote(rng, formas=[0, 1, 2], por_classe=120)
    cn_treino = 90                                        # SO 90 rotulos de treino
    return dict(
        Xg_treino=Xg[:cg], yg_treino=yg[:cg], Xg_teste=Xg[cg:], yg_teste=yg[cg:],
        Xn_treino=Xn[:cn_treino], yn_treino=yn[:cn_treino],
        Xn_teste=Xn[cn_treino:], yn_teste=yn[cn_treino:],
        categorias_base=np.array(cats_base), categorias_nova=np.array(cats_nova))


# -------------------------------------------------------------- comentarios
TEMAS = {
    "entrega": ("chegou atrasado", "entrega rapida", "veio no prazo", "demorou muito",
                "transportadora sumiu", "pacote atrasado", "entregue antes", "frete caro",
                "rastreamento parado", "chegou cedo"),
    "produto": ("qualidade otima", "veio quebrado", "material ruim", "produto excelente",
                "nao funciona", "muito bom", "veio com defeito", "durou pouco",
                "acabamento perfeito", "tamanho errado"),
    "atendimento": ("suporte educado", "ninguem respondeu", "atendente gentil", "demorou a responder",
                    "resolveram rapido", "pessimo atendimento", "tiraram minha duvida", "fui ignorado",
                    "equipe atenciosa", "nao resolveram"),
}


def gerar_comentarios(u, por_tema=200):
    """Comentarios por tema, em saco-de-palavras. Conjunto didatico da
    disciplina: o momento nao rotula comentario por tema."""
    rng = np.random.default_rng(SEMENTE_COMENTARIOS)
    temas = list(TEMAS)
    vocab = sorted({p for frases in TEMAS.values() for f in frases for p in f.split()})
    idx = {p: i for i, p in enumerate(vocab)}
    textos, X, y = [], [], []
    for t, tema in enumerate(temas):
        frases = TEMAS[tema]
        for _ in range(por_tema):
            k = int(rng.integers(2, 4))
            escolhidas = rng.choice(len(frases), size=k, replace=False)
            texto = " ".join(frases[i] for i in escolhidas)
            vetor = np.zeros(len(vocab), np.float32)
            for p in texto.split():
                vetor[idx[p]] += 1.0
            textos.append(texto)
            X.append(vetor)
            y.append(t)
    X = np.array(X, np.float32)
    y = np.array(y, np.int64)
    ordem = rng.permutation(len(y))
    return dict(X=X[ordem], y=y[ordem], textos=np.array(textos)[ordem],
                temas=np.array(temas), vocab=np.array(vocab))
