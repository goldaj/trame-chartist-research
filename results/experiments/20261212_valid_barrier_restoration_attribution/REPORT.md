# VALID — Les heures rétablies portent 62 % du petit écart du parseur à CUT

[Protocole](PROTOCOL.md) 1803f96. Rejeu exact des [prévisions horaires](../20261212_h1_barrier_resynchronization/REPORT.md), sans changer de poids ni de seuil. Le dernier côté est redevenu certain dans au moins une des deux fenêtres pour **789/2 856 heures (27,6 %)**. Le regroupement utilise uniquement l'état déjà calculable à l'origine.

| Comparatif | Groupe | Corrections / nouvelles erreurs | Contribution en points à la BA globale | Écart BA dans le groupe |
|---|---|---:|---:|---:|
| Parseur − CUT | Rétabli | 30 / 25 | +0,175 | +0,628 |
| Parseur − CUT | Autres | 62 / 59 | +0,106 | +0,136 |
| Parseur − ambiguïté conservée | Rétabli | 21 / 17 | +0,140 | +0,524 |
| Parseur − ambiguïté conservée | Autres | 37 / 34 | +0,105 | +0,143 |

Le groupe rétabli est surreprésenté dans le gain ponctuel (**62 %** face à CUT, **57 %** face au témoin à ambiguïté conservée), mais les gains globaux ont des IC qui couvrent zéro et les poids diffèrent entre modèles. Ce n'est pas une attribution causale. Si on poursuit, tester une ablation des **mêmes poids** qui masque seulement le dernier côté rétabli, avec décodeur entraîné sur cet état présent et absent pour éviter une combinaison hors support. Pas de routage appris sur ces dates ni de réserve. Rejouer `overlap.py` depuis racine des archives, avec le `check.py` H1 épinglé à `e3aedd8` dans le dossier voisin nommé dans le code.
