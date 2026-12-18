# Perfeita no treino, ruim no resto

**De:** Elisa, do time de risco

> Treinei a rede do antifraude e no treino ela acerta quase tudo — fiquei
> contente. So que, nos pedidos que ela nunca viu, o acerto despenca. O
> `chamados/p1.py` imprime os dois numeros. O que esta acontecendo?

**Esta resolvido quando:** a folga entre o acerto de treino e o de teste fica pequena e o teste continua alcancando o baseline (a rede nao piora para o cliente).

## Como resolver

1. Rode e veja a folga: `make rodar f=chamados/p1.py`
2. Corrija o `chamados/p1.py` e salve.
3. Confira: `make conferir c=p1`

Nao mude os dados nem a regua: pense em POR QUE a rede vai tao melhor no treino que no teste.
