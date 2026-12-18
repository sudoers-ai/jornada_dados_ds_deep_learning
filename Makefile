# ==========================================================================
# Liga Sudoers - Deep Learning & Multimodal Analytics - atalhos
#
#   make ajuda      lista tudo
#
# Dois atalhos acompanham a trilha inteira:
#   make status          onde eu parei?  (os servicos e o resumo de cada etapa)
#   make conferir e=N    fiz certo?      (uma etapa, item por item)
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash
DC    := docker compose
NO_JUPYTER := $(DC) exec -T jupyter
PY    := $(NO_JUPYTER) python

# o container roda com o seu usuario (os notebooks salvos ficam seus)
export UID := $(shell id -u)
export GID := $(shell id -g)

$(shell [ -f .env ] || cp .env.example .env 2>/dev/null)
-include .env
export PORTA_JUPYTER

# --- familia de imagens e momento dos dados (peca comum: nao editar liga.mk) ---
# Este curso le arquivos (nao tem banco): o "banco" do liga.mk e o servico de
# uso unico liga-dados, que regera dados/gerados/ no restaurar-momento; o
# momento instalado vem do arquivo dados/gerados/MOMENTO.json.
LIGA_SERVICO_BANCO := liga-dados
LIGA_CMD_MOMENTO    = sed -n 's/.*"momento"[^"]*"\([^"]*\)".*/\1/p' dados/gerados/MOMENTO.json 2>/dev/null
include liga.mk

.PHONY: ajuda verificar subir carregar status derruba limpar logs consertar diagnostico \
        jupyter conferir progresso gabarito notebooks testar-trilha testar-docs \
        cenario dica cenarios rodar testar-cenarios testar-sem-solucao testar-com-solucao

ajuda:  ## mostra esta ajuda
	@echo ""
	@echo "  Liga Sudoers - Deep Learning & Multimodal Analytics"
	@echo "  ---------------------------------------------------------------"
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-16s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "  Etapas do make conferir e=N: 0 ambiente, 1 primeira rede, 2 sobreajuste,"
	@echo "  3 imagens (CNN), 4 texto e embeddings, 5 transfer learning, 6 vale o custo?"
	@echo "  (as etapas 1 a 6 contam no placar; a 0 e preparo)"
	@echo "  Chamados do dia a dia (depois da trilha): make cenarios"
	@echo ""

# ---------------------------------------------------------------- ambiente
verificar:   ## confere Docker, porta e memoria ANTES de subir
	@bash scripts/verificar.sh

subir: .liga.lock liga-aviso  ## sobe o JupyterLab e gera os dados na primeira vez
	$(DC) up -d jupyter
	@echo "aguardando o container ficar pronto..."
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/preparar.sh
	@echo ""
	@echo "  Tudo no ar. Abra o JupyterLab: http://localhost:$${PORTA_JUPYTER:-9420}"
	@echo "  Primeira vez? Continue em trilha/00_ambiente/README.md"
	@echo "  Voltando?     make status mostra onde voce parou"
	@echo ""

carregar:    ## gera os dados (args=--forcar refaz tudo)
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/preparar.sh

status:      ## onde eu parei? os servicos e o que ja foi feito em cada etapa
	@bash scripts/status.sh

derruba:     ## para o container (MANTEM os dados e o seu trabalho)
	$(DC) down

limpar:      ## para tudo e APAGA os dados gerados e as saidas (confirme com SIM=1)
	@SIM=$(SIM) bash scripts/limpar.sh

logs:        ## segue os logs do servico (make logs s=jupyter)
	$(DC) logs -f $(s)

consertar:   ## recria o container (NAO apaga os dados)
	$(DC) up -d --force-recreate jupyter
	@bash scripts/esperar.sh

diagnostico: ## junta tudo que o instrutor precisa para te ajudar
	@bash scripts/diagnostico.sh

# --------------------------------------------------------------- trabalho
jupyter:     ## mostra o endereco do JupyterLab
	@echo "  http://localhost:$${PORTA_JUPYTER:-9420}"

# ---------------------------------------------------------------- provas
conferir:    ## fiz certo? uma etapa (e=3) ou um chamado (c=j1)
	@bash scripts/esperar.sh
	@if [ -n "$(c)" ]; then $(PY) -m liga.cenarios conferir "$(c)"; else $(PY) -m liga.conferir $(e); fi

progresso:   ## o seu placar: o que ja esta pronto na trilha
	@bash scripts/esperar.sh
	@$(PY) -m liga.progresso

gabarito:    ## executa por voce o notebook de uma etapa (make gabarito e=3)
	@test -n "$(e)" || (echo "uso: make gabarito e=<numero da etapa, de 0 a 6>" && exit 1)
	@bash scripts/esperar.sh
	@$(PY) -m liga.gabarito $(e)

# -------------------------------------------------------------- manutencao
notebooks:   ## (manutencao) gera notebooks/*.ipynb a partir de scripts/notebooks/*.txt
	@$(NO_JUPYTER) python scripts/gerar_notebooks.py

testar-trilha: ## (manutencao) executa todos os notebooks, em ordem, e confere
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python tests/testar_trilha.py $(args)

testar-docs: ## (manutencao) confere links, etapas e a familia de imagens
	@python3 tests/conferir_docs.py
	@python3 checar_familia.py .
	@$(MAKE) --no-print-directory conferir-videos

# ---------------------------------------------------------- chamados do dia a dia
cenario:     ## abre um chamado do dia a dia (make cenario c=j1); c=0 desfaz os abertos
	@test -n "$(c)" || (echo "uso: make cenario c=j1   (c=0 desfaz os abertos; a lista: make cenarios)" && exit 1)
	@bash scripts/esperar.sh
	@$(PY) -m liga.cenarios abrir "$(c)"

dica:        ## a proxima dica de um chamado (make dica c=j1)
	@test -n "$(c)" || (echo "uso: make dica c=j1" && exit 1)
	@$(PY) -m liga.cenarios dica "$(c)"

cenarios:    ## os chamados do dia a dia: abertos, resolvidos e as dicas vistas
	@$(PY) -m liga.cenarios listar

rodar:       ## roda um arquivo .py no container, como no notebook (make rodar f=chamados/j1.py)
	@test -n "$(f)" || (echo "uso: make rodar f=chamados/j1.py" && exit 1)
	@bash scripts/esperar.sh
	@$(PY) -c "import runpy, sys; sys.argv = ['$(f)']; runpy.run_path('$(f)', run_name='__main__')"

testar-cenarios: ## (manutencao) abre, reprova e desfaz cada chamado; s=PASTA testa tambem as solucoes
	@bash scripts/esperar.sh
	@rm -rf saida/solucoes; if [ -n "$(s)" ]; then mkdir -p saida && cp -r "$(s)" saida/solucoes; fi
	@$(NO_JUPYTER) python tests/testar_cenarios.py $(if $(s),--solucoes saida/solucoes); r=$$?; rm -rf saida/solucoes; exit $$r

# ---------------------------------------------------------------- prova publica
testar-sem-solucao: ## (prova publica) etapas e chamados reprovam sem solucao + docs
	@[ "$$CI" = "true" ] || [ "$$SIM" = "1" ] || { \
	  echo ""; \
	  echo "  Este teste apaga as suas saídas em saida/ (os arquivos etapa*.json)."; \
	  echo "  Para rodar mesmo assim: SIM=1 make testar-sem-solucao"; \
	  echo ""; exit 1; }
	@$(MAKE) --no-print-directory subir
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python tests/testar_sem_solucao.py
	@$(MAKE) --no-print-directory testar-cenarios
	@$(MAKE) --no-print-directory testar-docs

testar-com-solucao: subir ## (prova privada) aplica SOLUCOES=<pasta>: solucoes aprovam, erradas reprovam
	@test -n "$(SOLUCOES)" || { echo "uso: make testar-com-solucao SOLUCOES=<pasta>"; exit 1; }
	@test -d "$(SOLUCOES)" || { echo "  A pasta das solucoes nao existe: $(SOLUCOES)"; exit 1; }
	@$(MAKE) --no-print-directory testar-trilha
	@$(MAKE) --no-print-directory testar-cenarios s=$(SOLUCOES)
	@$(MAKE) --no-print-directory testar-docs
