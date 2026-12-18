**Dica 2: o que esta errado.** A rede e larga (`oculta=128`), treina muitas
épocas (400) e não tem NENHUM freio (`weight_decay=0.0`). Com tanta capacidade e
tanto tempo, ela memoriza o treino em vez de aprender o padrão — por isso vai
ótima no treino e mal no resto.
