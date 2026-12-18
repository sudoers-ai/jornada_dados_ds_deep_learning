# Os comentarios do mesmo assunto nao ficam juntos

**De:** Fernando, da experiencia do cliente

> Gerei os embeddings dos comentarios para agrupar por assunto, mas os vizinhos
> de um comentario vem de temas misturados — entrega perto de atendimento, essas
> coisas. O `chamados/p2.py` salva os embeddings e mede a pureza dos vizinhos.
> Da uma luz?

**Esta resolvido quando:** os vizinhos de cada comentario sao, na grande maioria, do mesmo tema (a pureza sobe), usando um embedding compacto.

## Como resolver

1. Rode e veja a pureza: `make rodar f=chamados/p2.py`
2. Corrija o `chamados/p2.py` e salve.
3. Confira: `make conferir c=p2`

O embedding tem que continuar compacto (poucos numeros por comentario): a graca e representar o texto num espaco pequeno.
