# J+1 — Le signe du CFNAI publié ne dépasse pas TWIN

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json)

| Règle, 1 826 jours identiques | Éditions | Jours couverts | BA | Réparées / dégradées |
|---|---:|---:|---:|---:|
| TWIN | — | — | 54,521 % | — |
| CFNAI initial ou repli TWIN | 21 | 147 | 54,123 % | 33 / 38 |
| CFNAI initial, support apparié | 16 | 112 | 54,292 % | 20 / 24 |
| CFNAI précédent, même support | 16 | 112 | 54,673 % | 28 / 24 |

Le signe n’est différent de l’édition précédente que dans **six** fenêtres comparables. L’écart n’établit pas une supériorité du signal ancien ; il ne valide pas non plus le contenu neuf. Avec le signe initial, −0,051 point en 2017–19 (91 jours couverts) et −0,904 en 2020–21 (56). Les réparations sont surtout des hausses (26/33), les dégradations surtout des baisses (24/38) : un comptage brut ne suffit pas à décrire le biais. Même une correction parfaite sur 147 jours plafonne à **58,258 % sur la cohorte historique complète** ; ce n’est ni une précision observée ni une borne sur le CFNAI complet. Pas de retouche du signe après lecture. Pour une nouvelle hypothèse, ajouter davantage d’éditions qualifiées ou tester une révision du même mois contre un modèle de marge apparié, pas simplement plus de fenêtres de la même règle.

Rejeu : `python run.py ARCHIVE_LOCALE_TWIN`, empreinte contrôlée dans le code. Deux sorties identiques ; sans ajustement, sans score Brier pour cette règle de signe, sans accès à 2022–26. Les 21 éditions ne sont pas un échantillon exhaustif ni aléatoire.
