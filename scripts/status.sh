#!/usr/bin/env bash
# Onde eu parei? Os containers e o placar da trilha.
set -uo pipefail
cd "$(dirname "$0")/.."
PORTA_JUPYTER="$(grep -E '^PORTA_JUPYTER=' .env 2>/dev/null | cut -d= -f2)"
PORTA_JUPYTER="\${PORTA_JUPYTER:-9420}"
echo ""
if docker compose ps --status running jupyter 2>/dev/null | grep -q jupyter; then
  echo "  Laboratorio no ar  ->  JupyterLab: http://localhost:\${PORTA_JUPYTER}"
  echo ""
  docker compose exec -T jupyter python -m liga.progresso 2>/dev/null \
    || echo "  (o Jupyter ainda esta iniciando; tente de novo em alguns segundos)"
else
  echo "  Laboratorio parado. Suba com: make subir"
fi
echo ""
