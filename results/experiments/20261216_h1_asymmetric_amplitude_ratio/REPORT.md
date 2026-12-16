# H+1 · Séparer les amplitudes selon le signe n’améliore pas le prochain token

| Modèle, signe CUT constant | Tokens exacts 2020 (8 689 h) | 2021 (8 760 h) |
|---|---:|---:|
| Un seul ratio d’amplitude, mis à jour | 1 774 | 1 680 |
| Deux ratios par signe, figés | 1 770 | 1 686 |
| Deux ratios par signe, appris après chaque réponse | 1 770 | 1 686 |
| Deux ratios indexés par le signe précédent, mis à jour | 1 788 | 1 673 |

L’asymétrie modifie **197 puis 87** choix de quartile, mais ne donne que **−4 et +6** tokens contre la distribution partagée. Les deux intervalles sur la différence d’exactitude recouvrent zéro. La log-perte jointe se dégrade très légèrement sur les deux lots et les différences de Brier sur les extrêmes restent sous 0,0001 en valeur absolue. La mise à jour après réponse ne change pas le **nombre** de tokens justes par rapport à la version à deux ratios figés ; ce n’est pas une preuve d’identité des choix.

À l’émission, on lit la loi du signe **prévu** ; les vrais sens des bougies ne servent qu’à compter les distributions après leur clôture. Mutation des signes futurs sans effet avant la première clôture concernée. L’amplitude conditionnelle peut rester un outil d’analyse, mais ce test ne justifie pas de remplacer la distribution partagée ni de changer le signe CUT. Pas d’accès à la réserve.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json) · [Chargeur](../20261216_h1_token_amplitude_scale/frozen_loader.py), commande `PYTHONPATH=. python check.py frozen_loader.py` depuis la racine des entrées qualifiées.
