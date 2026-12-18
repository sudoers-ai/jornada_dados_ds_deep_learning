# 0️⃣ Ambiente e dados

> [README principal](../../README.md) · Proxima: [1. A primeira rede](../01_primeira_rede/README.md) ➡️ · Preparo (nao conta no placar)

| | |
|---|---|
| **Notebook** | `notebooks/00_ambiente.ipynb` |
| **Voce faz** | sobe o laboratorio e gera os dados |
| **A prova** | `make conferir e=0` |
| **Tempo** | 15 minutos |

## 🎯 Por que esta etapa existe

A Liga recebe fotos de produtos devolvidos e milhares de comentarios. Ninguem
le tudo. Nesta disciplina voce constroi **redes pequenas, de CPU**, para ajudar.

Antes de treinar, duas garantias: o laboratorio no ar (JupyterLab + PyTorch) e os
**dados iguais em qualquer maquina** (um gerador com semente fixa). Esta etapa e
preparo: nao conta no placar, mas sem ela nada mais roda.

## 🚀 Passo a passo

1. `make verificar` — confere Docker, a porta e a memoria.
2. `make subir` — sobe o JupyterLab e gera os tres conjuntos de dados.
3. Abra o JupyterLab e rode o `00_ambiente.ipynb` inteiro.

## ✍️ Sua vez

No fim do notebook, a celula grava quantos pedidos de treino existem e confere.

## ✅ Conferir

`make conferir e=0` — os dados estao no lugar e o notebook rodou.

➡️ Siga para [1. A primeira rede](../01_primeira_rede/README.md).
