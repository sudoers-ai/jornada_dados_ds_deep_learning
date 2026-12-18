# 4️⃣ Texto e embeddings

> ⬅️ Anterior: [3. Imagens](../03_imagens/README.md) · [README principal](../../README.md) · Proxima: [5. Transfer learning](../05_transfer_learning/README.md) ➡️ · Etapa 4 de 6

| | |
|---|---|
| **Notebook** | `notebooks/04_texto_embeddings.ipynb` |
| **Voce constroi** | os comentarios agrupados por assunto |
| **A prova** | `make conferir e=4` |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

Milhares de comentarios, tres assuntos: **entrega**, **produto** e **atendimento**.
Sem ler um por um, um **autoencoder** aprende a representar cada comentario num
vetor pequeno (um *embedding*). A prova: os **vizinhos** de um comentario, nesse
espaco, sao do **mesmo tema**. E a porta de entrada da busca semantica e do
agrupamento com embeddings.

## ✍️ Sua vez

O notebook monta o saco de palavras, treina o autoencoder, calcula a pureza dos
vizinhos (fracao que e do mesmo tema) e confere.

## ✅ Conferir

`make conferir e=4` — os vizinhos sao do mesmo tema acima do minimo.

➡️ Siga para [5. Transfer learning](../05_transfer_learning/README.md).
