# 3️⃣ Imagens: uma CNN

> ⬅️ Anterior: [2. Sobreajuste](../02_sobreajuste/README.md) · [README principal](../../README.md) · Próxima: [4. Texto e embeddings](../04_texto_embeddings/README.md) ➡️ · Etapa 3 de 6

| | |
|---|---|
| **Notebook** | `notebooks/03_imagens.ipynb` |
| **Você constrói** | uma CNN pequena |
| **A prova** | `make conferir e=3` |
| **Tempo** | 45 minutos |

## 🎯 Por que esta etapa existe

As etiquetas de produto devolvido são imagens pequenas (16x16, cinza). Uma **rede
convolucional** (CNN) aprende as formas e supera o modelo clássico, que só ve
pixel por pixel. Convolução e pooling: as duas ideias que fazem visão computacional
caber na CPU, com poucos parâmetros.

## ✍️ Sua vez

O notebook treina o baseline (regressão nos pixels). Na seção **3.2**, é a sua vez de treinar a CNN
com duas convoluções e guardar o modelo. O notebook mede a acurácia dele no teste. Sem isso, a etapa
não passa.

## ✅ Conferir

`make conferir e=3` — a CNN supera o baseline.

➡️ Siga para [4. Texto e embeddings](../04_texto_embeddings/README.md).
