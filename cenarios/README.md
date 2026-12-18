# 🚨 Os chamados do dia a dia: como sao feitos

> ⬅️ [README principal](../README.md)

Para quem mantem o repositorio. O aluno usa so os comandos do README.

## Um chamado e uma pasta

| Arquivo | O que e |
|---|---|
| `chamado.md` | o pedido: `# Titulo`, `**De:** quem pediu`, o que e "resolvido" e o passo a passo |
| `dica1.md` a `dica3.md` | onde olhar, o que esta errado, como resolver |
| `modelo.py` | o arquivo do aluno, com o defeito: o `make cenario` copia para `chamados/<c>.py` |
| `cenario.py` | `abrir()`, `desfazer()` e `conferir(aberto_em)`, que devolve `[(ok, texto)]` |

O motor e `liga/cenarios.py` (Python, no container do Jupyter), o mesmo desenho do
`jornada_dados_modelagem_ds`. Um pre-requisito que falta vira `Recusa("o que fazer")`. O
estado fica em `.cenarios.json` e `chamados/`, os dois fora do git. Os modelos e as
notas dos chamados ficam em `saida/<c>.pt` e `saida/<c>_*.json`; a trilha usa
`saida/etapa*.json`, que os chamados nao tocam.

## As regras

* **Nenhum atalho resolve.** O `make gabarito` e o `make carregar` nao fecham chamado.
* **So vale com o chamado aberto:** o `conferir` recebe a hora em que o chamado abriu
  (o modelo salvo precisa ser mais novo que ela).
* **A conferencia refaz a conta:** carrega o modelo que o aluno salvou e recalcula a
  medida — nao confia num numero escrito a mao.
* **A ultima linha diz o que falta**, em portugues: e ela que a Jornada mostra.
* **O repositorio nao sabe de moedas.** O relogio, o preco das dicas e as moedas sao da Jornada.
* **Sem solucao aqui:** o repositorio e publico. As solucoes ficam num lugar privado.

## A carreira (9 chamados: 3 por nivel)

| | O chamado | O que ha por tras | Esta resolvido quando |
|---|---|---|---|
| 🟢 j1 | "A rede nao aprende nada" | entradas sem padronizar e taxa de aprendizado alta demais | a rede treina e o AP alcanca o baseline |
| 🟢 j2 | "Treinei de novo e deu um numero diferente" | a semente nunca e fixada | dois treinos dao exatamente o mesmo AP |
| 🟢 j3 | "Acerta no treino e erra quando recarrego" | na hora de pontuar, a escala e recalculada do lote | o modelo recarregado da as mesmas notas do treino |
| 🟡 p1 | _(ainda nao chegou)_ | | |
| 🟡 p2 | _(ainda nao chegou)_ | | |
| 🟡 p3 | _(ainda nao chegou)_ | | |
| 🔴 s1 | _(ainda nao chegou)_ | | |
| 🔴 s2 | _(ainda nao chegou)_ | | |
| 🔴 s3 | _(ainda nao chegou)_ | | |

Os tres do Junior ja abrem a disciplina. Pleno e Senior entram numa etapa seguinte,
no mesmo formato: uma pasta por chamado, 3 dicas, `abrir`/`desfazer`/`conferir`.

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e roda PASTA/<c>.py como chamados/<c>.py e confere que passa
```

A PASTA das solucoes traz `<c>.py` (a certa) e `<c>.erradaN.py` (as que tem de
falhar). O teste guarda e devolve o estado do aluno, e falha se `saida/etapa*.json` mudar.
