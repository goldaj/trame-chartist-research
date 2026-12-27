# COUNT J+1 : contrôle de composition du TRAIN à taille égale

[Protocole](PROTOCOL.md) gelé au commit 306c20901523c4bb1ade96b21488973d100e9e58. 7 ajustements, 21 rejeux de fenêtres (pas 21 grammaires), fixtures PASS, 16 SHA, aucun accès réserve. Même règle COUNT, même cible BTC. BA en %.

| Fenêtre | N | LAST-FULL | COUNT-FULL | OLD | NEW | MIX-EVEN | MIX-ODD | RANDOM |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020–2021 | 731 | 57.362 | 59.011 | 59.011 | 51.341 | 57.610 | 59.495 | 58.385 |
| 2020–2020 | 366 | 59.651 | 59.829 | 59.829 | 50.217 | 58.316 | 60.151 | 58.227 |
| 2021–2021 | 365 | 55.642 | 58.478 | 58.478 | 52.421 | 57.118 | 58.973 | 58.536 |

COUNT-FULL 719 TRAIN, OLD/NEW/MIX/RANDOM 354 (toutes 8 cellules occupées). **OLD, entraîné sur 2018 seulement, reproduit exactement les 731 décisions de FULL ; NEW, même effectif mais 2019, fait 51,341 %.** Les deux mélanges disjoints à 177 cas de chaque époque font 57,610 et 59,495 %, écart 1,885 pp ; aucun gain à borne positive vs FULL. MIX-ODD franchit nominalement 60,151 % sur 2020 (365 jours historiques), mais borne vs FULL −1,658 pp et 58,973 % en 2021. Ne pas sélectionner après les résultats ni annoncer 60 % atteint. Le contraste de taille du précédent lot est donc explicable ici par la composition du TRAIN au moins pour ces deux cohortes : une sous-population de même taille suffit à reproduire FULL, une autre non. Ce n'est pas preuve d'un effet causal d'époque (dépendances, déséquilibre et échantillonnage différents), ni détection en temps réel du bon régime. [Agrégats](metrics.json), [code](run.py), aucun prix/poids/individu publié. Aucun seuil ajusté, aucune promotion.
