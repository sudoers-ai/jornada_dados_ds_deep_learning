# ⌨️ Comandos

> ⬅️ [README principal](../README.md)

Todo `make` deste repositório e um atalho para um ou mais comandos `docker`. Rode
sempre na **pasta raiz**. No Windows, tudo aqui e no terminal do Ubuntu (WSL): veja
[Preparando o Windows](./windows.md).

## Ambiente

| `make` | Equivalente | Para que |
|---|---|---|
| `make instalar` | `docker compose pull` | baixa as imagens da família (so na primeira vez) |
| `make verificar` | `bash scripts/verificar.sh` | confere Docker, a porta e a memória antes de subir |
| `make subir` | `docker compose up -d jupyter` + `carga/preparar.sh` | sobe o JupyterLab e gera os dados na primeira vez |
| `make status` | `bash scripts/status.sh` | os serviços e o seu placar |
| `make carregar` | `carga/preparar.sh` (no container) | gera os dados (args=--forcar refaz) |
| `make derruba` | `docker compose down` | para o container, mantem os dados e o trabalho |
| `make consertar` | `docker compose up -d --force-recreate` | recria o container sem apagar os dados |
| `make limpar SIM=1` | `docker compose down -v` + apaga dados/saidas | recomeca do zero |
| `make logs s=jupyter` | `docker compose logs -f jupyter` | segue os logs |
| `make diagnostico` | `bash scripts/diagnostico.sh` | junta tudo para o instrutor te ajudar |

## Trilha

| `make` | Para que |
|---|---|
| `make conferir e=N` | a prova da etapa N (0 a 6), item por item |
| `make conferir` | confere todas as etapas |
| `make gabarito e=N` | executa por você o notebook da etapa N |
| `make progresso` | o seu placar |
| `make jupyter` | mostra o endereço do JupyterLab |

## Chamados do dia a dia

| `make` | Para que |
|---|---|
| `make cenarios` | a lista dos chamados |
| `make cenario c=j1` | abre um chamado (c=0 desfaz os abertos) |
| `make dica c=j1` | a próxima dica |
| `make conferir c=j1` | resolveu? |
| `make rodar f=chamados/j1.py` | roda o seu script no container |

## Manutencao (não e do aluno)

| `make` | Para que |
|---|---|
| `make notebooks` | gera os notebooks a partir de scripts/notebooks/*.txt |
| `make testar-trilha` | roda todos os notebooks e confere |
| `make testar-cenarios` | abre, reprova e desfaz cada chamado |
| `make testar-docs` | confere links e as etapas da documentação |
