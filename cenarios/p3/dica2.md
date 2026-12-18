**Dica 2: o que esta errado.** São duas coisas juntas. A primeira: a acurácia e a
métrica errada para fraude rara — por isso ela esconde o problema. A segunda: a
rede mal treina (`lr=0.0005` e só 5 épocas), entao ela fica "parada" perto do
chute de nunca ser fraude. O AP revela isso: fica la embaixo.
