# ❓ FAQ

> ⬅️ [README principal](../README.md)

**O treino vai ser lento sem GPU?** Não. Tudo aqui foi desenhado para CPU: redes e
imagens pequenas, treinos de segundos a poucos minutos. Não há GPU na disciplina.

**Rodei duas vezes e deu o mesmo número?** Sim, e de propósito. As sementes e o número
de threads são fixos. E por isso que a conferência sabe o número que cada etapa deve dar.

**`make conferir e=1` reclama de um número diferente do esperado.** Alguma coisa no
caminho não e a do roteiro (faltou padronizar, mudou um hiperparâmetro). A mensagem da
uma pista. Para restaurar: `make gabarito e=1` roda o notebook da etapa.

**Posso fechar o laboratório?** `make derruba` para o container e mantem os dados e os
notebooks. Na próxima: `make subir`.

**Os dados são reais?** Não. Vêm do **momento `v1-padrao-2026-09`** da Liga (o mesmo
universo das outras disciplinas: 500 clientes, 200 produtos, 5.000 pedidos), gerado com
semente fixa — nenhum dado real de cliente. Sobre os pedidos a disciplina monta a tabela
de antifraude; as imagens e os comentários são sintéticos, derivados do momento.

**De onde vem as imagens?** Não há conjunto de imagens externo: são etiquetas em cinza
16x16, uma por categoria de produto, geradas no seu ambiente com semente fixa (licença
livre porque são sintéticas).

**`ports are not available` ao subir.** A porta 9420 esta ocupada. Abra o `.env`, troque
`PORTA_JUPYTER=9420` por outra (ex.: 9430) e `make subir` de novo.

**Travou algo?** `make diagnostico` junta tudo que o instrutor precisa.
