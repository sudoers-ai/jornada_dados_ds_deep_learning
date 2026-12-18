# 5️⃣ Transfer learning

> ⬅️ Anterior: [4. Texto e embeddings](../04_texto_embeddings/README.md) · [README principal](../../README.md) · Proxima: [6. Vale o custo?](../06_vale_o_custo/README.md) ➡️ · Etapa 5 de 6

| | |
|---|---|
| **Notebook** | `notebooks/05_transfer_learning.ipynb` |
| **Voce constroi** | um modelo pronto ajustado a uma tarefa nova |
| **A prova** | `make conferir e=5` |
| **Tempo** | 45 minutos |

## 🎯 Por que esta etapa existe

Chega uma **tarefa nova** (tres formas) com **poucos rotulos** (so 90). Treinar do
zero com tao pouco dado vai mal. O atalho: reaproveitar o **extrator de
caracteristicas** de uma rede ja treinada numa base grande, e so trocar a cabeca.
E a ideia por tras do ajuste fino (fine-tuning) e dos modelos fundacionais: mais
acerto, com menos dados.

## ✍️ Sua vez

O notebook treina do zero (poucos rotulos) e por transferencia (extrator da base
grande congelado, so a cabeca treina). Grava as duas acuracias e confere que a
transferencia vence.

## ✅ Conferir

`make conferir e=5` — a transferencia supera o treino do zero.

➡️ Siga para [6. Vale o custo?](../06_vale_o_custo/README.md).
