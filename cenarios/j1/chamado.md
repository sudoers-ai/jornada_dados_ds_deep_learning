# A rede nao aprende nada

**De:** Bruno, do time de modelos

> Peguei o script do antifraude em `chamados/j1.py` e rodei: a perda nao cai, fica
> pulando, e as vezes vira `nan`. A rede nao aprende nada — fica pior que o
> modelo classico que ja temos. Da uma olhada? E pra ela pelo menos alcancar o
> baseline.

**Esta resolvido quando:** a rede treina de verdade e o AP dela no teste alcanca o do modelo classico (o baseline).

## Como resolver

1. Rode e veja o problema: `make rodar f=chamados/j1.py`
2. Corrija o `chamados/j1.py` (no JupyterLab ou no seu editor) e rode de novo.
3. Confira: `make conferir c=j1`

Nao mude os dados nem a regua: o problema esta em COMO a rede e treinada.
