# GRAM · Le retour fictif n’est pas une boucle observée

Sur **6 561 mots ternaires de huit symboles**, le retour ajouté au préfixe ancré ferme **4 830** fois (73,62 %), le retour réel au symbole initial **2 322** (35,39 %) et le premier retour réel local **3 150** (48,01 %). La date ou l'abstention diffère entre virtuel et local sur 3 990 mots, entre virtuel et ancré réel sur 4 830. Dans 1 680 cas le virtuel ferme sans aucune boucle locale observée. Le mot `00000012` en est un exemple : le virtuel ajoute `2→0`, mouvement jamais observé.

La circulation sur un chemin fermé est un seul degré de liberté : l’équilibre entrée/sortie en chaque sommet impose `J01=J12=J20`. Pour un retour local de j à k, le retour fictif à l’ancre est le même aux deux extrémités, donc les sommes virtuelles en j et k diffèrent exactement de la circulation de la boucle observée. Si cette boucle est non nulle, la frontière virtuelle est donc au plus tard en k ; cela explique l’absence de « local seul ». À un retour vers l’ancre réelle, la dernière arête observée était précisément le retour fictif du préfixe précédent : le virtuel ferme forcément plus tôt quand R existe.

Les mots `00000120` et `00001200` gardent histogramme et multiensemble des arêtes non orientées, mais déplacent les frontières (7,8,8) → (6,7,7), positions 1-indexées. Renommer cycliquement les lettres ne déplace rien : ce n'est pas une ablation temporelle. Contrôles de préfixe et deux replays à l’identique. **Interpréter « retour ajouté » comme une statistique causale de chemin ouvert, jamais comme une boucle qui a eu lieu.** Les fréquences sont synthétiques, pas BTC ; aucun fit ni accès à la réserve.

[Protocole](PROTOCOL.md) · [Code](fixture.py), `python fixture.py`.
