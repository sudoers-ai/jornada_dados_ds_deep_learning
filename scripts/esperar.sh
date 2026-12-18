#!/usr/bin/env bash
# Espera o JupyterLab ficar pronto antes de rodar algo dentro dele.
set -euo pipefail
cd "$(dirname "$0")/.."
if ! docker compose ps --status running jupyter 2>/dev/null | grep -q jupyter; then
  echo "O laboratorio nao esta no ar. Suba com: make subir" >&2
  exit 1
fi
for _ in $(seq 1 60); do
  if docker compose exec -T jupyter python -c "import torch" >/dev/null 2>&1; then
    exit 0
  fi
  sleep 2
done
echo "O container do Jupyter demorou a responder. Veja: make status" >&2
exit 1
