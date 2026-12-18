**Dica 2: o que esta errado.** Na hora de pontuar, o script recalcula a media e o
desvio a partir do PROPRIO lote de pedidos novos (`eval.mean(0)`,
`eval.std(0)`). Isso e uma escala diferente da do treino, entao o modelo recebe
numeros fora do que aprendeu. A escala do treino tem que viajar junto com o modelo.
