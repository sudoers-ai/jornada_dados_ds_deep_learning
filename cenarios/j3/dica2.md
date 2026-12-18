**Dica 2: o que esta errado.** Na hora de pontuar, o script recalcula a média e o
desvio a partir do PRÓPRIO lote de pedidos novos (`eval.mean(0)`,
`eval.std(0)`). Isso e uma escala diferente da do treino, entao o modelo recebe
números fora do que aprendeu. A escala do treino tem que viajar junto com o modelo.
