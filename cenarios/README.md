# 🚨 Os chamados do dia a dia: como são feitos

> ⬅️ [README principal](../README.md)

Para quem mantem o repositório. O aluno usa só os comandos do README.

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
`saida/etapa*.json`, que os chamados não tocam.

## As regras

* **Nenhum atalho resolve.** O `make gabarito` e o `make carregar` não fecham chamado.
* **Só vale com o chamado aberto:** o `conferir` recebe a hora em que o chamado abriu
  (o modelo salvo precisa ser mais novo que ela).
* **A conferência refaz a conta:** carrega o modelo que o aluno salvou e recalcula a
  medida — não confia num número escrito a mão.
* **A última linha diz o que falta**, em português: e ela que a Jornada mostra.
* **O repositório não sabe de tokens.** O relógio, o preço das dicas e os tokens de conhecimento são da Jornada.
* **Sem solução aqui:** o repositório e público. As soluções ficam num lugar privado.

## Os chamados (9: 3 por nível)

Uma pasta por chamado, 3 dicas e `abrir`/`desfazer`/`conferir`. O pedido do Pleno
traz só o sintoma; o do Sênior pede uma decisão com trade-off (um número manda). A
causa e a solução de cada chamado ficam no lugar privado, nunca aqui.

| | O chamado | Quem pediu |
|---|---|---|
| 🟢 j1 | "A rede não aprende nada" | Diego, da Engenharia de Dados |
| 🟢 j2 | "Treinei de novo e deu um número diferente" | Gabriela, de Governança |
| 🟢 j3 | "A rede acerta no treino e erra quando recarrego para pontuar" | Diego, da Engenharia de Dados |
| 🟡 p1 | "Perfeita no treino, ruim no resto" | Marta, da Prevenção a Fraude |
| 🟡 p2 | "Os comentários do mesmo assunto não ficam juntos" | Carla, do Atendimento |
| 🟡 p3 | "A acurácia esta ótima, mas o modelo não pega fraude" | Marta, da Prevenção a Fraude |
| 🔴 s1 | "O modelo não cabe no servidor" | Mariana, da Plataforma de Dados |
| 🔴 s2 | "Treinar do zero ou aproveitar o modelo que já temos?" | Paulo, da Logística |
| 🔴 s3 | "Vale mesmo a rede, ou ficamos no modelo clássico?" | Teresa, diretora de Operações |

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e roda PASTA/<c>.py como chamados/<c>.py e confere que passa
```

A PASTA das soluções traz `<c>.py` (a certa) e `<c>.erradaN.py` (as que tem de
falhar). O teste guarda e devolve o estado do aluno, e falha se `saida/etapa*.json` mudar.
