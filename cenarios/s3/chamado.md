# Vale mesmo a rede, ou ficamos no modelo classico?

**De:** Joana, lideranca de dados

> Antes de trocar a regressao logistica do antifraude pela rede neural, quero a
> conta certa. A regra que combinamos: a rede so compensa se ganhar pelo menos
> 0,03 de AP sobre o classico, medido no TESTE. O `chamados/s3.py` treina a rede e
> ja escreve uma decisao, mas quero o numero e a decisao corretos.

**Esta resolvido quando:** o script mede o AP da rede no TESTE (nao no treino) e grava a decisao certa pela regra: ganho de AP >= 0,03 sobre o classico -> "vale a rede"; senao -> "fica no classico".

## Como resolver

1. Rode e veja o numero e a decisao: `make rodar f=chamados/s3.py`
2. Corrija o `chamados/s3.py` e salve.
3. Confira: `make conferir c=s3`

A conferencia recarrega a rede salva e refaz a conta no teste: um numero medido no treino nao passa.
