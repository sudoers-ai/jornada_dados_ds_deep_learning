# Perfeita no treino, ruim no resto

**De:** Marta, da Prevenção a Fraude

> Treinei a rede do antifraude e no treino ela acerta quase tudo — fiquei
> contente. Só que, nos pedidos que ela nunca viu, o acerto despenca. O
> `chamados/p1.py` imprime os dois números. O que esta acontecendo?

**Esta resolvido quando:** a folga entre o acerto de treino e o de teste fica pequena e o teste continua alcancando o baseline (a rede não piora para o cliente).

## Como resolver

1. Rode e veja a folga: `make rodar f=chamados/p1.py`
2. Corrija o `chamados/p1.py` e salve.
3. Confira: `make conferir c=p1`

Não mude os dados nem a régua: pense em POR QUE a rede vai tão melhor no treino que no teste.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Aula 08 - O que é Overfitting?](https://www.youtube.com/watch?v=Pixx1TFsshg)
<!-- videos:fim -->
