# A rede acerta no treino e erra quando recarrego para pontuar

**De:** Diego, da Engenharia de Dados

> Treinei a rede, salvei e, na hora de pontuar os pedidos novos, recarreguei o
> modelo. Só que as notas vieram todas diferentes das que a rede dava no treino —
> parece outro modelo! O `chamados/j3.py` mostra os dois lados. Me ajuda?

**Esta resolvido quando:** o modelo recarregado da exatamente as mesmas notas que dava no treino, para os mesmos pedidos.

## Como resolver

1. Rode e compare os dois lados: `make rodar f=chamados/j3.py`
2. Corrija o `chamados/j3.py` e salve.
3. Confira: `make conferir c=j3`

Não mude o modelo nem os pedidos: o erro esta no PREPARO das entradas na hora de pontuar.
