# 3️⃣ Imagens: uma CNN

> ⬅️ Anterior: [2. Sobreajuste](../02_sobreajuste/README.md) · [README principal](../../README.md) · Proxima: [4. Texto e embeddings](../04_texto_embeddings/README.md) ➡️ · Etapa 3 de 6

| | |
|---|---|
| **Notebook** | `notebooks/03_imagens.ipynb` |
| **Voce constroi** | uma CNN pequena |
| **A prova** | `make conferir e=3` |
| **Tempo** | 45 minutos |

## 🎯 Por que esta etapa existe

As etiquetas de produto devolvido sao imagens pequenas (16x16, cinza). Uma **rede
convolucional** (CNN) aprende as formas e supera o modelo classico, que so ve
pixel por pixel. Convolucao e pooling: as duas ideias que fazem visao computacional
caber na CPU, com poucos parametros.

## ✍️ Sua vez

O notebook treina um baseline (regressao nos pixels) e uma CNN com duas convolucoes.
Grava as duas acuracias e confere que a CNN vence no conjunto de teste.

## ✅ Conferir

`make conferir e=3` — a CNN supera o baseline.

➡️ Siga para [4. Texto e embeddings](../04_texto_embeddings/README.md).
