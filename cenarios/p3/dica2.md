**Dica 2: o que esta errado.** Sao duas coisas juntas. A primeira: a acuracia e a
metrica errada para fraude rara — por isso ela esconde o problema. A segunda: a
rede mal treina (`lr=0.0005` e so 5 epocas), entao ela fica "parada" perto do
chute de nunca ser fraude. O AP revela isso: fica la embaixo.
