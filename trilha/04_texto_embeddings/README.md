# 4️⃣ Texto e embeddings

> ⬅️ Anterior: [3. Imagens](../03_imagens/README.md) · [README principal](../../README.md) · Próxima: [5. Transfer learning](../05_transfer_learning/README.md) ➡️ · Etapa 4 de 6

| | |
|---|---|
| **Notebook** | `notebooks/04_texto_embeddings.ipynb` |
| **Você constrói** | os comentários agrupados por assunto |
| **A prova** | `make conferir e=4` |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

Milhares de comentários, tres assuntos: **entrega**, **produto** e **atendimento**.
Sem ler um por um, um **autoencoder** aprende a representar cada comentário num
vetor pequeno (um *embedding*). A prova: os **vizinhos** de um comentário, nesse
espaço, são do **mesmo tema**. E a porta de entrada da busca semântica e do
agrupamento com embeddings.

## ✍️ Sua vez

O notebook monta o saco de palavras, treina o autoencoder e mostra os vizinhos de um comentário. Na
seção **4.2**, é a sua vez de achar os 5 vizinhos de **todos** os comentários. Com eles o notebook
calcula a **pureza**: a fração dos vizinhos que é do mesmo tema. Sem isso, a etapa não passa.

## ✅ Conferir

`make conferir e=4` — os vizinhos são do mesmo tema acima do mínimo.

➡️ Siga para [5. Transfer learning](../05_transfer_learning/README.md).

<!-- videos:inicio -->
## 🎬 Vídeos e artigos desta etapa

- [IA  Ensinando Máquinas a Compreender Nossas Intenções](https://www.youtube.com/shorts/e98izH1LUXU) — corte rápido
- [RAG: A Revolução da Linguagem que Conecta LLMs ao Conhecimento do Mundo Real](https://medium.com/@aquino.vale/rag-a-revolu%C3%A7%C3%A3o-da-linguagem-que-conecta-llms-ao-conhecimento-do-mundo-real-267acc92c028) — artigo
<!-- videos:fim -->
