# VALID J+1 — Les neuf corrections uniques de la non-hausse ne dépassent pas le hasard apparié

| Sur origines où aucun témoin n’inverse TWIN et où le flux est disponible | 1er semestre | 2e semestre |
|---|---:|---:|
| Cas éligibles | 135 | 149 |
| Désaccords propres au flux | 6 | 18 |
| Bonnes corrections trouvées après coup | 2 | 9 |
| Bonnes corrections attendues sous témoin | 2,56 | 9,84 |
| Probabilité exacte d'en obtenir au moins autant | 88,48 % | 81,60 % |

Les neuf bonnes corrections récentes sont toutes du côté non-haussier, mais le témoin garde les mois, la marge et le côté de TWIN et en attend lui aussi environ dix de ce côté. Leur pondération ajoute **5,06 points** ex post, contre **5,53** attendus par le témoin. Il n’y a que quatre et six groupes réellement permutables : ce n'est pas une preuve d’absence générale de signal, mais aucune raison de privilégier cette poche comme règle de bascule.

Calcul par convolution des distributions hypergéométriques, pas de hasard Monte-Carlo ni de nouvel ajustement. Mêmes archives, comptages causaux du pilote vérifiés, pas de réserve lue. Rejouer avec un fil sous verrou VALID : `PYTHONPATH=. python check.py base.py ethphase_sources pilote_d1.py` ; le blob du pilote est vérifié. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
