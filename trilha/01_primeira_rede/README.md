# 1️⃣ A primeira rede

> ⬅️ Anterior: [0. Ambiente](../00_ambiente/README.md) · [README principal](../../README.md) · Próxima: [2. Sobreajuste](../02_sobreajuste/README.md) ➡️ · Etapa 1 de 6

| | |
|---|---|
| **Notebook** | `notebooks/01_primeira_rede.ipynb` |
| **Você constrói** | um MLP no antifraude, contra o modelo clássico |
| **A prova** | `make conferir e=1` |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

Uma rede neural só se justifica quando ganha do modelo clássico **na mesma régua**.
A fraude destes dados mora numa **interação** (conta nova **e** valor alto; ou
madrugada **e** tentativa de cartão). A regressão logística, sozinha, não enxerga
interação; uma rede com uma camada escondida, sim.

A régua e a *average precision* (PR-AUC), boa para evento raro como fraude.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [O que é Modelagem Supervisionada?](https://www.youtube.com/shorts/5gNOQGZpNLY) — corte rápido
- [Aula 02 - Modelagem Supervisionada - Classificação](https://www.youtube.com/watch?v=iOxAR-nNzsw)
- [Aula 19 - Pipeline de Machine Learning para Classificação (Titanic)](https://www.youtube.com/watch?v=UDI1iL6KMgQ)
- [Aula 04 - Avaliação de Modelos](https://www.youtube.com/watch?v=nLCIvI3KPtw)
<!-- videos:fim -->

## ✍️ Sua vez

Rode o notebook: ele treina o baseline e o MLP, compara, grava o resultado e
confere. O defeito mais comum e esquecer de padronizar as entradas.

## ✅ Conferir

`make conferir e=1` — a rede alcanca o esperado e supera o baseline.

➡️ Siga para [2. Sobreajuste](../02_sobreajuste/README.md).
