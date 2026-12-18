**Dica 3: como resolver.** O `salvar_modelo` ja guarda `media` e `desvio` do
treino; o `carregar_modelo` devolve os dois. Use ESSES na hora de pontuar (a
funcao `prever(modelo, media, desvio, X)` faz certo). Nao recalcule a escala a
partir do lote novo.
