**Dica 2: o que esta errado.** Duas coisas somadas: as entradas NAO estao
padronizadas (colunas em escalas muito diferentes desestabilizam o treino) e a
taxa de aprendizado esta altissima (`lr=5.0`), o que faz o passo do gradiente
"estourar". No script, `media` esta em zero e `desvio` em um — ou seja, escala
nenhuma.
