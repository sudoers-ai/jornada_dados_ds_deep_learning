# -*- coding: utf-8 -*-
"""
A prova de cada etapa.

    make conferir e=1        (no terminal)
    conferir(1)              (no notebook)
    make conferir            (todas)

A conferencia le o que a etapa gravou em saida/etapaN.json e compara com o
numero que o roteiro espera (liga/referencia.json), com uma tolerancia (o
treino tem ruido, mas com semente e thread fixas o numero fica estavel).
"""
import json
import os
import sys

from liga.comum import C, F, N, R, RAIZ, V, A
from liga.etapas import ETAPAS, QUE_CONTAM, info, notebook, pasta
from liga.resultado import carregar

_REF = None


def referencia():
    global _REF
    if _REF is None:
        with open(os.path.join(RAIZ, "liga", "referencia.json"), encoding="utf-8") as fh:
            _REF = json.load(fh)
    return _REF


def _f(v):
    return ("%.3f" % v).replace(".", ",")


class _Relatorio:
    def __init__(self):
        self.linhas, self.pend = [], []

    def ok(self, texto):
        self.linhas.append("  %s✅%s %s" % (V, F, texto))

    def erro(self, texto, *detalhes):
        self.pend.append(texto)
        self.linhas.append("  %s❌%s %s" % (R, F, texto))
        for d in detalhes:
            self.linhas.append("       %s" % d)


def _perto(a, b, tol):
    return abs(float(a) - float(b)) <= tol


# a secao do notebook em que esta a «Sua vez» de cada etapa
SUA_VEZ = {1: "1.2", 2: "2.2", 3: "3.2", 4: "4.2", 5: "5.2", 6: "6.3"}


def _falta(rel, etapa):
    rel.erro("a etapa %d ainda nao gravou nada em saida/etapa%d.json" % (etapa, etapa),
             "preencha a «Sua vez» da seção %s no notebook %s e rode as células" % (SUA_VEZ[etapa], notebook(etapa)))


def _etapa_0(rel):
    from liga.dados import PASTA
    faltam = [a for a in ("fraude.npz", "imagens.npz", "comentarios.npz")
              if not os.path.exists(os.path.join(PASTA, a))]
    if faltam:
        rel.erro("faltam os dados: %s" % ", ".join(faltam), "rode no terminal: make carregar")
    else:
        rel.ok("os tres conjuntos de dados estao gerados (fraude, imagens, comentarios)")
    d = carregar(0)
    if not d or "conferido" not in d:
        rel.erro("falta rodar o notebook 00_ambiente ate o fim (ele grava saida/etapa0.json)",
                 "rode o notebook %s" % notebook(0))
    else:
        rel.ok("o notebook do ambiente rodou e contou %d pedidos de treino" % d.get("pedidos_treino", 0))


def _etapa_1(rel, ref):
    d = carregar(1)
    if not d:
        return _falta(rel, 1)
    tol = ref["tol"]
    for chave in ("ap_baseline", "ap_mlp"):
        if chave not in d:
            return rel.erro("saida/etapa1.json nao tem '%s'" % chave, "rode o notebook inteiro")
    if not _perto(d["ap_baseline"], ref["ap_baseline"], tol):
        rel.erro("o baseline (regressao logistica) deu AP %s, esperado %s" % (_f(d["ap_baseline"]), _f(ref["ap_baseline"])),
                 "ele e o LogisticRegression do roteiro, na mesma divisao treino/teste")
    else:
        rel.ok("o baseline classico marcou AP = %s, como esperado" % _f(d["ap_baseline"]))
    if not _perto(d["ap_mlp"], ref["ap_mlp"], tol):
        rel.erro("a rede deu AP %s, esperado %s" % (_f(d["ap_mlp"]), _f(ref["ap_mlp"])),
                 "confira o desenho do treino pedido na «Sua vez» (seção 1.2)")
    elif d["ap_mlp"] < d["ap_baseline"]:
        rel.erro("a rede (AP %s) nao superou o baseline (AP %s)" % (_f(d["ap_mlp"]), _f(d["ap_baseline"])))
    else:
        rel.ok("a rede marcou AP = %s e superou o baseline (a fraude mora numa interacao)" % _f(d["ap_mlp"]))


def _etapa_2(rel, ref):
    d = carregar(2)
    if not d:
        return _falta(rel, 2)
    tol = ref["tol"]
    for chave in ("gap_sem", "gap_com"):
        if chave not in d:
            return rel.erro("saida/etapa2.json nao tem '%s'" % chave, "rode o notebook inteiro")
    if not _perto(d["gap_sem"], ref["gap_sem"], tol):
        rel.erro("a folga treino-validacao SEM regularizacao deu %s, esperado %s" % (_f(d["gap_sem"]), _f(ref["gap_sem"])))
    else:
        rel.ok("sem regularizacao, a folga treino-validacao e %s (o modelo decora)" % _f(d["gap_sem"]))
    if not _perto(d["gap_com"], ref["gap_com"], tol):
        rel.erro("a folga COM regularizacao e parada antecipada deu %s, esperado %s" % (_f(d["gap_com"]), _f(ref["gap_com"])),
                 "experimente outro weight_decay e outra paciencia, nas faixas da «Sua vez» (seção 2.2)")
    elif d["gap_com"] >= d["gap_sem"]:
        rel.erro("a regularizacao nao diminuiu a folga (%s com, %s sem)" % (_f(d["gap_com"]), _f(d["gap_sem"])))
    else:
        rel.ok("com regularizacao e parada antecipada, a folga cai para %s" % _f(d["gap_com"]))


def _etapa_3(rel, ref):
    d = carregar(3)
    if not d:
        return _falta(rel, 3)
    tol = ref["tol"]
    for chave in ("acc_baseline", "acc_cnn"):
        if chave not in d:
            return rel.erro("saida/etapa3.json nao tem '%s'" % chave, "rode o notebook inteiro")
    if not _perto(d["acc_baseline"], ref["acc_baseline"], tol):
        rel.erro("o baseline (regressao nos pixels) deu acuracia %s, esperado %s" % (_f(d["acc_baseline"]), _f(ref["acc_baseline"])))
    else:
        rel.ok("o baseline nos pixels marcou acuracia %s" % _f(d["acc_baseline"]))
    if not _perto(d["acc_cnn"], ref["acc_cnn"], tol):
        rel.erro("a CNN deu acuracia %s, esperado %s" % (_f(d["acc_cnn"]), _f(ref["acc_cnn"])),
                 "confira as classes, as épocas e a lr pedidas na «Sua vez» (seção 3.2)")
    elif d["acc_cnn"] <= d["acc_baseline"]:
        rel.erro("a CNN (%s) nao superou o baseline (%s)" % (_f(d["acc_cnn"]), _f(d["acc_baseline"])))
    else:
        rel.ok("a CNN marcou acuracia %s e superou o baseline" % _f(d["acc_cnn"]))


def _etapa_4(rel, ref):
    d = carregar(4)
    if not d:
        return _falta(rel, 4)
    tol = ref["tol"]
    if "pureza" not in d:
        return rel.erro("saida/etapa4.json nao tem 'pureza'", "rode o notebook inteiro")
    if not _perto(d["pureza"], ref["pureza"], tol):
        rel.erro("a pureza dos vizinhos deu %s, esperado %s" % (_f(d["pureza"]), _f(ref["pureza"])),
                 "confira: vizinhos por cosseno, 5 por comentário, sem contar o próprio (seção 4.2)")
    elif d["pureza"] < ref["minimo"]:
        rel.erro("a pureza (%s) ficou abaixo do minimo (%s): os vizinhos nao sao do mesmo tema" % (_f(d["pureza"]), _f(ref["minimo"])))
    else:
        rel.ok("os vizinhos de um comentario sao do mesmo tema em %s dos casos" % _f(d["pureza"]))


def _etapa_5(rel, ref):
    d = carregar(5)
    if not d:
        return _falta(rel, 5)
    tol = ref["tol"]
    for chave in ("acc_do_zero", "acc_transfer"):
        if chave not in d:
            return rel.erro("saida/etapa5.json nao tem '%s'" % chave, "rode o notebook inteiro")
    if not _perto(d["acc_do_zero"], ref["acc_do_zero"], tol):
        rel.erro("a rede treinada do zero (poucos rotulos) deu %s, esperado %s" % (_f(d["acc_do_zero"]), _f(ref["acc_do_zero"])))
    else:
        rel.ok("do zero, com so 90 rotulos, a acuracia e %s" % _f(d["acc_do_zero"]))
    if not _perto(d["acc_transfer"], ref["acc_transfer"], tol):
        rel.erro("a transferencia deu %s, esperado %s" % (_f(d["acc_transfer"]), _f(ref["acc_transfer"])),
                 "confira: extrator da base grande congelado, so a cabeca treina")
    elif d["acc_transfer"] <= d["acc_do_zero"]:
        rel.erro("a transferencia (%s) nao superou o treino do zero (%s)" % (_f(d["acc_transfer"]), _f(d["acc_do_zero"])))
    else:
        rel.ok("a transferencia marcou %s: mais acerto com menos dados" % _f(d["acc_transfer"]))


def _etapa_6(rel, ref):
    d = carregar(6)
    if not d:
        return _falta(rel, 6)
    tol = ref["tol"]
    for chave in ("ap_classico", "ap_rede", "params_rede", "decisao"):
        if chave not in d:
            return rel.erro("saida/etapa6.json nao tem '%s'" % chave, "rode o notebook inteiro")
    if not _perto(d["ap_classico"], ref["ap_classico"], tol) or not _perto(d["ap_rede"], ref["ap_rede"], tol):
        rel.erro("os AP da comparacao nao batem (classico %s, rede %s; esperado %s e %s)"
                 % (_f(d["ap_classico"]), _f(d["ap_rede"]), _f(ref["ap_classico"]), _f(ref["ap_rede"])))
    else:
        rel.ok("a comparacao: classico AP %s, rede AP %s" % (_f(d["ap_classico"]), _f(d["ap_rede"])))
    if int(d["params_rede"]) != int(ref["params_rede"]):
        rel.erro("a rede tem %s parametros, esperado %s" % (d["params_rede"], ref["params_rede"]))
    else:
        rel.ok("a rede tem %s parametros (o classico tem bem menos): o custo entra na decisao" % d["params_rede"])
    if str(d["decisao"]).strip().lower() != str(ref["decisao"]).strip().lower():
        rel.erro("a decisao registrada foi '%s', e nao e a que a regra da 6.3 da para esses numeros" % d["decisao"],
                 "aplique a regra ao ganho de AP, e escreva o texto do jeito que o notebook pede")
    else:
        rel.ok("a decisao considera acerto, tempo e tamanho: '%s'" % d["decisao"])


_CONF = {1: _etapa_1, 2: _etapa_2, 3: _etapa_3, 4: _etapa_4, 5: _etapa_5, 6: _etapa_6}


def conferir(etapa=None):
    conferiu(etapa, silencioso=False)


def conferiu(etapa=None, silencioso=True):
    if etapa in (None, "", "todas"):
        return all([conferiu(n, silencioso) for n, _, _, _ in ETAPAS])
    try:
        etapa = int(etapa)
        assert 0 <= etapa <= 6
    except (ValueError, AssertionError):
        print("%s❌ Nao conheco a etapa '%s'.%s Use um numero de 0 a 6." % (R, etapa, F))
        return False
    rel = _Relatorio()
    try:
        if etapa == 0:
            _etapa_0(rel)
        else:
            _CONF[etapa](rel, referencia()[str(etapa)])
    except Exception as e:      # noqa: BLE001
        rel.erro("a conferencia parou: %s" % (str(e).splitlines() or [repr(e)])[0][:140])
    if not silencioso:
        nome = info(etapa)[1]
        print()
        print("%sConferindo a etapa %d%s  %s(%s)%s" % (N, etapa, F, C, nome, F))
        print()
        print("\n".join(rel.linhas))
        print()
        if rel.pend:
            print("%s   🧭 Travou? Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve.\n"
                  "   Leia o «FAQ» do curso, rode make conferir e=%d para ver o que falta e peça ajuda na Recepção da Liga (o grupo em que você entra pelo link que o Cogno te envia\n"
                  "   no privado ao entrar na Liga): cole essa saída e marque o Oráculo.\n"
                  "   Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.%s"
                  % (C, etapa, F))
            print()
            print("   %sRoteiro: %s/README.md%s" % (C, pasta(etapa), F))
            print("%s❌ %d pendencia(s) na etapa %d.%s Corrija e confira de novo." % (R, len(rel.pend), etapa, F))
        else:
            print("%s✅ Etapa %d conferida!%s" % (V, etapa, F))
        print()
    return not rel.pend


def main():
    return 0 if conferiu(sys.argv[1] if len(sys.argv) > 1 else "todas", silencioso=False) else 1


if __name__ == "__main__":
    raise SystemExit(main())
