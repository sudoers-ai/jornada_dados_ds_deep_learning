# O modelo nao cabe no servidor

**De:** Heitor, da plataforma

> A rede que voces mandaram tem parametros demais para o servico que roda o
> antifraude em tempo real: o orcamento e de no maximo 200 parametros por modelo.
> O `chamados/s1.py` treina uma rede gigante. Preciso de uma que caiba E que
> continue pegando fraude.

**Esta resolvido quando:** o modelo salvo tem no maximo 200 parametros E o AP dele no teste continua alcancando o baseline. Decida o tamanho da rede pesando acerto contra tamanho.

## Como resolver

1. Rode e veja o tamanho e o acerto: `make rodar f=chamados/s1.py`
2. Corrija o `chamados/s1.py` e salve.
3. Confira: `make conferir c=s1`

O numero de parametros cresce com `oculta`. Encolher demais faz a rede parar de pegar fraude: ache o ponto que cabe e ainda serve.
