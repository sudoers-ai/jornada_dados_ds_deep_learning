# ❓ FAQ

> ⬅️ [README principal](../README.md)

**O treino vai ser lento sem GPU?** Nao. Tudo aqui foi desenhado para CPU: redes e
imagens pequenas, treinos de segundos a poucos minutos. Nao ha GPU na disciplina.

**Rodei duas vezes e deu o mesmo numero?** Sim, e de proposito. As sementes e o numero
de threads sao fixos. E por isso que a conferencia sabe o numero que cada etapa deve dar.

**`make conferir e=1` reclama de um numero diferente do esperado.** Alguma coisa no
caminho nao e a do roteiro (faltou padronizar, mudou um hiperparametro). A mensagem da
uma pista. Para restaurar: `make gabarito e=1` roda o notebook da etapa.

**Posso fechar o laboratorio?** `make derruba` para o container e mantem os dados e os
notebooks. Na proxima: `make subir`.

**Os dados sao reais?** Nao. Tudo e inventado, gerado com semente fixa: nenhum dado real
de cliente. As imagens sao formas desenhadas, e os comentarios saem de modelos de frase.

**De onde vem as imagens?** Nao ha conjunto de imagens externo: elas sao geradas no seu
ambiente (formas em cinza 16x16), com licenca livre porque sao sinteticas.

**`ports are not available` ao subir.** A porta 9420 esta ocupada. Abra o `.env`, troque
`PORTA_JUPYTER=9420` por outra (ex.: 9430) e `make subir` de novo.

**Travou algo?** `make diagnostico` junta tudo que o instrutor precisa.
