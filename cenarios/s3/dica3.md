**Dica 3: como resolver.** Meca o AP da rede no teste:
`ap_rede = redes.average_precision(y_te, prever(modelo, media, desvio, X_te))`.
Depois aplique a regra sobre o ganho em relação ao clássico (>= 0,03 -> "vale a
rede"; senao "fica no clássico") e grave essa decisão. Aqui a rede enxerga a
interação que o clássico não ve, entao o ganho costuma passar de 0,03.
