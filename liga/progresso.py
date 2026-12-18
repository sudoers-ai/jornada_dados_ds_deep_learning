# -*- coding: utf-8 -*-
"""O seu placar na trilha:  make progresso  ou  progresso()"""
from liga.comum import A, C, F, N, V
from liga.conferir import conferiu
from liga.etapas import ETAPAS
from liga.resultado import carregar


def progresso():
    feitas = contam = 0
    print()
    print("%sO seu placar%s   %s(as etapas 1 a 6 contam; a 0 e preparo)%s" % (N, F, C, F))
    print()
    for n, nome, _, conta in ETAPAS:
        ok = conferiu(n)
        comecou = carregar(n) is not None
        if ok:
            estado = "%s✅ conferida%s" % (V, F)
        elif comecou:
            estado = "%s⚠️  com pendencias: make conferir e=%d%s" % (A, n, F)
        else:
            estado = "%s⏳ a fazer%s" % (C, F)
        if conta:
            contam += 1
            feitas += 1 if ok else 0
        marca = " " if conta else "·"
        print("  %s Etapa %d  %-24s %s" % (marca, n, nome, estado))
    print()
    print("  %s  %d de %d etapas que contam concluidas" % ("█" * feitas + "░" * (contam - feitas), feitas, contam))
    if feitas == contam:
        print("  %s🏁 Trilha completa. Siga para os chamados do dia a dia: make cenarios%s" % (V, F))
    print()


if __name__ == "__main__":
    progresso()
