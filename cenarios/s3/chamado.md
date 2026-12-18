# Vale mesmo a rede, ou ficamos no modelo clássico?

**De:** Teresa, diretora de Operações

> Antes de trocar a regressão logística do antifraude pela rede neural, quero a
> conta certa. A regra que combinamos: a rede só compensa se ganhar pelo menos
> 0,03 de AP sobre o clássico, medido no TESTE. O `chamados/s3.py` treina a rede e
> já escreve uma decisão, mas quero o número e a decisão corretos.

**Esta resolvido quando:** o script mede o AP da rede no TESTE (não no treino) e grava a decisão certa pela regra: ganho de AP >= 0,03 sobre o clássico -> "vale a rede"; senao -> "fica no clássico".

## Como resolver

1. Rode e veja o número e a decisão: `make rodar f=chamados/s3.py`
2. Corrija o `chamados/s3.py` e salve.
3. Confira: `make conferir c=s3`

A conferência recarrega a rede salva e refaz a conta no teste: um número medido no treino não passa.
