# D1-1165 · Taille et durée du boosting à J+1

[Protocole avant ajustement](PROTOCOL.md), deux relectures aux mesures identiques en 5,3 s et 4,5 s murales, un fil CPU, scikit-learn 1.8.0. 1 436 origines TRAIN et 1 826 jours MONITOR ; 492 fermetures. Caractéristiques H1 sur blocs quotidiens UTC, pas de M1 dans ce port. Contrôle de minuit réussi sur trois dates ; réserve fermée.

| Feuilles max | 20 arbres | 80 arbres |
|---|---:|---:|
| 4 | 52,614 % | 51,461 % |
| 16 | 50,571 % | 50,343 % |

Le modèle grand et long est à **50,343 %** contre TWIN **54,521 %** (−4,178 pp, IC apparié mensuel [−6,368 ; −1,964] pp) et modèle linéaire **52,538 %** (−2,195 pp, IC [−4,282 ; −0,172] pp). La dégradation des grands extracteurs ici n’est pas une preuve générale que les arbres ou l’entraînement long ne peuvent pas aider. Les quatre bras et le témoin linéaire échouent à dépasser TWIN. Pas de nouvelle grammaire ni seuil élargi. [Code](../../../research/token_grammar/h1_hidden_area_boosting_d1_1165.py) · [Mesures](metrics.json).