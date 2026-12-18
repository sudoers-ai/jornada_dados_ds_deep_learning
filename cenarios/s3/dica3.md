**Dica 3: como resolver.** Meca o AP da rede no teste:
`ap_rede = redes.average_precision(y_te, prever(modelo, media, desvio, X_te))`.
Depois aplique a regra sobre o ganho em relacao ao classico (>= 0,03 -> "vale a
rede"; senao "fica no classico") e grave essa decisao. Aqui a rede enxerga a
interacao que o classico nao ve, entao o ganho costuma passar de 0,03.
