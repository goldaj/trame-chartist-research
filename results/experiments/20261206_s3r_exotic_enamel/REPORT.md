# Cycle 44 · ENAMEL : 128 champs réellement divers

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/d62b397794e2ff1627680e8834a278cc1b9bdfbe/research/s3r_exotic/PROTOCOL_44_ENAMEL.md). 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; embargo de 20 h. Un seul token rassemble huit familles sur huit largeurs et deux fins connues : rang, déplacement net, écarts haut et bas, dispersion, alternance, immobilité et pression approximative de volume. Tous les champs sont relatifs. Le témoin LOOM retient uniquement des rangs sur une grille de même taille ; les deux grilles ne diffèrent pas seulement par la diversité (ENAMEL privilégie deux fins, LOOM en couvre seize). Les colonnes ENAMEL sont toutes distinctes au TRAIN.

| Année | Ancre | PIVOT | LOOM 128 | ENAMEL 8 | ENAMEL 64 | ENAMEL 128 | 128 répétés |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,46 % | 53,35 % | 53,47 % | 53,78 % | 53,47 % | 52,97 % |
| 2018 | 56,66 % | 57,23 % | 56,98 % | 57,29 % | 56,76 % | 56,68 % | 56,68 % |
| 2019 | 55,60 % | 57,19 % | 57,04 % | 56,98 % | 57,01 % | 56,96 % | 57,30 % |
| 2020 | 56,00 % | 56,58 % | 56,57 % | 56,58 % | 56,36 % | 56,24 % | 56,75 % |
| 2021 | 53,63 % | 53,55 % | 53,26 % | 53,42 % | 53,28 % | 53,22 % | 53,76 % |
| Regroupé | 55,01 % | 55,54 % | 55,40 % | 55,48 % | 55,36 % | 55,24 % | 55,42 % |

**Résultat négatif.** La version 128 fait moins bien que la version 64 dans les cinq années, et moins bien que la version 8 dans quatre sur cinq. Aucun de ces élargissements ne bat les seuls trois rangs PIVOT (−0,30 pp pour ENAMEL 128, IC95 apparié [−0,56 ; −0,04]). Le contraste ne condamne pas les tokens riches : il dit que multiplier ces huit familles sur ces fenêtres, avec ce décodeur, n'a pas amélioré la direction H1. Aucun seuil de 60 % atteint ou confirmé.

Contrôles : orientation, distances aux extrêmes, neutralité du trajet plat (hors indicateur d'immobilité), facteurs d'échelle prix et volume, intervention future, parité avec LOOM/ancre/PIVOT et replay octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.enamel --out exotic44`. [Provenance et métriques](metrics.json), données par cas hors Git, aucune réserve ouverte.

**Suite :** tester si un token riche a besoin d'un décodeur qui atténue les familles redondantes. Comparer à un noyau frugal et à un témoin de même dimension, paramètres choisis uniquement sur TRAIN ou préfixés.
