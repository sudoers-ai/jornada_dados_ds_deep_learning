**Dica 2: o que esta errado.** A rede esta grande demais so para caber. Numa MLP
assim, o numero de parametros e aproximadamente `8 * oculta + 1` (sao 6 colunas de
entrada). Com `oculta=128` da ~1025; o limite 200 pede `oculta` de ate 24. Mas se
voce exagerar na economia (`oculta=1` ou 2), a rede fica fraca e perde fraude.
