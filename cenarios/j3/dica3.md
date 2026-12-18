**Dica 3: como resolver.** O `salvar_modelo` já guarda `media` e `desvio` do
treino; o `carregar_modelo` devolve os dois. Use ESSES na hora de pontuar (a
função `prever(modelo, media, desvio, X)` faz certo). Não recalcule a escala a
partir do lote novo.
