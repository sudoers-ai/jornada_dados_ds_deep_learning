**Dica 2: o que esta errado.** A rede esta grande demais só para caber. Numa MLP
assim, o número de parâmetros e aproximadamente `8 * oculta + 1` (são 6 colunas de
entrada). Com `oculta=128` da ~1025; o limite 200 pede `oculta` de até 24. Mas se
você exagerar na economia (`oculta=1` ou 2), a rede fica fraca e perde fraude.
