# A acurácia esta ótima, mas o modelo não pega fraude

**De:** Marta, da Prevenção a Fraude

> A rede do `chamados/p3.py` fecha com uma acurácia alta e todo mundo achou que
> estava pronta. Só que, na prática, ela quase não marca pedido nenhum como
> fraude — não pega ninguém. Como a acurácia pode estar alta se o modelo não serve?

**Esta resolvido quando:** o modelo alcanca o baseline na régua que a gente usa para fraude (o AP), e não só na acurácia.

## Como resolver

1. Rode e veja os números: `make rodar f=chamados/p3.py`
2. Corrija o `chamados/p3.py` e salve.
3. Confira: `make conferir c=p3`

Não mude os dados nem a régua: entenda por que a acurácia engana num problema em que a fraude e rara.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Recall: a métrica que não deixa caso escapar](https://www.youtube.com/shorts/VbYEnyKhR5g) — corte rápido
<!-- videos:fim -->
