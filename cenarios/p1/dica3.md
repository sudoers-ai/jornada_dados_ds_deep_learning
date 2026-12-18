**Dica 3: como resolver.** Coloque um freio e/ou diminua a rede: use
`weight_decay=0.01` no `Adam`, reduza `oculta` (por exemplo 16) e treine menos
épocas (por exemplo 60). A folga entre treino e teste cai e o teste continua
alcancando o baseline. Não encolha demais, ou a rede para de pegar fraude.
