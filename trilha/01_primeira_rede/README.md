# 1️⃣ A primeira rede

> ⬅️ Anterior: [0. Ambiente](../00_ambiente/README.md) · [README principal](../../README.md) · Proxima: [2. Sobreajuste](../02_sobreajuste/README.md) ➡️ · Etapa 1 de 6

| | |
|---|---|
| **Notebook** | `notebooks/01_primeira_rede.ipynb` |
| **Voce constroi** | um MLP no antifraude, contra o modelo classico |
| **A prova** | `make conferir e=1` |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

Uma rede neural so se justifica quando ganha do modelo classico **na mesma regua**.
A fraude destes dados mora numa **interacao** (conta nova **e** valor alto; ou
madrugada **e** tentativa de cartao). A regressao logistica, sozinha, nao enxerga
interacao; uma rede com uma camada escondida, sim.

A regua e a *average precision* (PR-AUC), boa para evento raro como fraude.

## 🎥 Aulas

- [Modelagem Supervisionada - Classificacao](https://www.youtube.com/watch?v=iOxAR-nNzsw&list=PLG3GQy8QFLFg)
- [Pipeline de Machine Learning para Classificacao (Titanic)](https://www.youtube.com/watch?v=UDI1iL6KMgQ&list=PLG3GQy8QFLFg)
- [Avaliacao de Modelos](https://www.youtube.com/watch?v=nLCIvI3KPtw&list=PLG3GQy8QFLFg)

## ✍️ Sua vez

Rode o notebook: ele treina o baseline e o MLP, compara, grava o resultado e
confere. O defeito mais comum e esquecer de padronizar as entradas.

## ✅ Conferir

`make conferir e=1` — a rede alcanca o esperado e supera o baseline.

➡️ Siga para [2. Sobreajuste](../02_sobreajuste/README.md).
