# -*- coding: utf-8 -*-
"""
Ferramentas da disciplina. Nos notebooks:

    from liga import dados, redes, semente, salvar, conferir, progresso

    semente(0)                 -> fixa tudo que poderia variar no treino
    dados.fraude()             -> os dados do antifraude
    redes.treinar_mlp(...)     -> treina uma rede pequena
    salvar(1, {...})           -> grava o resultado da etapa (a conferencia le)
    conferir(1)                -> compara o seu resultado com o do roteiro
    progresso()                -> o seu placar na trilha
"""
from liga.comum import semente                      # noqa: F401
from liga import dados, redes                        # noqa: F401
from liga.resultado import salvar, carregar          # noqa: F401
from liga.conferir import conferir                   # noqa: F401
from liga.progresso import progresso                 # noqa: F401
