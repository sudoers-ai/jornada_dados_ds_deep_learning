# -*- coding: utf-8 -*-
"""
Executa os notebooks da trilha, em ordem, do jeito que o aluno faria.
Ferramenta de quem MANTEM o repositorio:

    make testar-trilha                             (apaga as saidas e roda tudo)
    make testar-trilha args=--salvar               (grava os executados em saida/)
    make testar-trilha args=--gerar-referencia     (regrava liga/referencia.json)

Os notebooks originais NAO sao alterados. Falha se uma celula der erro, se uma
conferencia nao fechar ou se ela passar ANTES de o notebook da etapa rodar
(a prova de que nenhuma etapa passa so por subir o ambiente).
"""
import glob
import os
import subprocess
import sys
import time

import nbformat
from nbconvert.preprocessors import ExecutePreprocessor

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.comum import C, F, R, V                                # noqa: E402
from liga.conferir import conferiu                               # noqa: E402
from liga.etapas import ETAPAS, notebook                         # noqa: E402
from liga import dados                                           # noqa: E402


def _limpar_saidas():
    for caminho in glob.glob(os.path.join(RAIZ, "saida", "etapa*.json")):
        os.remove(caminho)


def main():
    salvar, gerar = "--salvar" in sys.argv, "--gerar-referencia" in sys.argv
    dados.preparar()
    _limpar_saidas()
    for n, nome, _, _ in ETAPAS:
        if conferiu(n):
            print("%s❌ a prova da etapa %d passa antes de o notebook rodar%s" % (R, n, F))
            return 1
        inicio = time.time()
        nb = nbformat.read(os.path.join(RAIZ, notebook(n)), as_version=4)
        try:
            ExecutePreprocessor(timeout=1800, kernel_name="python3").preprocess(
                nb, {"metadata": {"path": os.path.join(RAIZ, "notebooks")}})
        except Exception as e:      # noqa: BLE001
            print("%s❌ %s: %s%s" % (R, notebook(n), str(e)[-1500:], F))
            return 1
        finally:
            if salvar:
                os.makedirs(os.path.join(RAIZ, "saida"), exist_ok=True)
                nbformat.write(nb, os.path.join(RAIZ, "saida", os.path.basename(notebook(n))))
        print("%s✅ %s%s %s(%.0fs)%s" % (V, notebook(n), F, C, time.time() - inicio, F), flush=True)
    if gerar:
        subprocess.check_call([sys.executable, os.path.join(RAIZ, "scripts", "gerar_referencia.py")])
        print("%sreferencia regravada; rode 'make testar-trilha' de novo para validar%s" % (C, F))
        return 0
    print()
    return 0 if conferiu(None, silencioso=False) else 1


if __name__ == "__main__":
    raise SystemExit(main())
