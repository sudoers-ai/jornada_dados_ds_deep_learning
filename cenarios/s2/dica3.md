**Dica 3: como resolver.** Treine uma CNN na base grande
(`redes.treinar_cnn(Xg, yg, ..., classes=4)`), crie um `redes.CNN(classes=3)` para
a tarefa nova e copie o extrator: `modelo.extrator.load_state_dict(base.extrator.state_dict())`.
Depois treine SO a cabeca com os 90 rotulos: `treinar_cnn(..., modelo=modelo, so_cabeca=True)`.
O acerto passa da barra.
