# A rede não aprende nada

**De:** Diego, da Engenharia de Dados

> Peguei o script do antifraude em `chamados/j1.py` e rodei: a perda não cai, fica
> pulando, e as vezes vira `nan`. A rede não aprende nada — fica pior que o
> modelo clássico que já temos. Da uma olhada? E pra ela pelo menos alcancar o
> baseline.

**Esta resolvido quando:** a rede treina de verdade e o AP dela no teste alcanca o do modelo clássico (o baseline).

## Como resolver

1. Rode e veja o problema: `make rodar f=chamados/j1.py`
2. Corrija o `chamados/j1.py` (no JupyterLab ou no seu editor) e rode de novo.
3. Confira: `make conferir c=j1`

Não mude os dados nem a régua: o problema esta em COMO a rede e treinada.
