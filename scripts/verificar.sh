#!/usr/bin/env bash
# Confere Docker, a porta e a memoria ANTES de subir.
set -uo pipefail
cd "$(dirname "$0")/.."
[ -f .env ] || cp .env.example .env 2>/dev/null || true
PORTA_JUPYTER="$(grep -E '^PORTA_JUPYTER=' .env 2>/dev/null | cut -d= -f2)"
PORTA_JUPYTER="\${PORTA_JUPYTER:-9420}"
falhou=0

echo ""
echo "  Conferindo o ambiente"
echo "  ---------------------"

if command -v docker >/dev/null 2>&1; then
  echo "  OK    Docker instalado"
else
  echo "  FALTA Docker nao encontrado (veja docs/windows.md)"; falhou=1
fi
if docker compose version >/dev/null 2>&1; then
  echo "  OK    Docker Compose v2"
else
  echo "  FALTA Docker Compose v2 nao encontrado"; falhou=1
fi
if docker info >/dev/null 2>&1; then
  echo "  OK    Docker esta rodando"
else
  echo "  FALTA Docker nao esta rodando (abra o Docker Desktop)"; falhou=1
fi
if ss -ltn 2>/dev/null | grep -q ":\${PORTA_JUPYTER}\b"; then
  echo "  FALTA a porta \${PORTA_JUPYTER} esta ocupada (troque PORTA_JUPYTER no .env)"; falhou=1
else
  echo "  OK    a porta \${PORTA_JUPYTER} esta livre"
fi
livre="$(free -m 2>/dev/null | awk 'NR==2{print $7}')"
if [ -n "\${livre:-}" ] && [ "\${livre}" -lt 2000 ]; then
  echo "  AVISO so \${livre} MB de memoria livre; feche programas pesados"
else
  echo "  OK    memoria suficiente"
fi

echo ""
if [ "$falhou" -eq 0 ]; then
  echo "  Tudo certo. Suba com: make subir"
else
  echo "  Resolva os itens marcados FALTA e rode de novo."
fi
echo ""
exit $falhou
