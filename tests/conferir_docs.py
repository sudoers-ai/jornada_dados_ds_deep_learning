# -*- coding: utf-8 -*-
"""
Confere se a documentacao, os roteiros e os notebooks dizem a MESMA coisa.

Ferramenta de quem MANTEM o repositorio. Roda sem Docker:

    python3 tests/conferir_docs.py

O que e conferido:
  1. todo link relativo e toda imagem citada nos .md e nos notebooks existe;
  2. todo `make <alvo>` citado existe no Makefile;
  3. todo `e=<etapa>` citado e uma etapa da trilha (0 a 6);
  4. cada etapa da trilha tem um roteiro que cita o notebook e o `make conferir`;
  5. cada notebook fecha com a "Sua vez": uma celula que grava (`salvar(`) e
     confere (`conferir(`) - nenhuma etapa passa so por subir o ambiente;
  6. os notebooks estao em dia com as fontes em scripts/notebooks/;
  7. os notebooks estao SEM saida (o aluno os recebe limpos).
"""
import json
import os
import re
import sys
from urllib.parse import unquote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, R, F = "\033[92m", "\033[91m", "\033[0m"
erros = []
IGNORAR = {".git", "saida", "node_modules", ".ipynb_checkpoints", "dados"}


def ler(caminho):
    with open(os.path.join(RAIZ, caminho), encoding="utf-8") as fh:
        return fh.read()


def arquivos(ext):
    for raiz, pastas, nomes in os.walk(RAIZ):
        pastas[:] = [p for p in pastas if p not in IGNORAR]
        for n in nomes:
            if n.endswith(ext):
                yield os.path.relpath(os.path.join(raiz, n), RAIZ)


def textos():
    for md in arquivos(".md"):
        yield md, ler(md)
    for nb in arquivos(".ipynb"):
        cel = json.loads(ler(nb))["cells"]
        yield nb, "\n".join("".join(c["source"]) for c in cel if c["cell_type"] == "markdown")


# 1. links e imagens
n_links = 0
for arq, texto in textos():
    sem_codigo = re.sub(r"```.*?```", "", texto, flags=re.S)
    for alvo in re.findall(r"\]\(([^)\s]+)", sem_codigo):
        if re.match(r"(https?|mailto):", alvo) or alvo.startswith("#"):
            continue
        caminho = unquote(alvo.split("#")[0])
        destino = os.path.normpath(os.path.join(RAIZ, os.path.dirname(arq), caminho))
        n_links += 1
        if not os.path.exists(destino):
            erros.append("%s: link quebrado -> %s" % (arq, alvo))

# 2 e 3. comandos make e etapas
_mk = ler("Makefile") + ("\n" + ler("liga.mk") if os.path.exists(os.path.join(RAIZ, "liga.mk")) else "")
alvos_make = set(re.findall(r"^([a-zA-Z0-9_-]+):", _mk, re.M))
ETAPAS_VALIDAS = {str(n) for n in range(0, 7)} | {"N"}
n_make = 0
for arq, texto in textos():
    for alvo, resto in re.findall(r"\bmake ([a-z][a-z0-9_-]*)([^\n`|]*)", texto):
        if alvo in ("command", "git", "install"):
            continue
        n_make += 1
        if alvo not in alvos_make:
            erros.append("%s: make %s nao existe no Makefile" % (arq, alvo))
        if alvo == "conferir":
            for e in re.findall(r"\be=(\w+)", resto):
                if e not in ETAPAS_VALIDAS:
                    erros.append("%s: make %s e=%s: a trilha vai da etapa 0 a 6" % (arq, alvo, e))

# 4. cada etapa tem roteiro que cita o notebook e o conferir
#    carrega liga/etapas.py direto (so biblioteca padrao): importar o pacote
#    liga inteiro puxaria numpy, que nao existe no runner limpo (so python3).
import importlib.util
_spec = importlib.util.spec_from_file_location(
    "liga_etapas", os.path.join(RAIZ, "liga", "etapas.py"))
_etapas = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_etapas)
ETAPAS = _etapas.ETAPAS
n_etapas = 0
for n, nome, pasta, _ in ETAPAS:
    roteiro = os.path.join("trilha", pasta, "README.md")
    n_etapas += 1
    if not os.path.exists(os.path.join(RAIZ, roteiro)):
        erros.append("falta o roteiro %s" % roteiro)
        continue
    txt = ler(roteiro)
    if ("%s.ipynb" % pasta) not in txt:
        erros.append("%s: nao cita o notebook %s.ipynb" % (roteiro, pasta))
    if "make conferir" not in txt:
        erros.append("%s: nao cita 'make conferir'" % roteiro)

# 5. cada notebook fecha com salvar( e conferir(
n_nb = 0
for fonte in sorted(arquivos(".txt")):
    if not fonte.startswith(os.path.join("scripts", "notebooks")):
        continue
    n_nb += 1
    corpo = ler(fonte)
    if "conferir(" not in corpo:
        erros.append("%s: nao chama conferir() (a prova da etapa)" % fonte)
    if "salvar(" not in corpo:
        erros.append("%s: nao chama salvar() (a Sua vez que a conferencia le)" % fonte)

# 5b. a «Sua vez»: cada etapa que conta tem uma celula "# SUA VEZ", com as variaveis vazias
for n, _, pasta, conta in ETAPAS:
    cel = json.loads(ler("notebooks/%s.ipynb" % pasta))["cells"]
    lacunas = ["".join(c["source"]) for c in cel
               if c["cell_type"] == "code" and "".join(c["source"]).startswith("# SUA VEZ")]
    if len(lacunas) != (1 if conta else 0):
        erros.append("notebooks/%s.ipynb: %d celula(s) «SUA VEZ»" % (pasta, len(lacunas)))
    for linha in "\n".join(lacunas).splitlines():
        if linha.strip() and not linha.startswith("#") and not re.match(r"\w+(, \w+)* = None(, None)*\b", linha):
            erros.append("notebooks/%s.ipynb: a «Sua vez» veio preenchida: %s" % (pasta, linha.strip()))

# 6. notebooks em dia com as fontes
for fonte in sorted(arquivos(".txt")):
    if not fonte.startswith(os.path.join("scripts", "notebooks")):
        continue
    nb = os.path.join("notebooks", os.path.basename(fonte).replace(".txt", ".ipynb"))
    if not os.path.exists(os.path.join(RAIZ, nb)):
        erros.append("%s: falta o notebook (rode make notebooks)" % nb)
        continue
    blocos = [b.strip() for b in re.split(r"^=== \w+\n", ler(fonte), flags=re.M)[1:]]
    cel = ["".join(c["source"]).strip() for c in json.loads(ler(nb))["cells"]]
    for bloco in blocos:
        if bloco and bloco not in cel:
            erros.append("%s: desatualizado em relacao a %s (rode make notebooks)" % (nb, fonte))
            break

# 7. notebooks sem saida
for nb in sorted(arquivos(".ipynb")):
    if not nb.startswith("notebooks" + os.sep):
        continue
    rodadas = [c for c in json.loads(ler(nb))["cells"]
               if c["cell_type"] == "code" and (c.get("execution_count") or c.get("outputs"))]
    if rodadas:
        erros.append("%s: tem %d celula(s) com saida. O aluno recebe os notebooks limpos "
                     "(para limpar sem apagar o que foi escrito: jupyter nbconvert --clear-output --inplace %s)"
                     % (nb, len(rodadas), nb))

# o gabarito da trilha fica so no repositorio privado de provas -----------
for _raiz, _pastas, _nomes in os.walk(RAIZ):
    _pastas[:] = [p for p in _pastas
                  if p not in {".git", "__pycache__", "saida", "chamados", "node_modules", ".ipynb_checkpoints"}]
    for _n in _nomes:
        _rel = os.path.relpath(os.path.join(_raiz, _n), RAIZ)
        if any(p.startswith("gabarito") for p in _rel.split(os.sep)):
            erros.append("%s: o gabarito fica so no repositorio privado de provas" % _rel)
        elif _n == "Makefile" or _n.endswith((".py", ".sh", ".md", ".txt", ".ipynb", ".yml", ".mk")):
            with open(os.path.join(_raiz, _n), encoding="utf-8", errors="replace") as _fh:
                if re.search(r"make +gabarit[o]", _fh.read()):
                    erros.append("%s: ainda oferece o atalho de gabarito" % _rel)
with open(os.path.join(RAIZ, "Makefile"), encoding="utf-8") as _fh:
    if re.search(r"^gabarit[o][\w-]*:", _fh.read(), re.M):
        erros.append("Makefile: o alvo de gabarito voltou ao curso")

# quem travou e mandado a uma secao de ajuda que existe ---------------------
_titulos, _citados = set(), []
for _raiz, _pastas, _nomes in os.walk(RAIZ):
    _pastas[:] = [p for p in _pastas if p not in {".git", "__pycache__", "saida", "node_modules", ".ipynb_checkpoints"}]
    for _n in _nomes:
        if not _n.endswith((".md", ".py", ".sh")) or _n == "conferir_docs.py":
            continue
        with open(os.path.join(_raiz, _n), encoding="utf-8", errors="replace") as _fh:
            _txt = _fh.read()
        if _n.endswith(".md"):
            _titulos.update(re.sub(r"^\W+", "", t).strip() for t in re.findall(r"^#+[ \t]+(.+)$", _txt, re.M))
        for _s in re.findall(r"Leia\s+o\s+«([^»]+)»\s+d[ao]\s+(?:etapa|curso),", _txt):
            _citados.append((os.path.relpath(os.path.join(_raiz, _n), RAIZ), _s))
for _arq, _s in _citados:
    if _s not in _titulos:
        erros.append("%s: manda ler o «%s», e nenhuma secao tem esse titulo" % (_arq, _s))

print("links: %d   comandos make: %d   etapas: %d   notebooks: %d" % (n_links, n_make, n_etapas, n_nb))
if erros:
    for e in erros:
        print("%s❌%s %s" % (R, F, e))
    print("%s%d problema(s).%s" % (R, len(erros), F))
    sys.exit(1)
print("%s✅ Documentacao, roteiros e notebooks consistentes.%s" % (V, F))
