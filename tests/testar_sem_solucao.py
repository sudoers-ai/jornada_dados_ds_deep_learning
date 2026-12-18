# -*- coding: utf-8 -*-
"""
Prova publica: sem nada feito, NENHUMA etapa da trilha passa.

Ferramenta de quem MANTEM o repositorio (chamada pelo make testar-sem-solucao):
gera os dados do momento, apaga as saidas e confere que cada etapa (0 a 6)
REPROVA enquanto o aluno nao rodou o notebook. Nao imprime numero nem gabarito:
so o nome da etapa e reprovado/ok.
"""
import glob
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.comum import F, R, V            # noqa: E402
from liga.conferir import conferiu        # noqa: E402
from liga.etapas import ETAPAS            # noqa: E402
from liga import dados                    # noqa: E402


def main():
    dados.preparar()
    for caminho in glob.glob(os.path.join(RAIZ, "saida", "etapa*.json")):
        os.remove(caminho)
    erros = []
    for n, nome, _, _ in ETAPAS:
        if conferiu(n):
            erros.append(n)
            print("  %s❌ a etapa %d (%s) passou SEM o notebook rodar%s" % (R, n, nome, F))
        else:
            print("  %s✅%s etapa %d (%s) reprova sem nada feito" % (V, F, n, nome))
    print()
    if erros:
        print("%s❌ %d etapa(s) passam sem solucao.%s" % (R, len(erros), F))
        return 1
    print("%s✅ nenhuma etapa passa sem solucao.%s" % (V, F))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
