# A acuracia esta otima, mas o modelo nao pega fraude

**De:** Gabriela, da prevencao a perdas

> A rede do `chamados/p3.py` fecha com uma acuracia alta e todo mundo achou que
> estava pronta. So que, na pratica, ela quase nao marca pedido nenhum como
> fraude — nao pega ninguem. Como a acuracia pode estar alta se o modelo nao serve?

**Esta resolvido quando:** o modelo alcanca o baseline na regua que a gente usa para fraude (o AP), e nao so na acuracia.

## Como resolver

1. Rode e veja os numeros: `make rodar f=chamados/p3.py`
2. Corrija o `chamados/p3.py` e salve.
3. Confira: `make conferir c=p3`

Nao mude os dados nem a regua: entenda por que a acuracia engana num problema em que a fraude e rara.
