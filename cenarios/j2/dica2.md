**Dica 2: o que esta errado.** O script nunca chama `semente(...)`. Sem isso, o
PyTorch sorteia pesos iniciais diferentes a cada processo, e o treino termina
num ponto diferente. Padronizar os dados não basta: falta fixar o acaso.
