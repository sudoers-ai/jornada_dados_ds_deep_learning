**Dica 2: o que esta errado.** A rede e larga (`oculta=128`), treina muitas
epocas (400) e nao tem NENHUM freio (`weight_decay=0.0`). Com tanta capacidade e
tanto tempo, ela memoriza o treino em vez de aprender o padrao — por isso vai
otima no treino e mal no resto.
