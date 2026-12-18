**Dica 3: como resolver.** Padronize com a estatística do treino
(`media = X_tr.mean(0, keepdims=True)`, `desvio = X_tr.std(0, keepdims=True)`) e
use uma taxa de aprendizado sensata (`lr=0.01`). A função `redes.padronizar`
já faz a conta; guarde `media` e `desvio` para o `salvar_modelo`.
