# Os comentários do mesmo assunto não ficam juntos

**De:** Carla, do Atendimento

> Gerei os embeddings dos comentários para agrupar por assunto, mas os vizinhos
> de um comentário vem de temas misturados — entrega perto de atendimento, essas
> coisas. O `chamados/p2.py` salva os embeddings e mede a pureza dos vizinhos.
> Da uma luz?

**Esta resolvido quando:** os vizinhos de cada comentário são, na grande maioria, do mesmo tema (a pureza sobe), usando um embedding compacto.

## Como resolver

1. Rode e veja a pureza: `make rodar f=chamados/p2.py`
2. Corrija o `chamados/p2.py` e salve.
3. Confira: `make conferir c=p2`

O embedding tem que continuar compacto (poucos números por comentário): a graça e representar o texto num espaço pequeno.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [RAG: A Revolução da Linguagem que Conecta LLMs ao Conhecimento do Mundo Real](https://medium.com/@aquino.vale/rag-a-revolu%C3%A7%C3%A3o-da-linguagem-que-conecta-llms-ao-conhecimento-do-mundo-real-267acc92c028) — artigo
<!-- videos:fim -->
