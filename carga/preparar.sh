#!/usr/bin/env bash
# Gera os dados da disciplina dentro do container (semente fixa).
set -euo pipefail
cd /app
python -m dados.gerar \${args:-}
