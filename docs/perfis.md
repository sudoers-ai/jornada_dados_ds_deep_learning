# 👥 Perfis

> ⬅️ [README principal](../README.md)

A disciplina serve a dois ritmos.

**Quem esta comecando em deep learning.** Siga a trilha na ordem, rode cada notebook
inteiro e confira (`make conferir e=N`). Cada etapa fecha com uma prova objetiva: o
número que a sua rede deu bate com o do roteiro. Use `make gabarito e=N` só quando travar.

**Quem já treina redes.** Leia os roteiros em diagonal, rode a trilha de uma vez
(`make gabarito e=0` até `e=6`) e va direto aos chamados do dia a dia (`make cenarios`):
problemas reais (rede que não aprende, treino não reproduzível, modelo que erra ao
recarregar) com conferência automatica.

Em todos os casos, só CPU: as redes e as imagens são pequenas de propósito, e o treino
leva de segundos a poucos minutos.
