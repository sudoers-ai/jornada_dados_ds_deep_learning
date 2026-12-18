# O modelo não cabe no servidor

**De:** Mariana, da Plataforma de Dados

> A rede que vocês mandaram tem parâmetros demais para o serviço que roda o
> antifraude em tempo real: o orçamento e de no máximo 200 parâmetros por modelo.
> O `chamados/s1.py` treina uma rede gigante. Preciso de uma que caiba E que
> continue pegando fraude.

**Esta resolvido quando:** o modelo salvo tem no máximo 200 parâmetros E o AP dele no teste continua alcancando o baseline. Decida o tamanho da rede pesando acerto contra tamanho.

## Como resolver

1. Rode e veja o tamanho e o acerto: `make rodar f=chamados/s1.py`
2. Corrija o `chamados/s1.py` e salve.
3. Confira: `make conferir c=s1`

O número de parâmetros cresce com `oculta`. Encolher demais faz a rede parar de pegar fraude: ache o ponto que cabe e ainda serve.
