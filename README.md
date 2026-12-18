# 🧠 Liga Sudoers — Deep Learning & Multimodal Analytics

A Liga Sudoers recebe fotos de produtos devolvidos e milhares de comentarios. Ninguem
consegue ler tudo. Nesta disciplina voce constroi **redes neurais pequenas, de CPU**,
para ajudar: uma rede no antifraude, uma CNN nas imagens, embeddings nos comentarios,
transfer learning e a decisao de quando a rede **vale o custo**.

Repositorio **autocontido**: 100% Docker, sem depender de nenhum outro repo no ar. **So
CPU** (sem GPU): as redes e as imagens sao pequenas de proposito, e o treino leva de
segundos a poucos minutos. Cabe numa maquina de 8 GB.

## 🎯 O que voce vai aprender

- Treinar a **primeira rede** e saber quando ela ganha do modelo classico, na mesma regua.
- Reconhecer e combater o **sobreajuste** (regularizacao e parada antecipada).
- Classificar **imagens** com uma CNN pequena.
- Representar **texto** com embeddings e agrupar comentarios por assunto.
- Fazer **transfer learning**: mais acerto com menos dados.
- Decidir se a rede **vale o custo** (acerto, tempo e tamanho).

## 🧭 Como a disciplina funciona

Voce segue uma **trilha** de 6 etapas que contam (mais a etapa 0, de preparo). Cada
etapa tem um notebook; voce o roda inteiro e **confere** o resultado com `make conferir e=N`.
Como os dados e as sementes sao fixos, a conferencia sabe o numero que cada etapa deve
dar. Depois da trilha vem os **chamados do dia a dia**: problemas reais com conferencia
automatica.

## ✅ Pre-requisitos

Docker, Docker Compose v2 e `make`. Nada de Python, PyTorch ou Jupyter na sua maquina:
tudo roda no container.

### 🪟 Estou no Windows (a maioria da turma)

Siga o guia [Preparando o Windows](./docs/windows.md): WSL2 + Docker Desktop + `make`.
São cerca de 20 minutos, uma vez so. **Todos os comandos sao no terminal do Ubuntu (WSL).**

### 🐧 Estou no Linux ou no Mac

Instale o Docker (com Compose v2) e o `make` pelo gerenciador de pacotes.

## ▶️ Comecando em 5 minutos

```bash
make verificar     # 1. confere Docker, a porta e a memoria
make subir         # 2. sobe o JupyterLab e gera os dados (so CPU)
make status        # 3. mostra onde voce parou
```

Abra o JupyterLab em **http://localhost:9420** e comece em
[trilha/00_ambiente/README.md](./trilha/00_ambiente/README.md).

## 🗺️ A trilha

| Etapa | Voce constroi | A prova | Conta? |
|---|---|---|---|
| [0. Ambiente e dados](./trilha/00_ambiente/README.md) | o laboratorio e os dados | `make conferir e=0` | preparo |
| [1. A primeira rede](./trilha/01_primeira_rede/README.md) | um MLP no antifraude | `make conferir e=1` | ✅ |
| [2. Sobreajuste](./trilha/02_sobreajuste/README.md) | regularizacao e parada antecipada | `make conferir e=2` | ✅ |
| [3. Imagens: uma CNN](./trilha/03_imagens/README.md) | uma CNN pequena | `make conferir e=3` | ✅ |
| [4. Texto e embeddings](./trilha/04_texto_embeddings/README.md) | comentarios agrupados por assunto | `make conferir e=4` | ✅ |
| [5. Transfer learning](./trilha/05_transfer_learning/README.md) | um modelo pronto ajustado | `make conferir e=5` | ✅ |
| [6. Vale o custo?](./trilha/06_vale_o_custo/README.md) | a comparacao com o modelo classico | `make conferir e=6` | ✅ |

## 🧭 Onde eu parei? Fiz certo?

- `make status` — os servicos e o seu placar.
- `make conferir e=N` — a prova da etapa N, item por item.
- `make gabarito e=N` — travou? executa o notebook da etapa por voce.
- `make progresso` — quantas das 6 etapas que contam voce ja fechou.

## 🚨 Chamados do dia a dia

Depois da trilha, os chamados: alguem relata um problema sem dizer a causa.

```bash
make cenarios          # a lista
make cenario c=j1      # abre um chamado
make dica c=j1         # uma dica (sao 3)
make conferir c=j1     # resolveu?
```

Começam os tres do 🟢 Junior (j1 a j3). Pleno e Senior entram numa etapa seguinte. Veja
[cenarios/README.md](./cenarios/README.md).

## 📺 Recursos complementares

As aulas do canal **@TalkSudoers** que servem a cada etapa estao linkadas nos roteiros
(etapas 1, 2 e 6). Deep learning e um tema novo no canal: parte da trilha ainda nao tem
aula em video.

## 📚 Material de apoio

- [Comandos](./docs/comandos.md) · [Checklist](./docs/checklist.md) · [Glossario](./docs/glossario.md)
- [Perfis](./docs/perfis.md) · [FAQ](./docs/faq.md) · [Preparando o Windows](./docs/windows.md)

## 📜 Licenca

Material didatico da Jornada de Dados. Dados inventados, com semente fixa.

# ➡️ Comece em [trilha/00_ambiente/README.md](./trilha/00_ambiente/README.md)
