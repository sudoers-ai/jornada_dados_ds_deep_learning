# 2️⃣ Sobreajuste

> ⬅️ Anterior: [1. A primeira rede](../01_primeira_rede/README.md) · [README principal](../../README.md) · Proxima: [3. Imagens](../03_imagens/README.md) ➡️ · Etapa 2 de 6

| | |
|---|---|
| **Notebook** | `notebooks/02_sobreajuste.ipynb` |
| **Voce constroi** | a regularizacao e a parada antecipada |
| **A prova** | `make conferir e=2` |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

Uma rede grande demais **decora** o treino: vai muito bem no que ja viu e mal no
resto. A prova esta na **folga** entre o acerto de treino e o de validacao. Dois
remedios classicos: **regularizacao** (weight decay) e **parada antecipada**
(early stopping). Aqui voce ve a folga encolher.

## 🎥 Aulas

- [O que e Overfitting?](https://www.youtube.com/watch?v=Pixx1TFsshg&list=PLG3GQy8QFLFg)
- [O que e Underfitting?](https://www.youtube.com/watch?v=phKYA4R_j88&list=PLG3GQy8QFLFg)
- [Vies e Variancia](https://www.youtube.com/watch?v=Wc5XE9vNK2o&list=PLG3GQy8QFLFg)
- [Regularizacao (L1/L2)](https://www.youtube.com/watch?v=xO8PKn6Qidk&list=PLG3GQy8QFLFg)

## ✍️ Sua vez

O notebook treina uma rede larga sem freio (folga grande) e depois a mesma rede
com weight decay e parada antecipada (folga menor). Grava as duas folgas e confere.

## ✅ Conferir

`make conferir e=2` — a folga com regularizacao e menor que a folga sem.

➡️ Siga para [3. Imagens](../03_imagens/README.md).
