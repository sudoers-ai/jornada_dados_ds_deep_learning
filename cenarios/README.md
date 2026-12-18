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
| 🟡 p1 | "Perfeita no treino, ruim no resto" | rede larga demais, muitas epocas e sem regularizacao (decora) | a folga treino-teste fica pequena e o teste alcanca o baseline |
| 🟡 p2 | "Os comentarios do mesmo assunto nao ficam juntos" | o embedding e pequeno demais (1 dimensao) e os temas colapsam | os vizinhos sao do mesmo tema (pureza alta) com um embedding compacto |
| 🟡 p3 | "A acuracia esta otima, mas o modelo nao pega fraude" | acuracia engana em dado desbalanceado; a rede mal treina | o AP no teste alcanca o baseline (a regua da fraude) |
| 🔴 s1 | "O modelo nao cabe no servidor" | o modelo estoura o orcamento de parametros do servico | cabe em 200 parametros E o AP continua no baseline |
| 🔴 s2 | "Treinar do zero ou aproveitar o modelo que ja temos?" | com 45 rotulos, do zero nao chega; falta transferir o extrator | o modelo entregue passa da barra de acerto na tarefa nova |
| 🔴 s3 | "Vale mesmo a rede, ou ficamos no classico?" | a decisao usa um AP medido no treino, nao no teste | o AP e medido no teste e a decisao segue a regra do ganho |

Os tres do Junior abrem a disciplina; Pleno e Senior abrem em seguida. Todos no
mesmo formato: uma pasta por chamado, 3 dicas, `abrir`/`desfazer`/`conferir`. O
Pleno pede diagnostico; o Senior pede uma decisao com trade-off (um numero manda).

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e roda PASTA/<c>.py como chamados/<c>.py e confere que passa
```

A PASTA das solucoes traz `<c>.py` (a certa) e `<c>.erradaN.py` (as que tem de
falhar). O teste guarda e devolve o estado do aluno, e falha se `saida/etapa*.json` mudar.
