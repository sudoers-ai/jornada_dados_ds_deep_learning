# 6️⃣ Vale o custo?

> ⬅️ Anterior: [5. Transfer learning](../05_transfer_learning/README.md) · [README principal](../../README.md) · Etapa 6 de 6

| | |
|---|---|
| **Notebook** | `notebooks/06_vale_o_custo.ipynb` |
| **Você constrói** | a comparação rede x modelo clássico |
| **A prova** | `make conferir e=6` |
| **Tempo** | 35 minutos |

## 🎯 Por que esta etapa existe

A rede ganha do clássico quando há interação. Mas rede **custa mais**: mais tempo
de treino e muito mais **parâmetros** para guardar e servir. A decisão madura pesa
os **tres**: acerto, tempo e tamanho — não só o acerto. Aqui você mede e decide
**por uma regra**.

## 🎥 Aulas

- [Avaliação de Modelos](https://www.youtube.com/watch?v=nLCIvI3KPtw&list=PLG3GQy8QFLFg)
- [Matrix de Confusão para Classificação](https://www.youtube.com/watch?v=3Ssae0I67YA&list=PLG3GQy8QFLFg)
- [Curva ROC](https://www.youtube.com/watch?v=Td-1KXaLD88&list=PLG3GQy8QFLFg)

## ✍️ Sua vez

O notebook mede acerto, tempo e tamanho dos dois modelos e aplica a regra (a rede
só compensa se o ganho de AP for relevante). Grava a comparação e a decisão, e confere.

## ✅ Conferir

`make conferir e=6` — os números batem e a decisão considera os tres critérios.

🏁 **Trilha completa.** Siga para os chamados do dia a dia: `make cenarios`.
