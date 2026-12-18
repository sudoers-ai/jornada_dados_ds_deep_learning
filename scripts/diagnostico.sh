#!/usr/bin/env bash
# Junta tudo que o instrutor precisa para ajudar.
set -uo pipefail
cd "$(dirname "$0")/.."
echo "=== docker compose ps ==="; docker compose ps 2>&1 || true
echo "=== versoes ==="; docker --version 2>&1; docker compose version 2>&1 || true
echo "=== uso de memoria ==="; docker stats --no-stream 2>&1 || true
echo "=== ultimos logs do jupyter ==="; docker compose logs --tail 40 jupyter 2>&1 || true
echo "=== dados gerados ==="; ls -la dados/gerados 2>&1 || true
echo "=== saidas ==="; ls -la saida 2>&1 || true
