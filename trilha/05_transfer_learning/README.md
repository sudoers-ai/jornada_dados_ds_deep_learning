# 5️⃣ Transfer learning

> ⬅️ Anterior: [4. Texto e embeddings](../04_texto_embeddings/README.md) · [README principal](../../README.md) · Próxima: [6. Vale o custo?](../06_vale_o_custo/README.md) ➡️ · Etapa 5 de 6

| | |
|---|---|
| **Notebook** | `notebooks/05_transfer_learning.ipynb` |
| **Você constrói** | um modelo pronto ajustado a uma tarefa nova |
| **A prova** | `make conferir e=5` |
| **Tempo** | 45 minutos |

## 🎯 Por que esta etapa existe

Chega uma **tarefa nova** (tres categorias de produto) com **poucos rotulos** (só 90). Treinar do
zero com tão pouco dado vai mal. O atalho: reaproveitar o **extrator de
características** de uma rede já treinada numa base grande, e só trocar a cabeça.
E a ideia por trás do ajuste fino (fine-tuning) e dos modelos fundacionais: mais
acerto, com menos dados.

## ✍️ Sua vez

O notebook treina do zero (poucos rotulos) e treina a base grande. Na seção **5.2**, é a sua vez de
transferir: copiar o extrator da base para uma rede nova e treinar só a cabeça. O notebook mede a rede
e compara o extrator dela com o da base. Sem isso, a etapa não passa.

## ✅ Conferir

`make conferir e=5` — a transferência supera o treino do zero.

➡️ Siga para [6. Vale o custo?](../06_vale_o_custo/README.md).
