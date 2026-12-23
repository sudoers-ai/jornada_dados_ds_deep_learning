# -*- coding: utf-8 -*-
"""
A conferência e as células «a prova» contra respostas erradas, resultados antigos
e resultados certos. Roda sem Docker e sem pacotes extras: a rede é de mentira.

    python3 tests/test_conferencia.py
"""
import contextlib
import io
import json
import os
import re
import runpy
import sys
import tempfile
import types

sys.dont_write_bytecode = True
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)
ANSI = re.compile(r"\x1b\[[0-9;]*m")
NAN = float("nan")
TEMP = tempfile.mkdtemp()

FALHAS = []


def exige(condicao, texto):
    if not condicao:
        FALHAS.append(texto)


def modulo(nome, **atributos):
    m = types.ModuleType(nome)
    m.__dict__.update(atributos)
    sys.modules[nome] = m
    return m


def ler(caminho):
    with open(os.path.join(RAIZ, caminho), encoding="utf-8") as fh:
        return fh.read()


# o pacote de mentira evita o liga/__init__, que carrega o ambiente inteiro
TEMAS = [i % 3 for i in range(600)]
pacote = modulo("liga", __path__=[os.path.join(RAIZ, "liga")])
modulo("liga.comum", A="", C="", F="", N="", R="", V="", RAIZ=RAIZ, PASTA_SAIDA=TEMP)
pacote.dados = modulo("liga.dados", PASTA=TEMP, comentarios=lambda: (None, TEMAS, None, None, None))

import importlib  # noqa: E402

conferir = importlib.import_module("liga.conferir")
resultado = importlib.import_module("liga.resultado")
REF = json.loads(ler("liga/referencia.json"))
GRAVADO = {}
conferir.carregar = GRAVADO.get


def conferencia(etapa, dados):
    """(aprovou, o texto que o aluno lê, sem o rodapé)."""
    GRAVADO[etapa] = dados
    saida = io.StringIO()
    with contextlib.redirect_stdout(saida):
        ok = conferir.conferiu(etapa, silencioso=False)
    return ok, ANSI.sub("", saida.getvalue()).split("Travou?")[0]


def aprova(etapa, dados, caso):
    ok, texto = conferencia(etapa, dados)
    exige(ok, "etapa %d devia aprovar: %s\n%s" % (etapa, caso, texto))


def reprova(etapa, dados, caso):
    ok, texto = conferencia(etapa, dados)
    exige(not ok, "etapa %d devia reprovar: %s" % (etapa, caso))
    return texto


# ---- etapa 2: o freio
r2 = REF["2"]
freio = {"gap_sem": r2["gap_sem"], "gap_com": r2["gap_com"], "epocas_com": 40,
         "weight_decay": 0.01, "paciencia": 20, "epocas": 400, "oculta": 128, "lr": 0.01}
aprova(2, freio, "freio certo")
aprova(2, dict(freio, weight_decay=0.003, gap_com=r2["gap_sem"] / 2 - 0.01), "outro freio que corta a folga pela metade")
aprova(2, {k: freio[k] for k in ("gap_sem", "gap_com", "epocas_com")}, "json gravado pela versão anterior")
for caso, muda in (("sem weight_decay", {"weight_decay": 0.0}), ("sem paciência", {"paciencia": None}),
                   ("menos épocas", {"epocas": 40}), ("rede menor", {"oculta": 16}), ("lr que não aprende", {"lr": 1e-7}),
                   ("a folga não caiu pela metade", {"gap_com": r2["gap_sem"] * 0.6}),
                   ("folga nan", {"gap_com": NAN})):
    reprova(2, dict(freio, **muda), caso)

# ---- etapas 3, 4 e 5: o erro não mostra o valor esperado
vizinhos = [[(i + 3 * k) % 600 for k in range(1, 6)] for i in range(600)]
certo4 = {"pureza": 1.0, "vizinhos": vizinhos}
aprova(4, certo4, "matriz de vizinhos certa")
aprova(4, {"pureza": REF["4"]["pureza"]}, "json gravado pela versão anterior")
for caso, v in (("o número 1", 1), ("uma linha só", [vizinhos[0]]), ("4 colunas", [l[:4] for l in vizinhos]),
                ("o próprio comentário", [[i] + l[1:] for i, l in enumerate(vizinhos)]),
                ("o mesmo vizinho cinco vezes", [l[:1] * 5 for l in vizinhos]),
                ("vizinhos quaisquer", [[(i + k) % 600 for k in range(1, 6)] for i in range(600)])):
    reprova(4, {"pureza": 1.0, "vizinhos": v}, caso)

r3, r5 = REF["3"], REF["5"]
certo3 = {"acc_baseline": r3["acc_baseline"], "acc_cnn": r3["acc_cnn"]}
certo5 = {"acc_do_zero": r5["acc_do_zero"], "acc_transfer": r5["acc_transfer"], "extrator_da_base": True}
aprova(3, certo3, "acurácia certa (e json da versão anterior)")
aprova(5, certo5, "transferência certa")
aprova(5, {k: certo5[k] for k in ("acc_do_zero", "acc_transfer")}, "json gravado pela versão anterior")
reprova(5, dict(certo5, extrator_da_base=False), "extrator que não é o da base")

esperados = ["%.3f" % v for v in (r3["acc_baseline"], r3["acc_cnn"], REF["4"]["pureza"], REF["4"]["minimo"],
                                   r5["acc_do_zero"], r5["acc_transfer"])]
esperados = [e.replace(".", ",") for e in esperados]
for etapa, dados in ((3, {"acc_baseline": 0.5, "acc_cnn": 0.5}), (4, {"pureza": 0.5}),
                     (5, {"acc_do_zero": 0.5, "acc_transfer": 0.5})):
    texto = reprova(etapa, dados, "número errado")
    vazou = [e for e in esperados if e in texto]
    exige(not vazou and "esperado" not in texto, "etapa %d mostra o valor esperado: %s" % (etapa, texto))

# ---- as células «a prova»: o que o aluno escreveu errado não grava nem derruba
class CNN:
    def __init__(self, saidas=4):
        self.cabeca = types.SimpleNamespace(out_features=saidas)
        self.extrator = "outro"


redes_de_mentira = types.SimpleNamespace(CNN=CNN, acuracia=lambda *a: 1.0, n_parametros=lambda m: 1,
                                          mesmos_pesos=lambda a, b: a == b)


def prova(etapa, variaveis):
    """Roda a célula «a prova» do notebook da etapa. Devolve (o que ela gravou, o texto)."""
    nome = [n for n in os.listdir(os.path.join(RAIZ, "scripts", "notebooks")) if n.startswith("0%d_" % etapa)][0]
    blocos = ler("scripts/notebooks/" + nome).split("=== ")
    celula = [b for b in blocos if b.startswith("code\n") and "salvar(%d," % etapa in b][0][5:]
    gravou = []
    ambiente = dict(variaveis, salvar=lambda e, d: gravou.append(d), conferir=lambda e: None,
                    redes=redes_de_mentira)
    saida = io.StringIO()
    try:
        with contextlib.redirect_stdout(saida):
            exec(celula, ambiente)
    except Exception as e:      # noqa: BLE001
        FALHAS.append("etapa %d, a prova com %r: a célula quebra (%s: %s)"
                      % (etapa, {k: variaveis[k] for k in list(variaveis)[:2]}, type(e).__name__, e))
    return gravou, saida.getvalue()


par = (CNN(), 1.0)
duas = "a função devolve duas coisas"
for etapa, variaveis in (
        (1, {"modelo": par, "hist": None, "ap_baseline": 0.3}),
        (1, {"modelo": None, "hist": par, "ap_baseline": 0.3}),
        (2, {"com": par, "gap_sem": 0.25}),
        (3, {"modelo_cnn": par, "acc_cnn": par, "acc_baseline": 0.8, "Xte": None, "yte": None}),
        (5, {"modelo_novo": par, "acc_transfer": par, "acc_do_zero": 0.7, "Xn_te": None, "yn_te": None,
             "pesos_da_base": "base"})):
    gravou, texto = prova(etapa, variaveis)
    exige(not gravou and duas in texto.lower(), "etapa %d: os dois retornos juntos deviam pedir para separar" % etapa)
for etapa, variaveis in (
        (3, {"modelo_cnn": 1, "acc_cnn": 1, "acc_baseline": 0.8, "Xte": None, "yte": None}),
        (5, {"modelo_novo": 1, "acc_transfer": 1, "acc_do_zero": 0.7, "Xn_te": None, "yn_te": None,
             "pesos_da_base": "base"}),
        (5, {"modelo_novo": CNN(4), "acc_transfer": 1, "acc_do_zero": 0.7, "Xn_te": None, "yn_te": None,
             "pesos_da_base": "base"})):
    gravou, _ = prova(etapa, variaveis)
    exige(not gravou, "etapa %d: %r devia não gravar nada" % (etapa, list(variaveis.values())[0]))
try:
    import numpy as np
except ImportError:
    print("(sem numpy nesta máquina: as respostas erradas da etapa 4 foram conferidas só pela conferência)")
else:
    base4 = {"np": np, "yc": np.array(TEMAS), "pureza": 1}
    for caso, v in (("1", 1), ("o próprio", [[i] * 5 for i in range(600)]), ("formato", [[1, 2, 3]])):
        gravou, _ = prova(4, dict(base4, vizinhos=v))
        exige(not gravou, "etapa 4: vizinhos errados (%s) deviam não gravar nada" % caso)
    gravou, _ = prova(4, dict(base4, vizinhos=np.array(vizinhos)))
    exige(len(gravou) == 1 and gravou[0].get("vizinhos") == vizinhos and gravou[0].get("pureza") == 1.0,
          "etapa 4: a matriz certa devia ser gravada, com a pureza")

# ---- o json não se perde: o que não vira JSON não apaga o anterior, e arquivo quebrado não derruba
resultado.salvar(6, {"a": 1})
try:
    resultado.salvar(6, {"a": object()})
except TypeError:
    pass
try:
    exige(resultado.carregar(6) == {"a": 1}, "salvar com erro apagou o resultado anterior")
    with open(os.path.join(TEMP, "etapa5.json"), "w", encoding="utf-8") as fh:
        fh.write('{"acc_do_zero": ')
    exige(resultado.carregar(5) is None, "arquivo quebrado devia contar como não gravado")
except ValueError as e:
    exige(False, "carregar derruba com arquivo quebrado: %s" % e)
exige("str(decisao)" in ler("scripts/notebooks/06_vale_o_custo.txt"), "etapa 6: grave str(decisao)")

# ---- textos
exige("git checkout %s ou make notebooks" not in ler("tests/conferir_docs.py"), "conferir_docs sugere um comando que apaga a resposta")
exige("Que fração e do" not in ler("scripts/notebooks/04_texto_embeddings.txt"), "04: falta o acento")
for arq in ("README.md", "docs/faq.md"):
    texto = ler(arq)
    for m in re.finditer(r"git checkout (?:-- )?notebooks", texto):
        antes, depois = texto[max(0, m.start() - 400):m.start()], texto[m.end():m.end() + 500]
        exige("entregas/" in antes and "Sua vez" in depois,
              "%s: manda voltar o notebook sem guardar a cópia e trazer a «Sua vez»" % arq)


# ---- o testar_trilha, sem ambiente
def testar_trilha(args, pendencias):
    class Nada:
        def __init__(self, *a, **k):
            pass

        def preprocess(self, *a, **k):
            pass

    antes = dict(sys.modules)
    modulo("nbformat", read=lambda *a, **k: object(), write=lambda *a, **k: None)
    modulo("nbconvert")
    modulo("nbconvert.preprocessors", ExecutePreprocessor=Nada)
    modulo("liga.etapas", ETAPAS=[(1, "a", "a", True)], notebook=lambda n: "notebooks/x.ipynb")
    sys.modules["liga.gabarito"] = None          # o clone de mentira não tem a trilha preenchida
    pacote.__dict__.pop("gabarito", None)
    pacote.dados = modulo("liga.dados", preparar=lambda: None)
    rodou = []

    def conferiu(n=None, **_):
        rodou.append(n)
        return False

    modulo("liga.conferir", SUA_VEZ={1: "1.2"}, conferiu=conferiu, pendencias=lambda n: pendencias)
    argv, sys.argv = sys.argv, ["testar_trilha.py"] + args
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            globais = runpy.run_path(os.path.join(RAIZ, "tests", "testar_trilha.py"))
            globais["main"].__globals__["_limpar_saidas"] = lambda: None
            r = globais["main"]()
    finally:
        sys.argv = argv
        sys.modules.clear()
        sys.modules.update(antes)
    return r, rodou


so_a_sua_vez = ["a etapa 1 ainda nao gravou nada em saida/etapa1.json"]
r, _ = testar_trilha([], so_a_sua_vez)
exige(r == 0, "teste público: só a «Sua vez» pendente devia passar")
r, _ = testar_trilha([], ["a conferencia parou: deu ruim"])
exige(r != 0, "teste público: aceitou uma pendência que não é a da «Sua vez»")
r, rodou = testar_trilha(["--com-solucao"], so_a_sua_vez)
exige(r != 0 and not rodou, "--com-solucao sem a trilha preenchida devia ser erro, antes de rodar")

if FALHAS:
    print("\n".join("❌ " + f for f in FALHAS))
    print("%d falha(s)." % len(FALHAS))
    sys.exit(1)
print("✅ a conferência recusa as respostas erradas e mantém o progresso antigo")
