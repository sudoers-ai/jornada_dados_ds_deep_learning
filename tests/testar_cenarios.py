# -*- coding: utf-8 -*-
"""
Testa os chamados do dia a dia (cenarios/), do jeito que o aluno faria.

Ferramenta de quem MANTEM o repositorio:

    make testar-cenarios            abre, reprova, pede as dicas e desfaz cada chamado
    make testar-cenarios s=PASTA    e tambem roda PASTA/<c>.py como chamados/<c>.py e confere que passa,
                                    e que cada PASTA/<c>.erradaN.py FALHA

As solucoes NAO ficam neste repositorio, que e publico. O estado do aluno
(.cenarios.json e a pasta chamados/) e guardado antes e devolvido no fim.
Falha se um chamado nao abre, se a conferencia passa sem resolver, se a solucao
nao passa, se uma solucao errada passa, se o desfazer deixa sobra, ou se as
saidas da trilha (saida/etapa*.json) mudarem.
"""
import contextlib
import glob
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import cenarios                          # noqa: E402
from liga.comum import C, F, R, V                  # noqa: E402

ANSI = re.compile(r"\x1b\[[0-9;]*m")


def rodar(*args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        codigo = cenarios.main(list(args))
    linhas = [l.strip() for l in ANSI.sub("", buf.getvalue()).splitlines() if l.strip()]
    return codigo, (linhas[-1] if linhas else "")


def saidas_trilha():
    return sorted(glob.glob(os.path.join(RAIZ, "saida", "etapa*.json")))


def artefatos_chamado():
    arts = []
    for padrao in ("j*.pt", "p*.pt", "s*.pt", "j*_*.json", "p*_*.json", "s*_*.json", "j*_notas.json"):
        arts += glob.glob(os.path.join(RAIZ, "saida", padrao))
    return sorted(set(arts))


def aplicar(caminho, c):
    destino = os.path.join(cenarios.TRABALHO, c + ".py")
    os.makedirs(cenarios.TRABALHO, exist_ok=True)
    shutil.copyfile(caminho, destino)
    p = subprocess.run([sys.executable, "-W", "ignore", "-c",
                        "import runpy; runpy.run_path(%r, run_name='__main__')" % destino],
                       cwd=RAIZ, capture_output=True, text=True)
    return p.returncode, (p.stderr.strip().splitlines() or [""])[-1]


def main():
    solucoes = sys.argv[sys.argv.index("--solucoes") + 1] if "--solucoes" in sys.argv else None
    guarda = tempfile.mkdtemp()
    for nome in (".cenarios.json", "chamados"):
        origem = os.path.join(RAIZ, nome)
        if os.path.isdir(origem):
            shutil.copytree(origem, os.path.join(guarda, nome))
        elif os.path.isfile(origem):
            shutil.copy2(origem, guarda)

    erros = []

    def falhou(c, texto):
        erros.append("%s: %s" % (c, texto))
        print("  %s❌ %s: %s%s" % (R, c, texto, F))

    try:
        rodar("abrir", "0")
        saidas_antes = saidas_trilha()
        tem = cenarios.existentes()
        if not tem:
            falhou("-", "nenhum chamado em cenarios/")
        for c in tem:
            texto = cenarios.ler(c, "chamado.md")
            if not re.search(r"^\*\*De:\*\*", texto, re.M) or not texto.startswith("# "):
                falhou(c, "chamado.md sem '# Titulo' ou sem '**De:**'")
            for arq in ("dica1.md", "dica2.md", "dica3.md", "cenario.py"):
                if not os.path.isfile(os.path.join(cenarios.PASTA, c, arq)):
                    falhou(c, "falta cenarios/%s/%s" % (c, arq))
            if rodar("conferir", c)[0] == 0:
                falhou(c, "a conferencia passou com o chamado fechado")
            if rodar("abrir", c)[0] != 0:
                falhou(c, "nao abriu")
                continue
            cod, ultima = rodar("conferir", c)
            if cod == 0 or not ultima.startswith("❌"):
                falhou(c, "a conferencia passou sem resolver")
            else:
                print("  %s✅%s %s reprova o problema: %s%s%s" % (V, F, c, C, ultima, F))
            for n in range(1, 4):
                if rodar("dica", c)[0] != 0:
                    falhou(c, "make dica falhou na dica %d" % n)
            if solucoes:
                sol = os.path.join(RAIZ, solucoes, c + ".py")
                if not os.path.isfile(sol):
                    falhou(c, "sem solucao em %s" % sol)
                else:
                    rodar("abrir", c)
                    cod, erro = aplicar(sol, c)
                    if cod != 0:
                        falhou(c, "a solucao deu erro: " + erro)
                    elif rodar("conferir", c)[0] != 0:
                        falhou(c, "a solucao nao passou")
                    else:
                        print("  %s✅%s %s aprova a solucao" % (V, F, c))
                for errada in sorted(glob.glob(os.path.join(RAIZ, solucoes, c + ".errada*.py"))):
                    rodar("abrir", c)
                    cod, erro = aplicar(errada, c)
                    if cod == 0 and rodar("conferir", c)[0] == 0:
                        falhou(c, "a solucao errada passou: " + os.path.basename(errada))
                    else:
                        print("  %s✅%s %s reprova %s" % (V, F, c, os.path.basename(errada)))
        rodar("abrir", "0")
        sobra = artefatos_chamado()
        if sobra:
            falhou("c=0", "o desfazer deixou: " + ", ".join(os.path.basename(x) for x in sobra))
        if saidas_trilha() != saidas_antes:
            falhou("-", "as saidas da trilha (saida/etapa*.json) mudaram")
    finally:
        rodar("abrir", "0")
        for nome in (".cenarios.json", "chamados"):
            alvo = os.path.join(RAIZ, nome)
            if os.path.isdir(alvo):
                shutil.rmtree(alvo)
            elif os.path.isfile(alvo):
                os.remove(alvo)
            salvo = os.path.join(guarda, nome)
            if os.path.isdir(salvo):
                shutil.copytree(salvo, alvo)
            elif os.path.isfile(salvo):
                shutil.copy2(salvo, alvo)
        shutil.rmtree(guarda, ignore_errors=True)
        for art in artefatos_chamado():
            os.remove(art)

    print()
    if erros:
        print("%s❌ %d problema(s) nos chamados.%s" % (R, len(erros), F))
        return 1
    print("%s✅ %d chamado(s) testados%s.%s" % (V, len(tem), " com as solucoes" if solucoes else "", F))
    return 0


if __name__ == "__main__":
    sys.exit(main())
