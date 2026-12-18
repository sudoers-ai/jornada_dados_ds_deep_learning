#!/usr/bin/env bash
# Para tudo e APAGA os dados gerados e as saidas (os notebooks ficam).
set -uo pipefail
cd "$(dirname "$0")/.."
if [ "\${SIM:-}" != "1" ]; then
  echo "Isto apaga dados/gerados e saida/. Para confirmar: make limpar SIM=1"
  exit 1
fi
docker compose down -v 2>/dev/null || true
rm -rf dados/gerados saida .cenarios.json chamados
echo "Limpo. Na proxima, make subir gera os dados de novo."
