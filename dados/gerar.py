# -*- coding: utf-8 -*-
"""
Gera TODOS os dados da disciplina, com semente fixa: o mesmo arquivo em
qualquer maquina. So usa numpy (sem PyTorch), para a geracao nao depender de
GPU nem de nucleos. Escreve em dados/gerados/ (fora do git).

    python -m dados.gerar          # gera tudo (ou so o que falta)
    python -m dados.gerar --forcar # refaz tudo

Tres conjuntos, todos inventados (nenhum dado real de cliente):

  fraude.npz        tabela do antifraude: X numerico + rotulo is_fraude.
                    A fraude depende de uma INTERACAO (nao-linear), entao uma
                    rede pequena supera a regressao logistica.
  imagens.npz       etiquetas de produto desenhadas: 4 formas em cinza 16x16,
                    com ruido e posicao variavel. Base grande (pre-treino) e
                    uma tarefa nova pequena (transferencia).
  comentarios.npz   comentarios de produto por tema (entrega/produto/atendimento),
                    ja em saco-de-palavras. Os vizinhos de um comentario sao do
                    mesmo tema.
"""
import argparse
import os

import numpy as np

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASTA = os.path.join(RAIZ, "dados", "gerados")
ARQUIVOS = ("fraude.npz", "imagens.npz", "comentarios.npz")


# ---------------------------------------------------------------- antifraude
def gerar_fraude(rng, n=5000):
    """Pedidos da Liga. A fraude mora numa INTERACAO: nenhuma coluna sozinha a
    denuncia, so a combinacao. Por isso o modelo linear vai mal e a rede, bem."""
    valor = rng.gamma(2.0, 120.0, n)                      # valor do pedido
    hora = rng.integers(0, 24, n).astype(float)           # hora da compra
    idade_conta = rng.gamma(2.0, 180.0, n)                # dias de conta
    n_tentativas = rng.poisson(0.4, n).astype(float)      # tentativas de cartao
    dist_entrega = rng.gamma(2.0, 40.0, n)                # km ate a entrega
    itens = rng.integers(1, 8, n).astype(float)

    # dois gatilhos binarios, cada um com 50% de chance, independentes:
    conta_nova = (idade_conta < 120).astype(float)        # ~ metade
    caro = (valor > 210).astype(float)                    # ~ metade
    # XNOR: risco alto quando os DOIS batem ou NENHUM bate (pura interacao).
    # Sozinho, nem conta_nova nem caro dizem nada -> o modelo linear nao enxerga.
    combina = (conta_nova == caro).astype(float)
    madrugada = (hora < 6).astype(float)

    risco = (-3.6
             + 2.6 * combina
             + 1.4 * madrugada * (n_tentativas > 0)
             + 0.4 * (dist_entrega > 160)
             + rng.normal(0, 0.4, n))
    prob = 1.0 / (1.0 + np.exp(-risco))
    y = (rng.random(n) < prob).astype(np.int64)

    X = np.column_stack([valor, hora, idade_conta, n_tentativas, dist_entrega, itens]).astype(np.float32)
    colunas = ["valor", "hora", "idade_conta", "n_tentativas", "dist_entrega", "itens"]
    # divisao fixa: 80% treino, 20% teste
    corte = int(0.8 * n)
    return dict(X_treino=X[:corte], y_treino=y[:corte], X_teste=X[corte:], y_teste=y[corte:],
                colunas=np.array(colunas))


# ------------------------------------------------------------------- imagens
def _desenhar(rng, forma, lado=16):
    """Uma forma em cinza (1 canal), com posicao, tamanho e ruido variaveis."""
    img = np.zeros((lado, lado), np.float32)
    tam = rng.integers(7, 11)
    y0 = rng.integers(1, lado - tam)
    x0 = rng.integers(1, lado - tam)
    yy, xx = np.mgrid[0:lado, 0:lado]
    cy, cx = y0 + tam / 2.0, x0 + tam / 2.0
    if forma == 0:                                        # circulo
        img[((yy - cy) ** 2 + (xx - cx) ** 2) <= (tam / 2.0) ** 2] = 1.0
    elif forma == 1:                                      # quadrado
        img[y0:y0 + tam, x0:x0 + tam] = 1.0
    elif forma == 2:                                      # triangulo
        for i in range(tam):
            largura = int((i + 1) * tam / tam)
            meio = int(cx)
            img[y0 + tam - 1 - i, max(x0, meio - i):min(lado, meio + i + 1)] = 1.0
    else:                                                 # cruz / mais
        img[y0:y0 + tam, int(cx)] = 1.0
        img[int(cy), x0:x0 + tam] = 1.0
    img += rng.normal(0, 0.08, img.shape).astype(np.float32)
    return np.clip(img, 0.0, 1.0)


def _lote(rng, classes, por_classe, lado=16):
    X, y = [], []
    for c in range(classes):
        for _ in range(por_classe):
            X.append(_desenhar(rng, c, lado))
            y.append(c)
    X = np.array(X, np.float32)[:, None, :, :]            # (n, 1, lado, lado)
    y = np.array(y, np.int64)
    ordem = rng.permutation(len(y))
    return X[ordem], y[ordem]


def gerar_imagens(rng):
    # tarefa GRANDE (4 formas, muitos exemplos): o pre-treino
    Xg, yg = _lote(rng, 4, 500)
    cg = int(0.8 * len(yg))
    # tarefa NOVA pequena (so 3 formas, poucos rotulos): a transferencia
    Xn, yn = _lote(rng, 3, 120)
    cn_treino = 90                                         # SO 90 rotulos de treino
    return dict(
        Xg_treino=Xg[:cg], yg_treino=yg[:cg], Xg_teste=Xg[cg:], yg_teste=yg[cg:],
        Xn_treino=Xn[:cn_treino], yn_treino=yn[:cn_treino],
        Xn_teste=Xn[cn_treino:], yn_teste=yn[cn_treino:])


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


def gerar_comentarios(rng, por_tema=200):
    temas = list(TEMAS)
    vocab = sorted({p for frases in TEMAS.values() for f in frases for p in f.split()})
    idx = {p: i for i, p in enumerate(vocab)}
    textos, X, y = [], [], []
    for t, tema in enumerate(temas):
        frases = TEMAS[tema]
        for _ in range(por_tema):
            k = rng.integers(2, 4)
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


def gerar(forcar=False):
    os.makedirs(PASTA, exist_ok=True)
    tarefas = [("fraude.npz", gerar_fraude, 12345),
               ("imagens.npz", gerar_imagens, 777),
               ("comentarios.npz", gerar_comentarios, 2026)]
    for nome, fn, semente in tarefas:
        destino = os.path.join(PASTA, nome)
        if os.path.exists(destino) and not forcar:
            print("  ja existe:", nome)
            continue
        dados = fn(np.random.default_rng(semente))
        np.savez_compressed(destino, **dados)
        print("  gerado:   ", nome)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--forcar", action="store_true")
    gerar(ap.parse_args().forcar)
