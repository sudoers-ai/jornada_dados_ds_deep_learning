# Treinei de novo e deu um numero diferente

**De:** Carla, da auditoria

> Rodei o `chamados/j2.py` ontem e o AP deu um valor. Rodei hoje, sem mudar
> nada, e deu outro! Assim eu nao consigo registrar o resultado nem comparar com
> a semana passada. Preciso que, rodando duas vezes, o numero seja o MESMO.

**Esta resolvido quando:** duas execucoes do script, em processos separados, dao exatamente o mesmo AP (e a rede continua treinando de verdade).

## Como resolver

1. Rode duas vezes e compare: `make rodar f=chamados/j2.py`
2. Corrija o `chamados/j2.py` e salve.
3. Confira: `make conferir c=j2` (a conferencia roda o script duas vezes para voce)

Nao resolva "fixando" o numero na mao: a rede tem que treinar de verdade.
