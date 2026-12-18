# 6️⃣ Vale o custo?

> ⬅️ Anterior: [5. Transfer learning](../05_transfer_learning/README.md) · [README principal](../../README.md) · Etapa 6 de 6

| | |
|---|---|
| **Notebook** | `notebooks/06_vale_o_custo.ipynb` |
| **Voce constroi** | a comparacao rede x modelo classico |
| **A prova** | `make conferir e=6` |
| **Tempo** | 35 minutos |

## 🎯 Por que esta etapa existe

A rede ganha do classico quando ha interacao. Mas rede **custa mais**: mais tempo
de treino e muito mais **parametros** para guardar e servir. A decisao madura pesa
os **tres**: acerto, tempo e tamanho — nao so o acerto. Aqui voce mede e decide
**por uma regra**.

## 🎥 Aulas

- [Avaliacao de Modelos](https://www.youtube.com/watch?v=nLCIvI3KPtw&list=PLG3GQy8QFLFg)
- [Matrix de Confusao para Classificacao](https://www.youtube.com/watch?v=3Ssae0I67YA&list=PLG3GQy8QFLFg)
- [Curva ROC](https://www.youtube.com/watch?v=Td-1KXaLD88&list=PLG3GQy8QFLFg)

## ✍️ Sua vez

O notebook mede acerto, tempo e tamanho dos dois modelos e aplica a regra (a rede
so compensa se o ganho de AP for relevante). Grava a comparacao e a decisao, e confere.

## ✅ Conferir

`make conferir e=6` — os numeros batem e a decisao considera os tres criterios.

🏁 **Trilha completa.** Siga para os chamados do dia a dia: `make cenarios`.
