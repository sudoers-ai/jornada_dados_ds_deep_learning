# Treinar do zero ou aproveitar o modelo que ja temos?

**De:** Ingrid, da operacao

> Chegou um tipo novo de etiqueta (tres formas) e so temos 45 imagens rotuladas.
> Treinei uma CNN do zero so com essas 45 e o acerto ficou fraco. Mas ja temos
> uma CNN treinada na base grande de etiquetas antigas. Vale a pena aproveitar? O
> `chamados/s2.py` tem as duas pontas. Preciso entregar um modelo que passe de
> 0.85 de acerto no teste da tarefa nova.

**Esta resolvido quando:** o modelo salvo passa de 0.85 de acerto no teste da tarefa nova, treinado com os mesmos 45 rotulos. Decida entre treinar do zero e reaproveitar o extrator, pesando acerto contra os dados que voce tem.

## Como resolver

1. Rode e veja o acerto: `make rodar f=chamados/s2.py`
2. Corrija o `chamados/s2.py` e salve.
3. Confira: `make conferir c=s2`

Com so 90 rotulos, treinar do zero nao chega la. Pense em reaproveitar o que a rede grande ja aprendeu a enxergar.
