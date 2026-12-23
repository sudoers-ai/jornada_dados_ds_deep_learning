# 2️⃣ Sobreajuste

> ⬅️ Anterior: [1. A primeira rede](../01_primeira_rede/README.md) · [README principal](../../README.md) · Próxima: [3. Imagens](../03_imagens/README.md) ➡️ · Etapa 2 de 6

| | |
|---|---|
| **Notebook** | `notebooks/02_sobreajuste.ipynb` |
| **Você constrói** | a regularização e a parada antecipada |
| **A prova** | `make conferir e=2` |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

Uma rede grande demais **decora** o treino: vai muito bem no que já viu e mal no
resto. A prova esta na **folga** entre o acerto de treino e o de validação. Dois
remedios clássicos: **regularização** (weight decay) e **parada antecipada**
(early stopping). Aqui você ve a folga encolher.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Aula 08 - O que é Overfitting?](https://www.youtube.com/watch?v=Pixx1TFsshg)
- [Aula 09 - O que é Undefitting?](https://www.youtube.com/watch?v=phKYA4R_j88)
- [Aula 07 - Viês e Variância](https://www.youtube.com/watch?v=Wc5XE9vNK2o)
- [Aula 10 - Regularização (L1/L2)](https://www.youtube.com/watch?v=xO8PKn6Qidk)
<!-- videos:fim -->

## ✍️ Sua vez

O notebook treina uma rede larga sem freio (folga grande). Na seção **2.2**, é a sua vez de treinar a
mesma rede com **weight decay** e **parada antecipada**, escolhendo os dois valores, e de ver a folga
cair pela metade ou mais. Sem isso, a etapa não passa.

## ✅ Conferir

`make conferir e=2` — a folga com regularização e menor que a folga sem.

➡️ Siga para [3. Imagens](../03_imagens/README.md).
